"""Create model tables missing from the database.

Revision ID: d4a9b721ce60
Revises: 9c4a12d7e6f1
Create Date: 2026-12-06
"""
from alembic import op
import sqlalchemy as sa


revision = "d4a9b721ce60"
down_revision = "9c4a12d7e6f1"
branch_labels = None
depends_on = None


def upgrade():
    existing_tables = set(sa.inspect(op.get_bind()).get_table_names())

    if "user" not in existing_tables:
        op.create_table(
            "user",
            sa.Column("pid", sa.Integer(), nullable=False),
            sa.Column("username", sa.String(length=80), nullable=False),
            sa.Column("password", sa.String(length=120), nullable=False),
            sa.Column("role", sa.String(length=20), nullable=True),
            sa.Column("is_active", sa.Boolean(), nullable=True),
            sa.PrimaryKeyConstraint("pid"),
            sa.UniqueConstraint("username"),
        )

    if "grade" not in existing_tables:
        op.create_table(
            "grade",
            sa.Column("grade_id", sa.Integer(), nullable=False),
            sa.Column("grade", sa.String(length=80), nullable=False),
            sa.Column("min_mark", sa.Integer(), nullable=True),
            sa.Column("max_mark", sa.Integer(), nullable=True),
            sa.Column("interpretation", sa.String(length=80), nullable=False),
            sa.PrimaryKeyConstraint("grade_id"),
            sa.UniqueConstraint("grade"),
        )

    if "result" not in existing_tables:
        op.create_table(
            "result",
            sa.Column("pid", sa.Integer(), nullable=False),
            sa.Column("grade", sa.String(length=10), nullable=False),
            sa.Column("marks", sa.Integer(), nullable=False),
            sa.PrimaryKeyConstraint("pid"),
        )

    if "exam" not in existing_tables:
        op.create_table(
            "exam",
            sa.Column("exam_id", sa.Integer(), nullable=False),
            sa.Column("name", sa.String(length=80), nullable=False),
            sa.Column("term", sa.String(length=80), nullable=True),
            sa.Column("year", sa.String(length=80), nullable=True),
            sa.Column("date", sa.Date(), nullable=False),
            sa.PrimaryKeyConstraint("exam_id"),
            sa.UniqueConstraint("name"),
        )

    if "fee" not in existing_tables:
        op.create_table(
            "fee",
            sa.Column("fee_id", sa.Integer(), nullable=False),
            sa.Column("amount", sa.Float(), nullable=False),
            sa.Column("date", sa.Date(), nullable=False),
            sa.PrimaryKeyConstraint("fee_id"),
        )

    if "fee_structure" not in existing_tables:
        op.create_table(
            "fee_structure",
            sa.Column("fee_structure_id", sa.Integer(), nullable=False),
            sa.Column("amount_paid", sa.Float(), nullable=False),
            sa.Column("balance", sa.Float(), nullable=False),
            sa.Column("date_paid", sa.Date(), nullable=False),
            sa.Column("receipt_number", sa.String(length=80), nullable=True),
            sa.PrimaryKeyConstraint("fee_structure_id"),
        )


def downgrade():
    pass
