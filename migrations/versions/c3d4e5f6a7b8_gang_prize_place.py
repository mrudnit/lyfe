"""Банда: the place a gang was announced as a winner at (free entry)

Revision ID: c3d4e5f6a7b8
Revises: b2c3d4e5f6a7
Create Date: 2026-12-04
"""
from alembic import op
import sqlalchemy as sa

revision = 'c3d4e5f6a7b8'
down_revision = 'b2c3d4e5f6a7'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column('gangs', sa.Column('prize_place', sa.Integer(), nullable=True))


def downgrade() -> None:
    op.drop_column('gangs', 'prize_place')
