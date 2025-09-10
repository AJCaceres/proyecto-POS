from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    ForeignKey,
    DateTime,
    Float,
    JSON,
    Text,
    UniqueConstraint,
    Index,
)
from sqlalchemy.orm import declarative_base, relationship
import datetime

Base = declarative_base()


class Tenant(Base):
    __tablename__ = 'tenants'
    id = Column(Integer, primary_key=True)
    key = Column(String(100), unique=True, index=True, nullable=False)
    name = Column(String(200))
    domain = Column(String(200))


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, index=True, nullable=False)
    email = Column(String(200), nullable=False)
    password_hash = Column(String(200), nullable=False)
    is_active = Column(Boolean, default=True)
    __table_args__ = (Index('ix_user_tenant_email', 'tenant_id', 'email', unique=True),)


class Role(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, index=True, nullable=False)
    name = Column(String(100), nullable=False)


class UserRole(Base):
    __tablename__ = 'user_roles'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    role_id = Column(Integer, ForeignKey('roles.id'), nullable=False)


class Category(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, index=True, nullable=False)
    slug = Column(String(200), nullable=False)
    name = Column(String(200))
    parent_id = Column(Integer, nullable=True)
    __table_args__ = (Index('ix_category_tenant_slug', 'tenant_id', 'slug', unique=True),)


class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, index=True, nullable=False)
    sku = Column(String(100), nullable=False)
    slug = Column(String(200), nullable=False)
    name = Column(String(300))
    description = Column(Text)
    status = Column(String(50), default='active')
    __table_args__ = (Index('ix_product_tenant_slug', 'tenant_id', 'slug', unique=True),)


class Price(Base):
    __tablename__ = 'prices'
    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, index=True, nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    currency = Column(String(10), nullable=False)
    amount = Column(Float, nullable=False)
    tax_rate = Column(Float, default=0.0)


class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, index=True, nullable=False)
    user_id = Column(Integer, nullable=True)
    status = Column(String(50), default='created')
    total = Column(Float, default=0.0)
    currency = Column(String(10), default='GTQ')
    created_at = Column(DateTime, default=datetime.datetime.utcnow)


class OrderItem(Base):
    __tablename__ = 'order_items'
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    qty = Column(Integer, default=1)
    unit_price = Column(Float, default=0.0)
    total = Column(Float, default=0.0)


class Payment(Base):
    __tablename__ = 'payments'
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'), nullable=False)
    provider = Column(String(100))
    status = Column(String(50))
    ext_ref = Column(String(200))
    amount = Column(Float, default=0.0)
    currency = Column(String(10), default='GTQ')
    payload_json = Column(JSON)


class Lead(Base):
    __tablename__ = 'leads'
    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, index=True, nullable=False)
    form_key = Column(String(200), nullable=False)
    data_json = Column(JSON)


class Page(Base):
    __tablename__ = 'pages'
    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer, index=True, nullable=False)
    slug = Column(String(200), nullable=False)
    title = Column(String(300))
    status = Column(String(50), default='published')
    content_json = Column(JSON)
    __table_args__ = (Index('ix_page_tenant_slug', 'tenant_id', 'slug', unique=True),)
