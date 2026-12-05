import os
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from app.db import Base
from app.main import app,ph
from app.models import User
from sqlalchemy.orm import Session
import pytest

@pytest.fixture
def client(tmp_path,monkeypatch):
    url=os.getenv('TEST_DATABASE_URL') or f'sqlite:///{tmp_path}/test.db'
    monkeypatch.setenv('DATABASE_URL',url)
    e=create_engine(url);Base.metadata.drop_all(e);Base.metadata.create_all(e)
    with Session(e) as s:
        s.add(User(id='admin',username='admin',password_hash=ph.hash('Test-password-123'),role='admin'));s.commit()
    with TestClient(app) as c:yield c
    Base.metadata.drop_all(e);e.dispose()

def login(c,name='admin'):
    r=c.post('/api/v1/auth/login',json={'username':name,'password':'Test-password-123'});assert r.status_code==200,r.text
    return {'Authorization':'Bearer '+r.json()['access_token']}

def payload(**kw):return dict(code='TEST-01',name='Filtro',category='Filtros',price=40,cost=25,**kw)

def test_health(client):assert client.get('/health').json()=={'status':'ok'}
def test_roles(client):
    assert client.get('/api/v1/admin/products').status_code==401
    assert client.post('/api/v1/auth/register',json={'username':'client','password':'Test-password-123'}).status_code==201
    assert client.get('/api/v1/admin/products',headers=login(client,'client')).status_code==403
    assert client.get('/api/v1/admin/products',headers=login(client)).status_code==200

def test_catalog(client):
    h=login(client);url='/api/v1/admin/products'
    r=client.post(url,json=payload(),headers=h);assert r.status_code==201,r.text
    id=r.json()['id'];assert client.get('/api/v1/products').json()==[]
    p=payload(state='published',photos=['https://example.com/f.jpg'],vehicles=['Toyota Corolla'],location='A1',supplier='private')
    assert client.put(url+'/'+id,json=p,headers=h).status_code==200
    out=client.get('/api/v1/products').json()[0];assert out['price']==40 and not {'cost','location','supplier','state'}&out.keys()
    assert client.post(url,json=p,headers=h).status_code==409
    assert client.put(url+'/'+id,json={**p,'state':'archived'},headers=h).status_code==200
    assert client.get('/api/v1/products').json()==[]

def test_invalid(client):
    h=login(client);url='/api/v1/admin/products'
    for p in [payload(promo=40),payload(state='published'),payload(photos=['https://example.com/a']*11),{**payload(),'price':-1}]:assert client.post(url,json=p,headers=h).status_code==422

def test_logout(client):
    h=login(client);assert client.post('/api/v1/auth/logout',headers=h).status_code==204
    assert client.get('/api/v1/admin/products',headers=h).status_code==401
