#!/usr/bin/env python3
"""
Startup script for the Tech Trends backend.
This script initializes the database and starts the FastAPI server.
"""
import uvicorn
import sys
from pathlib import Path

# Add the project root to Python path
project_root = str(Path(__file__).parent)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.models.db_models import init_db
from src.config import settings

def start_server():
    """Initialize database and start the FastAPI server."""
    print("🚀 Starting Tech Trends Backend...")
    
    # Initialize the database
    print("🛢️  Initializing database...")
    try:
        init_db()
        print("✅ Database initialized successfully")
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        return
    
    # Start the FastAPI server
    print(f"🌐 Starting server on http://{settings.HOST}:{settings.PORT}")
    print("📚 API documentation available at /docs")
    print("🛑 Press Ctrl+C to stop the server")
    
    uvicorn.run(
        "src.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    start_server()
