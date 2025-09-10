from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Float, JSON
from sqlalchemy.orm import declarative_base, relationship
import datetime

Base = declarative_base()

class Tenant(Base):
    __tablename__ = 'tenants'
    id = Column(Integer, primary_key=True)
    key = Column(String(100), unique=True, index=True)
    name = Column(String(200))
    domain = Column(String(200))

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, index=True)
    email = Column(String(200), unique=True)
    password_hash = Column(String(200))
    is_active = Column(Boolean, default=True)

# ... otros modelos similares
