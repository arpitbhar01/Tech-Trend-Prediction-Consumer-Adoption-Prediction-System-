import sys
import os
from pathlib import Path

# Add the project root to the Python path
sys.path.append(str(Path(__file__).parent))

from src.models.db_models import init_db, Base, engine
from src.config import settings

def initialize_database():
    """Initialize the database by creating all tables."""
    print("Initializing database...")
    
    # Create data directory if it doesn't exist
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    # Initialize the database
    init_db()
    print(f"Database initialized at: {settings.DATABASE_URL}")
    
    # Verify tables were created
    from sqlalchemy import inspect
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print("\nTables created:")
    for table in tables:
        print(f"- {table}")

if __name__ == "__main__":
    initialize_database()
