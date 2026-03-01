"""
M6r Configuration Management
Strict type-safe environment validation using Pydantic Settings.
"""

from typing import List, Optional, Dict, Any
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import EmailStr

class SystemSettings(BaseSettings):
    # Flask Configuration
    SECRET_KEY: str = "dev-secret-key-998877"
    FLASK_ENV: str = "development"
    DEBUG: bool = False
    PORT: int = 5000
    
    # Domain Matrix
    PRIMARY_DOMAIN: str = "m6r.dev"
    LEGACY_DOMAIN: str = "m6r.site"
    ALLOWED_ORIGINS: List[str] = [
        "https://m6r.dev",
        "https://www.m6r.dev",
        "https://m6r.site",
        "https://www.m6r.site"
    ]
    
    # Intelligence (OpenAI)
    OPENAI_API_KEY: Optional[str] = None
    AI_MODEL: str = "gpt-4-turbo-preview"
    
    # Infrastructure
    DATABASE_URL: str = "sqlite:///portfolio.db"
    REDIS_URL: str = "redis://localhost:6379/0"
    STRIPE_SECRET_KEY: Optional[str] = None
    
    # Administrative
    ADMIN_EMAIL: EmailStr = "admin@m6r.dev"
    
    # Branding & Portfolio Data (OCPD Enforced)
    PORTFOLIO: Dict[str, Any] = {
        "name": "M6r Development",
        "title": "Software Production",
        "email": "www@m6r.site",
        "phone": "+966 559 707 955",
        "website": "www.m6r.dev",
        "location": "Saudi Arabia",
        "stats": {
            "projects_completed": 15,
            "clients_served": 8,
            "years_experience": 3,
            "tech_stack_count": 12
        },
        "products": [
            {
                "id": 1,
                "title": "wassistant.site",
                "description": "WhatsApp AI Assistant Platform",
                "category": "Web App",
                "image": "/static/images/wassistant.png",
                "link": "https://wassistant.site/",
                "tags": ["Python", "AI", "WhatsApp"]
            }
        ]
    }
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = SystemSettings()
