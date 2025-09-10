"""initial

Revision ID: 0001_initial
Revises: 
Create Date: 2025-09-09
"""
from alembic import op
import sqlalchemy as sa

revision = '0001_initial'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # tables created by SQLAlchemy declarative in seeds
    pass

def downgrade():
    pass
