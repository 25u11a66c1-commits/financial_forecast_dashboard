"""initial schema

Revision ID: 0001_initial
Revises:
Create Date: 2026-05-17
"""

import sqlalchemy as sa

from alembic import op

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "uploaded_datasets",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("filename", sa.String(255), nullable=False),
        sa.Column("row_count", sa.Integer(), nullable=False, default=0),
        sa.Column("status", sa.String(50), nullable=False, default="processed"),
        sa.Column("validation_report", sa.JSON(), nullable=False, default={}),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "financial_records",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "dataset_id", sa.Integer(), sa.ForeignKey("uploaded_datasets.id"), nullable=False
        ),
        sa.Column("date", sa.Date(), nullable=False, index=True),
        sa.Column("property", sa.String(120), nullable=False, default="Demo Hotel"),
        sa.Column("category", sa.String(120), nullable=False, index=True),
        sa.Column("revenue", sa.Float(), nullable=False),
        sa.Column("expenses", sa.Float(), nullable=False),
        sa.Column("room_revenue", sa.Float(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "forecasts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("metric", sa.String(80), nullable=False, index=True),
        sa.Column("horizon", sa.Integer(), nullable=False),
        sa.Column("forecast_date", sa.Date(), nullable=False, index=True),
        sa.Column("actual", sa.Float(), nullable=True),
        sa.Column("yhat", sa.Float(), nullable=False),
        sa.Column("yhat_lower", sa.Float(), nullable=False),
        sa.Column("yhat_upper", sa.Float(), nullable=False),
        sa.Column("mae", sa.Float(), nullable=False, default=0),
        sa.Column("rmse", sa.Float(), nullable=False, default=0),
        sa.Column("mape", sa.Float(), nullable=False, default=0),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "forecast_categories",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("category", sa.String(120), nullable=False, index=True),
        sa.Column("horizon", sa.Integer(), nullable=False),
        sa.Column("forecast_date", sa.Date(), nullable=False, index=True),
        sa.Column("actual", sa.Float(), nullable=True),
        sa.Column("yhat", sa.Float(), nullable=False),
        sa.Column("confidence", sa.Float(), nullable=False, default=0.75),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "ai_insights",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("horizon", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(160), nullable=False),
        sa.Column("body", sa.Text(), nullable=False),
        sa.Column("severity", sa.String(30), nullable=False, default="info"),
        sa.Column("source", sa.String(30), nullable=False, default="rules"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_table(
        "exported_reports",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("report_type", sa.String(20), nullable=False),
        sa.Column("file_path", sa.String(500), nullable=False),
        sa.Column("horizon", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("exported_reports")
    op.drop_table("ai_insights")
    op.drop_table("forecast_categories")
    op.drop_table("forecasts")
    op.drop_table("financial_records")
    op.drop_table("uploaded_datasets")
