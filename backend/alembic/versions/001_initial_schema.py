"""
Initial schema for ORIGENS TCG Backend (M02-M12).

Revision ID: 001_initial_schema
Revises: 
Create Date: 2026-12-17
"""
from __future__ import annotations

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = "001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # --- Enums ---
    user_role = postgresql.ENUM("admin", "manager", "viewer", "guest", name="user_role", create_type=True)
    user_role.create(op.get_bind(), checkfirst=True)

    card_condition = postgresql.ENUM(
        "Mint", "Near Mint", "Excellent", "Good", "Light Played", "Played", "Poor",
        name="card_condition", create_type=True
    )
    card_condition.create(op.get_bind(), checkfirst=True)

    location_type = postgresql.ENUM(
        "binder", "box", "sleeve", "toploader", "display", "safe", "other",
        name="location_type", create_type=True
    )
    location_type.create(op.get_bind(), checkfirst=True)

    movement_reason = postgresql.ENUM(
        "organize", "trade", "sale", "loan", "audit", "other",
        name="movement_reason", create_type=True
    )
    movement_reason.create(op.get_bind(), checkfirst=True)

    duplicate_policy = postgresql.ENUM(
        "keep_best_condition", "keep_first", "keep_all", "manual",
        name="duplicate_policy", create_type=True
    )
    duplicate_policy.create(op.get_bind(), checkfirst=True)

    duplicate_status = postgresql.ENUM(
        "pending", "resolved", "ignored",
        name="duplicate_status", create_type=True
    )
    duplicate_status.create(op.get_bind(), checkfirst=True)

    resolution_action = postgresql.ENUM(
        "merge", "keep_separate", "move_to_album", "trade", "sell",
        name="resolution_action", create_type=True
    )
    resolution_action.create(op.get_bind(), checkfirst=True)

    export_format = postgresql.ENUM(
        "csv", "json", "xlsx", "pdf", "tcgplayer", "cardmarket", "deckbox",
        name="export_format", create_type=True
    )
    export_format.create(op.get_bind(), checkfirst=True)

    export_scope = postgresql.ENUM(
        "all", "inventory", "collection", "album", "wishlist",
        name="export_scope", create_type=True
    )
    export_scope.create(op.get_bind(), checkfirst=True)

    export_status = postgresql.ENUM(
        "pending", "processing", "completed", "failed",
        name="export_status", create_type=True
    )
    export_status.create(op.get_bind(), checkfirst=True)

    import_format = postgresql.ENUM(
        "csv", "json", "xlsx", "tcgplayer", "cardmarket", "deckbox",
        name="import_format", create_type=True
    )
    import_format.create(op.get_bind(), checkfirst=True)

    conflict_resolution = postgresql.ENUM(
        "skip", "update", "create_new",
        name="conflict_resolution", create_type=True
    )
    conflict_resolution.create(op.get_bind(), checkfirst=True)

    import_status = postgresql.ENUM(
        "pending", "processing", "completed", "failed",
        name="import_status", create_type=True
    )
    import_status.create(op.get_bind(), checkfirst=True)

    backup_status = postgresql.ENUM(
        "pending", "processing", "completed", "failed",
        name="backup_status", create_type=True
    )
    backup_status.create(op.get_bind(), checkfirst=True)

    # --- users ---
    op.create_table(
        "users",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("email", sa.String(255), unique=True, nullable=False, index=True),
        sa.Column("username", sa.String(100), unique=True, nullable=False, index=True),
        sa.Column("display_name", sa.String(200), nullable=False),
        sa.Column("hashed_password", sa.String(255), nullable=False),
        sa.Column("role", sa.Enum("admin", "manager", "viewer", "guest", name="user_role", create_type=False), default="viewer", nullable=False),
        sa.Column("permissions", postgresql.JSONB, default=[], nullable=False),
        sa.Column("avatar_url", sa.String(500), nullable=True),
        sa.Column("is_active", sa.Boolean, default=True, nullable=False),
        sa.Column("is_verified", sa.Boolean, default=False, nullable=False),
        sa.Column("last_login_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("refresh_tokens", postgresql.JSONB, default=[], nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_users_email_active", "users", ["email", "is_active"])
    op.create_index("ix_users_role", "users", ["role"])

    # --- collections ---
    op.create_table(
        "collections",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("description", sa.Text, nullable=True),
        sa.Column("total_cards", sa.Integer, default=0, nullable=False),
        sa.Column("total_value", sa.Numeric(12, 2), default=0, nullable=False),
        sa.Column("currency", sa.String(3), default="EUR", nullable=False),
        sa.Column("owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("is_public", sa.Boolean, default=False, nullable=False),
        sa.Column("tags", postgresql.JSONB, default=[], nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_collections_owner_name", "collections", ["owner_id", "name"])

    # --- locations ---
    op.create_table(
        "locations",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("type", sa.Enum("binder", "box", "sleeve", "toploader", "display", "safe", "other", name="location_type", create_type=False), nullable=False),
        sa.Column("parent_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("locations.id", ondelete="SET NULL"), nullable=True, index=True),
        sa.Column("capacity", sa.Integer, nullable=True),
        sa.Column("description", sa.Text, nullable=True),
        sa.Column("owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_locations_owner_parent", "locations", ["owner_id", "parent_id"])

    # --- albums ---
    op.create_table(
        "albums",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("description", sa.Text, nullable=True),
        sa.Column("cover_image_url", sa.String(500), nullable=True),
        sa.Column("is_public", sa.Boolean, default=False, nullable=False),
        sa.Column("tags", postgresql.JSONB, default=[], nullable=False),
        sa.Column("total_cards", sa.Integer, default=0, nullable=False),
        sa.Column("total_value", sa.Numeric(12, 2), default=0, nullable=False),
        sa.Column("owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_albums_owner_name", "albums", ["owner_id", "name"])

    # --- inventory_items ---
    op.create_table(
        "inventory_items",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("card_id", sa.String(100), nullable=False, index=True),
        sa.Column("card_name", sa.String(200), nullable=False),
        sa.Column("card_set_id", sa.String(100), nullable=False, index=True),
        sa.Column("card_set_name", sa.String(200), nullable=False),
        sa.Column("card_number", sa.String(50), nullable=False),
        sa.Column("card_rarity", sa.String(50), nullable=False),
        sa.Column("quantity", sa.Integer, default=1, nullable=False),
        sa.Column("condition", sa.Enum("Mint", "Near Mint", "Excellent", "Good", "Light Played", "Played", "Poor", name="card_condition", create_type=False), default="Near Mint", nullable=False),
        sa.Column("language", sa.String(10), default="en", nullable=False),
        sa.Column("foil", sa.Boolean, default=False, nullable=False),
        sa.Column("signed", sa.Boolean, default=False, nullable=False),
        sa.Column("graded", sa.Boolean, default=False, nullable=False),
        sa.Column("grade_company", sa.String(50), nullable=True),
        sa.Column("grade_value", sa.String(20), nullable=True),
        sa.Column("purchase_price", sa.Numeric(12, 2), nullable=True),
        sa.Column("purchase_date", sa.DateTime(timezone=True), nullable=True),
        sa.Column("current_market_price", sa.Numeric(12, 2), nullable=True),
        sa.Column("location_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("locations.id", ondelete="SET NULL"), nullable=True, index=True),
        sa.Column("collection_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("collections.id", ondelete="SET NULL"), nullable=True, index=True),
        sa.Column("album_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("albums.id", ondelete="SET NULL"), nullable=True, index=True),
        sa.Column("owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("notes", sa.Text, nullable=True),
        sa.Column("extra_data", postgresql.JSONB, default={}, nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_inventory_owner_card", "inventory_items", ["owner_id", "card_id"])
    op.create_index("ix_inventory_collection_card", "inventory_items", ["collection_id", "card_id"])
    op.create_index("ix_inventory_location_card", "inventory_items", ["location_id", "card_id"])
    op.create_check_constraint("ck_inventory_quantity_positive", "inventory_items", "quantity > 0")

    # --- movement_records ---
    op.create_table(
        "movement_records",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("item_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("inventory_items.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("from_location_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("locations.id", ondelete="SET NULL"), nullable=True),
        sa.Column("to_location_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("locations.id", ondelete="SET NULL"), nullable=True),
        sa.Column("reason", sa.Enum("organize", "trade", "sale", "loan", "audit", "other", name="movement_reason", create_type=False), nullable=False),
        sa.Column("quantity", sa.Integer, default=1, nullable=False),
        sa.Column("performed_by", sa.String(255), nullable=False),
        sa.Column("notes", sa.Text, nullable=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_movements_item_date", "movement_records", ["item_id", "created_at"])
    op.create_index("ix_movements_location_date", "movement_records", ["from_location_id", "created_at"])

    # --- condition_assessments ---
    op.create_table(
        "condition_assessments",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("item_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("inventory_items.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("assessed_by", sa.String(255), nullable=False),
        sa.Column("overall_condition", sa.Enum("Mint", "Near Mint", "Excellent", "Good", "Light Played", "Played", "Poor", name="card_condition", create_type=False), nullable=False),
        sa.Column("centering", sa.Integer, nullable=False),
        sa.Column("corners", sa.Integer, nullable=False),
        sa.Column("edges", sa.Integer, nullable=False),
        sa.Column("surface", sa.Integer, nullable=False),
        sa.Column("notes", sa.Text, nullable=True),
        sa.Column("images", postgresql.JSONB, default=[], nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_check_constraint("ck_centering_range", "condition_assessments", "centering BETWEEN 0 AND 100")
    op.create_check_constraint("ck_corners_range", "condition_assessments", "corners BETWEEN 0 AND 100")
    op.create_check_constraint("ck_edges_range", "condition_assessments", "edges BETWEEN 0 AND 100")
    op.create_check_constraint("ck_surface_range", "condition_assessments", "surface BETWEEN 0 AND 100")

    # --- album_cards ---
    op.create_table(
        "album_cards",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("album_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("albums.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("item_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("inventory_items.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("position", sa.Integer, default=0, nullable=False),
        sa.Column("page", sa.Integer, default=1, nullable=False),
        sa.Column("slot", sa.Integer, default=1, nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_unique_constraint("uq_album_position", "album_cards", ["album_id", "position"])
    op.create_unique_constraint("uq_album_item", "album_cards", ["album_id", "item_id"])
    op.create_index("ix_album_cards_album_page", "album_cards", ["album_id", "page"])

    # --- duplicate_groups ---
    op.create_table(
        "duplicate_groups",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("card_id", sa.String(100), nullable=False, index=True),
        sa.Column("card_name", sa.String(200), nullable=False),
        sa.Column("card_set_id", sa.String(100), nullable=False),
        sa.Column("policy", sa.Enum("keep_best_condition", "keep_first", "keep_all", "manual", name="duplicate_policy", create_type=False), default="keep_best_condition", nullable=False),
        sa.Column("status", sa.Enum("pending", "resolved", "ignored", name="duplicate_status", create_type=False), default="pending", nullable=False, index=True),
        sa.Column("owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("resolved_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("resolved_by", sa.String(255), nullable=True),
        sa.Column("resolution_action", sa.Enum("merge", "keep_separate", "move_to_album", "trade", "sell", name="resolution_action", create_type=False), nullable=True),
        sa.Column("notes", sa.Text, nullable=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_duplicates_owner_status", "duplicate_groups", ["owner_id", "status"])
    op.create_index("ix_duplicates_card_owner", "duplicate_groups", ["card_id", "owner_id"])

    # --- duplicate_instances ---
    op.create_table(
        "duplicate_instances",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("group_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("duplicate_groups.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("item_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("inventory_items.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("is_primary", sa.Boolean, default=False, nullable=False),
        sa.Column("condition_score", sa.Integer, default=0, nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_unique_constraint("uq_duplicate_item", "duplicate_instances", ["group_id", "item_id"])

    # --- duplicate_resolutions ---
    op.create_table(
        "duplicate_resolutions",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("group_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("duplicate_groups.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("action", sa.Enum("merge", "keep_separate", "move_to_album", "trade", "sell", name="resolution_action", create_type=False), nullable=False),
        sa.Column("kept_item_ids", postgresql.JSONB, default=[], nullable=False),
        sa.Column("moved_to_album_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("albums.id", ondelete="SET NULL"), nullable=True),
        sa.Column("trade_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("sale_price", sa.Numeric(12, 2), nullable=True),
        sa.Column("resolved_by", sa.String(255), nullable=False),
        sa.Column("notes", sa.Text, nullable=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )

    # --- collection_value_history ---
    op.create_table(
        "collection_value_history",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("collection_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("collections.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("day", sa.Date, nullable=False, index=True),
        sa.Column("total_value", sa.Numeric(12, 2), default=0, nullable=False),
        sa.Column("card_count", sa.Integer, default=0, nullable=False),
        sa.Column("currency", sa.String(3), default="EUR", nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_unique_constraint("uq_collection_value_day", "collection_value_history", ["collection_id", "day"])
    op.create_index("ix_collection_value_history_date", "collection_value_history", ["day"])

    # --- price_trends ---
    op.create_table(
        "price_trends",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("card_id", sa.String(100), nullable=False, index=True),
        sa.Column("card_name", sa.String(200), nullable=False),
        sa.Column("card_set_id", sa.String(100), nullable=False),
        sa.Column("day", sa.Date, nullable=False, index=True),
        sa.Column("price_normal", sa.Numeric(10, 2), nullable=True),
        sa.Column("price_foil", sa.Numeric(10, 2), nullable=True),
        sa.Column("price_holofoil", sa.Numeric(10, 2), nullable=True),
        sa.Column("currency", sa.String(3), default="EUR", nullable=False),
        sa.Column("source", sa.String(50), default="tcgplayer", nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_unique_constraint("uq_price_trend", "price_trends", ["card_id", "day", "currency", "source"])
    op.create_index("ix_price_trends_card_date", "price_trends", ["card_id", "day"])

    # --- set_completion_stats ---
    op.create_table(
        "set_completion_stats",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("collection_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("collections.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("set_id", sa.String(100), nullable=False, index=True),
        sa.Column("set_name", sa.String(200), nullable=False),
        sa.Column("set_code", sa.String(50), nullable=False),
        sa.Column("owned_count", sa.Integer, default=0, nullable=False),
        sa.Column("total_count", sa.Integer, default=0, nullable=False),
        sa.Column("completion_percentage", sa.Numeric(5, 2), default=0, nullable=False),
        sa.Column("missing_cards", postgresql.JSONB, default=[], nullable=False),
        sa.Column("last_updated", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_unique_constraint("uq_set_completion", "set_completion_stats", ["collection_id", "set_id"])
    op.create_index("ix_set_completion_percentage", "set_completion_stats", ["completion_percentage"])

    # --- export_jobs ---
    op.create_table(
        "export_jobs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("format", sa.Enum("csv", "json", "xlsx", "pdf", "tcgplayer", "cardmarket", "deckbox", name="export_format", create_type=False), nullable=False),
        sa.Column("scope", sa.Enum("all", "inventory", "collection", "album", "wishlist", name="export_scope", create_type=False), default="all", nullable=False),
        sa.Column("collection_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("collections.id", ondelete="SET NULL"), nullable=True),
        sa.Column("album_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("albums.id", ondelete="SET NULL"), nullable=True),
        sa.Column("filters", postgresql.JSONB, default={}, nullable=False),
        sa.Column("status", sa.Enum("pending", "processing", "completed", "failed", name="export_status", create_type=False), default="pending", nullable=False, index=True),
        sa.Column("download_url", sa.String(500), nullable=True),
        sa.Column("file_size", sa.Integer, nullable=True),
        sa.Column("record_count", sa.Integer, nullable=True),
        sa.Column("error_message", sa.Text, nullable=True),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_export_jobs_owner_status", "export_jobs", ["owner_id", "status"])

    # --- import_jobs ---
    op.create_table(
        "import_jobs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("format", sa.Enum("csv", "json", "xlsx", "tcgplayer", "cardmarket", "deckbox", name="import_format", create_type=False), nullable=False),
        sa.Column("target_collection_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("collections.id", ondelete="SET NULL"), nullable=True),
        sa.Column("conflict_resolution", sa.Enum("skip", "update", "create_new", name="conflict_resolution", create_type=False), default="skip", nullable=False),
        sa.Column("dry_run", sa.Boolean, default=True, nullable=False),
        sa.Column("status", sa.Enum("pending", "processing", "completed", "failed", name="import_status", create_type=False), default="pending", nullable=False, index=True),
        sa.Column("imported_count", sa.Integer, default=0, nullable=False),
        sa.Column("updated_count", sa.Integer, default=0, nullable=False),
        sa.Column("skipped_count", sa.Integer, default=0, nullable=False),
        sa.Column("errors", postgresql.JSONB, default=[], nullable=False),
        sa.Column("error_message", sa.Text, nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_import_jobs_owner_status", "import_jobs", ["owner_id", "status"])

    # --- backup_jobs ---
    op.create_table(
        "backup_jobs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("owner_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("include_images", sa.Boolean, default=False, nullable=False),
        sa.Column("encryption_password", sa.String(255), nullable=True),
        sa.Column("status", sa.Enum("pending", "processing", "completed", "failed", name="backup_status", create_type=False), default="pending", nullable=False, index=True),
        sa.Column("download_url", sa.String(500), nullable=True),
        sa.Column("file_size", sa.Integer, nullable=True),
        sa.Column("tables_included", postgresql.JSONB, default=[], nullable=False),
        sa.Column("record_counts", postgresql.JSONB, default={}, nullable=False),
        sa.Column("error_message", sa.Text, nullable=True),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_backup_jobs_owner_status", "backup_jobs", ["owner_id", "status"])

    # --- sync_status ---
    op.create_table(
        "sync_status",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("device_id", sa.String(100), nullable=False, index=True),
        sa.Column("device_name", sa.String(200), nullable=True),
        sa.Column("device_type", sa.String(50), nullable=True),
        sa.Column("last_sync_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("pending_changes", sa.Integer, default=0, nullable=False),
        sa.Column("conflicts_count", sa.Integer, default=0, nullable=False),
        sa.Column("last_error", sa.Text, nullable=True),
        sa.Column("app_version", sa.String(50), nullable=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_unique_constraint("uq_sync_device", "sync_status", ["user_id", "device_id"])
    op.create_index("ix_sync_status_user_synced", "sync_status", ["user_id", "last_sync_at"])

    # --- push_subscriptions ---
    op.create_table(
        "push_subscriptions",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("endpoint", sa.String(500), nullable=False),
        sa.Column("p256dh", sa.String(200), nullable=False),
        sa.Column("auth", sa.String(200), nullable=False),
        sa.Column("user_agent", sa.String(500), nullable=True),
        sa.Column("topics", postgresql.JSONB, default=[], nullable=False),
        sa.Column("is_active", sa.Boolean, default=True, nullable=False),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_unique_constraint("uq_push_endpoint", "push_subscriptions", ["user_id", "endpoint"])

    # --- offline_queue ---
    op.create_table(
        "offline_queue",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("device_id", sa.String(100), nullable=False),
        sa.Column("action", sa.String(100), nullable=False),
        sa.Column("resource_type", sa.String(100), nullable=False),
        sa.Column("resource_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("payload", postgresql.JSONB, default={}, nullable=False),
        sa.Column("retries", sa.Integer, default=0, nullable=False),
        sa.Column("max_retries", sa.Integer, default=5, nullable=False),
        sa.Column("last_error", sa.Text, nullable=True),
        sa.Column("processed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )
    op.create_index("ix_offline_queue_user_pending", "offline_queue", ["user_id", "processed_at"])
    op.create_index("ix_offline_queue_action", "offline_queue", ["action"])

    # --- audit_logs ---
    op.create_table(
        "audit_logs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True, default=sa.text("gen_random_uuid()")),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True),
        sa.Column("action", sa.String(100), nullable=False, index=True),
        sa.Column("resource_type", sa.String(100), nullable=False, index=True),
        sa.Column("resource_id", postgresql.UUID(as_uuid=True), nullable=True, index=True),
        sa.Column("details", postgresql.JSONB, default={}, nullable=False),
        sa.Column("ip_address", sa.String(45), nullable=True),
        sa.Column("user_agent", sa.String(500), nullable=True),
        sa.Column("is_deleted", sa.Boolean, default=False, nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_audit_logs_user_action", "audit_logs", ["user_id", "action"])
    op.create_index("ix_audit_logs_resource", "audit_logs", ["resource_type", "resource_id"])
    op.create_index("ix_audit_logs_created", "audit_logs", ["created_at"])


def downgrade() -> None:
    # Eliminar taules en ordre invers
    op.drop_table("audit_logs")
    op.drop_table("offline_queue")
    op.drop_table("push_subscriptions")
    op.drop_table("sync_status")
    op.drop_table("backup_jobs")
    op.drop_table("import_jobs")
    op.drop_table("export_jobs")
    op.drop_table("set_completion_stats")
    op.drop_table("price_trends")
    op.drop_table("collection_value_history")
    op.drop_table("duplicate_resolutions")
    op.drop_table("duplicate_instances")
    op.drop_table("duplicate_groups")
    op.drop_table("album_cards")
    op.drop_table("albums")
    op.drop_table("condition_assessments")
    op.drop_table("movement_records")
    op.drop_table("locations")
    op.drop_table("inventory_items")
    op.drop_table("collections")
    op.drop_table("users")

    # Eliminar enums
    for enum_name in [
        "user_role", "card_condition", "location_type", "movement_reason",
        "duplicate_policy", "duplicate_status", "resolution_action",
        "export_format", "export_scope", "export_status",
        "import_format", "conflict_resolution", "import_status",
        "backup_status",
    ]:
        op.execute(f"DROP TYPE IF EXISTS {enum_name} CASCADE")