"""Add nullable email column to user."""
from alembic import op
import sqlalchemy as sa


revision = "e7b8d5a1c204"
down_revision = "d4a9b721ce60"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("user", sa.Column("email", sa.String(length=120), nullable=True))
    op.create_unique_constraint("uq_user_email", "user", ["email"])


def downgrade():
    op.drop_constraint("uq_user_email", "user", type_="unique")
    op.drop_column("user", "email")
