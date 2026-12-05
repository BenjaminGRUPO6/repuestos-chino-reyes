from datetime import datetime, timezone
from decimal import Decimal
from sqlalchemy import String, Boolean, Numeric, JSON, DateTime, CheckConstraint, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from .db import Base

def now(): return datetime.now(timezone.utc)

class User(Base):
    __tablename__ = 'users'
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    username: Mapped[str] = mapped_column(String(80), unique=True)
    password_hash: Mapped[str] = mapped_column(String(300))
    role: Mapped[str] = mapped_column(String(12), default='customer')
    __table_args__ = (CheckConstraint("role in ('admin','customer')"),)

class SessionToken(Base):
    __tablename__ = 'sessions'
    digest: Mapped[str] = mapped_column(String(64), primary_key=True)
    user_id: Mapped[str] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'))
    expires: Mapped[datetime] = mapped_column(DateTime(timezone=True))

class Product(Base):
    __tablename__ = 'products'
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    code: Mapped[str] = mapped_column(String(80), unique=True)
    name: Mapped[str] = mapped_column(String(200))
    category: Mapped[str] = mapped_column(String(100))
    brand: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(4000))
    kind: Mapped[str] = mapped_column(String(20))
    state: Mapped[str] = mapped_column(String(12))
    available: Mapped[bool] = mapped_column(Boolean)
    price: Mapped[Decimal] = mapped_column(Numeric(12,2))
    cost: Mapped[Decimal] = mapped_column(Numeric(12,2))
    promo: Mapped[Decimal] = mapped_column(Numeric(12,2))
    promo_start: Mapped[datetime|None] = mapped_column(DateTime(timezone=True))
    promo_end: Mapped[datetime|None] = mapped_column(DateTime(timezone=True))
    photos: Mapped[list] = mapped_column(JSON)
    vehicles: Mapped[list] = mapped_column(JSON)
    location: Mapped[str] = mapped_column(String(200))
    supplier: Mapped[str] = mapped_column(String(200))
    __table_args__ = (CheckConstraint('price > 0 AND cost >= 0 AND promo >= 0 AND promo < price'), CheckConstraint("state in ('draft','published','archived')"))

class Audit(Base):
    __tablename__ = 'catalog_audit'
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    actor: Mapped[str] = mapped_column(ForeignKey('users.id'))
    product_id: Mapped[str] = mapped_column(ForeignKey('products.id'))
    action: Mapped[str] = mapped_column(String(30))
    created: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
