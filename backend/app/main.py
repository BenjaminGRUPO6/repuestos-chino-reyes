import hashlib, secrets, uuid, os
from datetime import datetime, timezone, timedelta
from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, Query, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError
from .db import sessions
from .models import User, SessionToken, Product, Audit
from .schemas import Credentials, ProductInput

ph=PasswordHasher(); bearer=HTTPBearer(auto_error=False)
def uid(): return str(uuid.uuid4())
def utc(d): return d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d
@asynccontextmanager
async def lifespan(app):
    app.state.sessions=sessions()
    yield
    app.state.sessions.kw['bind'].dispose()
app=FastAPI(title='Repuestos Chino Reyes API',version='0.3.0-alpha.1',lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=os.getenv('CORS_ORIGINS','http://localhost:5173,http://localhost:4173').split(','),allow_methods=['GET','POST','PUT'],allow_headers=['Authorization','Content-Type'])
def db(request:Request):
    with request.app.state.sessions() as s: yield s

def auth(c:HTTPAuthorizationCredentials|None=Depends(bearer),s=Depends(db)):
    token=s.get(SessionToken,hashlib.sha256(c.credentials.encode()).hexdigest()) if c else None
    if not token or utc(token.expires)<=datetime.now(timezone.utc): raise HTTPException(401,'Invalid session')
    user=s.get(User,token.user_id)
    if not user: raise HTTPException(401,'Invalid session')
    return user

def admin(u=Depends(auth)):
    if u.role!='admin': raise HTTPException(403,'Admin required')
    return u

def commit(s):
    try:s.commit()
    except IntegrityError:s.rollback();raise HTTPException(409,'Duplicate or invalid record')

@app.get('/health')
def health(s=Depends(db)):
    s.execute(text('SELECT 1'));return {'status':'ok'}
@app.post('/api/v1/auth/register',status_code=201)
def register(c:Credentials,s=Depends(db)):
    u=User(id=uid(),username=c.username.casefold(),password_hash=ph.hash(c.password),role='customer');s.add(u);commit(s);return {'id':u.id,'username':u.username,'role':u.role}
@app.post('/api/v1/auth/login')
def login(c:Credentials,s=Depends(db)):
    u=s.scalar(select(User).where(User.username==c.username.casefold()))
    try:
        if not u or not ph.verify(u.password_hash,c.password): raise HTTPException(401,'Invalid credentials')
    except (VerifyMismatchError,InvalidHashError): raise HTTPException(401,'Invalid credentials')
    token=secrets.token_urlsafe(32);s.add(SessionToken(digest=hashlib.sha256(token.encode()).hexdigest(),user_id=u.id,expires=datetime.now(timezone.utc)+timedelta(hours=2)));commit(s)
    return {'access_token':token,'token_type':'bearer','expires_in':7200,'role':u.role}
@app.post('/api/v1/auth/logout',status_code=204)
def logout(c=Depends(bearer),u=Depends(auth),s=Depends(db)):
    s.delete(s.get(SessionToken,hashlib.sha256(c.credentials.encode()).hexdigest()));commit(s)

def public(p):
    now=datetime.now(timezone.utc); active=(not p.promo_start or utc(p.promo_start)<=now) and (not p.promo_end or utc(p.promo_end)>now)
    return dict(id=p.id,code=p.code,name=p.name,category=p.category,brand=p.brand,description=p.description,kind=p.kind,available=p.available,price=float(p.price),promo=float(p.promo) if active else 0,photos=p.photos,image=p.photos[0] if p.photos else '',vehicles=p.vehicles)
def private(p):return {**public(p),'cost':float(p.cost),'promo':float(p.promo),'promo_start':p.promo_start,'promo_end':p.promo_end,'state':p.state,'location':p.location,'supplier':p.supplier}
@app.get('/api/v1/products')
def products(limit:int=Query(50,ge=1,le=100),offset:int=Query(0,ge=0),s=Depends(db)):
    return [public(p) for p in s.scalars(select(Product).where(Product.state=='published').order_by(Product.name,Product.id).offset(offset).limit(limit))]
@app.get('/api/v1/admin/products')
def all_products(u=Depends(admin),s=Depends(db)):
    return [private(p) for p in s.scalars(select(Product).order_by(Product.name))]
@app.post('/api/v1/admin/products',status_code=201)
def create(p:ProductInput,u=Depends(admin),s=Depends(db)):
    item=Product(id=uid(),**p.model_dump());s.add(item)
    try:s.flush()
    except IntegrityError:s.rollback();raise HTTPException(409,'Duplicate or invalid record')
    s.add(Audit(id=uid(),actor=u.id,product_id=item.id,action='create'));commit(s);return private(item)
@app.put('/api/v1/admin/products/{id}')
def update(id:str,p:ProductInput,u=Depends(admin),s=Depends(db)):
    item=s.get(Product,id)
    if not item:raise HTTPException(404,'Product not found')
    for k,v in p.model_dump().items():setattr(item,k,v)
    s.add(Audit(id=uid(),actor=u.id,product_id=id,action='update'));commit(s);return private(item)
