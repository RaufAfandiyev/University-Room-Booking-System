"""Create rooms and bookings tables."""
from alembic import op
import sqlalchemy as sa
revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None
def upgrade():
    op.create_table("rooms", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("name", sa.String(100), nullable=False, unique=True), sa.Column("capacity", sa.Integer(), nullable=False), sa.Column("location", sa.String(150), nullable=False))
    op.create_table("bookings", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("room_id", sa.Integer(), sa.ForeignKey("rooms.id"), nullable=False), sa.Column("booked_by", sa.String(120), nullable=False), sa.Column("purpose", sa.String(250), nullable=False), sa.Column("start_at", sa.DateTime(), nullable=False), sa.Column("end_at", sa.DateTime(), nullable=False), sa.Column("status", sa.String(20), nullable=False, server_default="confirmed"), sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.func.now()))
    op.create_index("ix_bookings_room_time", "bookings", ["room_id", "start_at", "end_at"])
    # PostgreSQL enforces the no-overlap rule even for simultaneous requests.
    bind = op.get_bind()
    if bind.dialect.name == "postgresql":
        op.execute("CREATE EXTENSION IF NOT EXISTS btree_gist")
        op.execute("ALTER TABLE bookings ADD CONSTRAINT ex_bookings_no_overlap EXCLUDE USING gist (room_id WITH =, tsrange(start_at, end_at, '[)') WITH &&) WHERE (status = 'confirmed')")
def downgrade():
    if op.get_bind().dialect.name == "postgresql":
        op.execute("ALTER TABLE bookings DROP CONSTRAINT IF EXISTS ex_bookings_no_overlap")
    op.drop_index("ix_bookings_room_time", table_name="bookings")
    op.drop_table("bookings")
    op.drop_table("rooms")
