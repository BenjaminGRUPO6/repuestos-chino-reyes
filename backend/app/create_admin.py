from getpass import getpass
from sqlalchemy import select
from .main import ph,uid
from .db import sessions
from .models import User
from .schemas import Credentials

def main():
    c=Credentials(username=input('Admin username: '),password=getpass('Password (12+ characters): '))
    with sessions()() as s:
        if s.scalar(select(User).where(User.username==c.username.casefold())): raise SystemExit('Username already exists')
        s.add(User(id=uid(),username=c.username.casefold(),password_hash=ph.hash(c.password),role='admin'));s.commit()
    print('Admin created')
if __name__=='__main__':main()
