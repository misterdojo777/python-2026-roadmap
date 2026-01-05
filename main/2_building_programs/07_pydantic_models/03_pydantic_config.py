"""
Building Programs 07: Data Models (Part 3 - Pydantic Configuration)
===================================================================

Pydantic isn't just for data; it's also for managing your 
application's settings and environment variables.

Concepts:
- `BaseSettings` (from `pydantic-settings`)
- Loading from environment variables
- Case-insensitivity in configuration
- Validation of secrets
"""

import os
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class AppConfig(BaseSettings):
    """
    Application configuration. 
    It will automatically look for these names in your environment variables!
    """
    # Environment variables are usually uppercase (e.g., APP_NAME)
    app_name: str = "My Automation Tool"
    api_key: str = Field(..., min_length=10) # Required!
    debug: bool = False
    
    # Configuration for the settings model
    model_config = SettingsConfigDict(env_prefix="APP_", case_sensitive=False)

if __name__ == "__main__":
    # Simulate setting environment variables
    os.environ["APP_API_KEY"] = "super-secret-key-123"
    os.environ["APP_DEBUG"] = "True"

    try:
        config = AppConfig()
        print(f"🚀 App Started: {config.app_name}")
        print(f"Debug Mode: {'ON' if config.debug else 'OFF'}")
        print(f"API Key: {config.api_key[:5]}...") # Don't print the whole secret!
        
    except Exception as e:
        print(f"❌ Configuration Error: {e}")

    # CHALLENGE: Try to run this without setting 'APP_API_KEY' and see what happens.
