from backend.database.connection import init_db, engine
from backend.database.models import Base

init_db()

print("Database initialized successfully.")
print("Tables:", list(Base.metadata.tables.keys()))

with engine.connect() as connection:
    print("Database connection: OK")
