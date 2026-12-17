"""initial tables

Revision ID: 0001
Revises:
Create Date: 2026-12-17

"""
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        """
        CREATE TABLE "user" (
            user_id BIGSERIAL PRIMARY KEY,
            account VARCHAR(50),
            name VARCHAR(50),
            password VARCHAR(64),
            gender SMALLINT DEFAULT 0,
            user_rank INTEGER DEFAULT 0,
            phone VARCHAR(20),
            email VARCHAR(100),
            info TEXT,
            avatar VARCHAR(500),
            point INTEGER DEFAULT 0,
            create_date TIMESTAMP,
            update_date TIMESTAMP
        )
        """
    )
    op.execute(
        """
        CREATE TABLE directory (
            directory_id BIGSERIAL PRIMARY KEY,
            user_id BIGINT,
            name VARCHAR(50),
            is_recycle BOOLEAN DEFAULT FALSE,
            create_date TIMESTAMP,
            update_date TIMESTAMP
        )
        """
    )
    op.execute(
        """
        CREATE TABLE document (
            document_id BIGSERIAL PRIMARY KEY,
            user_id BIGINT,
            directory_id BIGINT,
            data TEXT,
            name VARCHAR(255),
            size BIGINT,
            label VARCHAR(100),
            is_cooperation BOOLEAN DEFAULT FALSE,
            is_collection BOOLEAN DEFAULT FALSE,
            is_recycle BOOLEAN DEFAULT FALSE,
            create_date TIMESTAMP,
            update_date TIMESTAMP
        )
        """
    )


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS document")
    op.execute("DROP TABLE IF EXISTS directory")
    op.execute('DROP TABLE IF EXISTS "user"')
