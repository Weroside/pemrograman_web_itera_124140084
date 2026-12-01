from alembic import context

from katalog.db import engine_database
from katalog.models import Base

with engine_database().connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
