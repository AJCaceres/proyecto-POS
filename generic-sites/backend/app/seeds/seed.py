import os
import json
from app.core.config import Config

from sqlalchemy.orm import Session
from app.domain.models.models import (
    Base,
    Tenant,
    User,
    Role,
    Category,
    Product,
    Price,
    Page,
)
from app.core.db import engine, SessionLocal
import bcrypt

def seed_default():
    Base.metadata.create_all(bind=engine)
    cfg_path = Config.CONFIGS_PATH
    default_dir = os.path.join(cfg_path, 'default')
    # create tenant
    with SessionLocal() as db:
        t = db.query(Tenant).filter_by(key='default').first()
        if not t:
            t = Tenant(key='default', name='Default', domain='localhost')
            db.add(t)
            db.commit()
            db.refresh(t)

        # create admin user
        admin_email = 'admin@default.local'
        u = db.query(User).filter_by(email=admin_email, tenant_id=t.id).first()
        if not u:
            pw = 'changeme'
            hashed = bcrypt.hashpw(pw.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            u = User(tenant_id=t.id, email=admin_email, password_hash=hashed, is_active=True)
            db.add(u)
            db.commit()

        # create role admin
        r = db.query(Role).filter_by(tenant_id=t.id, name='admin').first()
        if not r:
            r = Role(tenant_id=t.id, name='admin')
            db.add(r)
            db.commit()

        # import catalog.json
        catalog_file = os.path.join(default_dir, 'catalog.json')
        if os.path.exists(catalog_file):
            with open(catalog_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            for c in data.get('categories', []):
                cat = db.query(Category).filter_by(tenant_id=t.id, slug=c.get('slug')).first()
                if not cat:
                    cat = Category(tenant_id=t.id, slug=c.get('slug'), name=c.get('name'))
                    db.add(cat)
            db.commit()

            for p in data.get('products', []):
                prod = db.query(Product).filter_by(tenant_id=t.id, slug=p.get('slug')).first()
                if not prod:
                    prod = Product(tenant_id=t.id, sku=p.get('sku'), slug=p.get('slug'), name=p.get('name'), description=p.get('description'))
                    db.add(prod)
                    db.commit()
                    db.refresh(prod)
                    # prices
                    for pr in p.get('prices', []):
                        price = Price(tenant_id=t.id, product_id=prod.id, currency=pr.get('currency'), amount=pr.get('amount'), tax_rate=pr.get('tax_rate', 0.0))
                        db.add(price)
            db.commit()

        # import pages.json
        pages_file = os.path.join(default_dir, 'pages.json')
        if os.path.exists(pages_file):
            with open(pages_file, 'r', encoding='utf-8') as f:
                pdata = json.load(f)
            for p in pdata.get('pages', []):
                page = db.query(Page).filter_by(tenant_id=t.id, slug=p.get('slug')).first()
                if not page:
                    page = Page(tenant_id=t.id, slug=p.get('slug'), title=p.get('title'), content_json=p)
                    db.add(page)
            db.commit()


if __name__ == '__main__':
    seed_default()
import os
import json
from app.core.config import Config


def seed_default(app):
    # simple seed: ensure configs tenant exists -> create Tenant row placeholder
    print('Seed placeholder - implement DB seeding here')


if __name__ == '__main__':
    print('Run via python -m app.seeds.seed from container')
