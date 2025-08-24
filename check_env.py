#!/usr/bin/env python3
"""
Environment configuration checker for Tech Trends.
Verifies that all required environment variables are properly set.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

def check_environment():
    """Check if all required environment variables are set."""
    print("🔍 Checking environment configuration...")
    
    # Load .env file if it exists
    env_path = Path('.') / '.env'
    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
        print(f"✅ Loaded environment variables from {env_path}")
    
    # Required environment variables
    required_vars = [
        'DATABASE_URL',
        'NEWS_API_KEY',
        'REDDIT_CLIENT_ID',
        'REDDIT_CLIENT_SECRET',
        'TWITTER_BEARER_TOKEN'
    ]
    
    # Check each required variable
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    # Report status
    if missing_vars:
        print("❌ Missing required environment variables:")
        for var in missing_vars:
            print(f"  - {var}")
        print("\n💡 Please set these variables in your .env file")
        return False
    
    print("✅ All required environment variables are set")
    return True

if __name__ == "__main__":
    if check_environment():
        print("\n✨ Environment is properly configured!")
        print("You can now start the backend with: python start_backend.py")
    else:
        print("\n❌ Please fix the missing environment variables and try again")
