"""Repair missing student and teacher classroom links.

Revision ID: 9c4a12d7e6f1
Revises: 3adbb5688345
Create Date: 2026-12-06
"""
from alembic import op
import sqlalchemy as sa


revision = "9c4a12d7e6f1"
down_revision = "3adbb5688345"
branch_labels = None
depends_on = None


def upgrade():
    bind = op.get_bind()
    inspector = sa.inspect(bind)

    for table in ("student", "teacher"):
        columns = {column["name"] for column in inspector.get_columns(table)}
        if "class_id" not in columns:
            op.add_column(table, sa.Column("class_id", sa.Integer(), nullable=True))
            inspector = sa.inspect(bind)

        has_classroom_fk = any(
            foreign_key["constrained_columns"] == ["class_id"]
            and foreign_key["referred_table"] == "classroom"
            and foreign_key["referred_columns"] == ["class_id"]
            for foreign_key in inspector.get_foreign_keys(table)
        )
        if not has_classroom_fk:
            op.create_foreign_key(
                f"fk_{table}_classroom_class_id",
                table,
                "classroom",
                ["class_id"],
                ["class_id"],
            )
            inspector = sa.inspect(bind)


def downgrade():
    pass
