"""
Configuration management for M6r Portfolio
"""

import os

from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Base configuration"""

    # Flask
    SECRET_KEY = os.environ.get("SECRET_KEY") or "dev-secret-key-change-me"
    FLASK_APP = os.environ.get("FLASK_APP", "app.py")

    # Server
    PORT = int(os.environ.get("PORT", 5000))
    HOST = os.environ.get("HOST", "0.0.0.0")

    # Database
    DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///portfolio.db")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Email
    MAIL_SERVER = os.environ.get("MAIL_SERVER", "smtp.gmail.com")
    MAIL_PORT = int(os.environ.get("MAIL_PORT", 587))
    MAIL_USE_TLS = os.environ.get("MAIL_USE_TLS", "True") == "True"
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD")
    MAIL_DEFAULT_SENDER = os.environ.get("MAIL_DEFAULT_SENDER", "www@m6r.site")
    ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "www@m6r.site")

    # Portfolio Owner Info
    OWNER_NAME = "M6r IT solutions"
    OWNER_TITLE = "Software Producer"
    OWNER_EMAIL = "www@m6r.site"
    OWNER_PHONE = "+966 559 707 955"
    OWNER_WEBSITE = "www.m6r.dev"  # Primary domain
    OWNER_ALT_WEBSITE = "www.m6r.site"  # Secondary domain
    OWNER_LOCATION = "Saudi Arabia"

    # Security
    RATE_LIMIT_ENABLED = os.environ.get("RATE_LIMIT_ENABLED", "True") == "True"
    CORS_ENABLED = os.environ.get("CORS_ENABLED", "True") == "True"
    ALLOWED_ORIGINS = os.environ.get(
        "ALLOWED_ORIGINS",
        "http://localhost:5000,https://m6r.dev,https://www.m6r.dev,https://m6r.site,https://www.m6r.site",
    ).split(",")

    # Logging
    LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO")
    LOG_FILE = os.environ.get("LOG_FILE", "app.log")

    # Caching
    ENABLE_CACHING = os.environ.get("ENABLE_CACHING", "True") == "True"
    CACHE_TYPE = os.environ.get("CACHE_TYPE", "simple")
    CACHE_DEFAULT_TIMEOUT = int(os.environ.get("CACHE_DEFAULT_TIMEOUT", 300))

    # Contact Form
    MAX_MESSAGE_LENGTH = int(os.environ.get("MAX_MESSAGE_LENGTH", 5000))
    MIN_MESSAGE_LENGTH = int(os.environ.get("MIN_MESSAGE_LENGTH", 10))

    JSON_SORT_KEYS = False

    PORTFOLIO = {
        "name": "M6r IT solutions",
        "title": "Software Producer",
        "bio": "Building digital experiences with cutting-edge technology",
        "email": "www@m6r.site",
        "phone": "+966 559 707 955",
        "website": "www.m6r.dev",
        "alt_website": "www.m6r.site",
        "location": "Saudi Arabia",
        "social": {
            "github": "https://github.com",
            "linkedin": "https://linkedin.com",
            "twitter": "https://twitter.com",
            "whatsapp": "https://wa.me/966559707955",
        },
        "stats": {
            "projects_completed": 15,
            "clients_served": 8,
            "years_experience": 3,
            "tech_stack_count": 12,
            "uptime": "99.9%",
            "satisfaction_rate": "98%",
        },
        "skills": [
            {"name": "Python", "level": 95, "category": "Backend"},
            {"name": "Flask", "level": 90, "category": "Backend"},
            {"name": "JavaScript", "level": 88, "category": "Frontend"},
            {"name": "React", "level": 85, "category": "Frontend"},
            {"name": "HTML/CSS", "level": 92, "category": "Frontend"},
            {"name": "SQL", "level": 87, "category": "Database"},
            {"name": "AI/ML", "level": 80, "category": "AI"},
            {"name": "APIs", "level": 89, "category": "Backend"},
            {"name": "Docker", "level": 75, "category": "DevOps"},
            {"name": "Git", "level": 93, "category": "Tools"},
            {"name": "Flutter", "level": 82, "category": "Mobile"},
            {"name": "Figma Design", "level": 80, "category": "Design"},
            {"name": "Node.js", "level": 86, "category": "Backend"},
            {"name": "AWS", "level": 78, "category": "Cloud"},
            {"name": "MongoDB", "level": 82, "category": "Database"},
            {"name": "GraphQL", "level": 76, "category": "Backend"},
        ],
        "testimonials": [
            {
                "id": 1,
                "name": "Ahmed Hassan",
                "role": "CEO, Tech Innovations",
                "text": "Outstanding work!",
                "rating": 5,
                "image": "👨‍💼",
            },
            {
                "id": 2,
                "name": "Fatima Mohammed",
                "role": "Product Manager",
                "text": "Professional and reliable.",
                "rating": 5,
                "image": "👩‍💼",
            },
            {
                "id": 3,
                "name": "Hassan Ibrahim",
                "role": "Founder",
                "text": "Best developer!",
                "rating": 5,
                "image": "👨‍💻",
            },
        ],
        "case_studies": [
            {
                "id": 1,
                "title": "E-Commerce Redesign",
                "challenge": "Legacy system",
                "solution": "Built React/Flask",
                "result": "300% performance",
                "technologies": ["React", "Flask", "PostgreSQL"],
                "duration": "3 months",
            },
            {
                "id": 2,
                "title": "AI Dashboard",
                "challenge": "Real-time data",
                "solution": "ML models",
                "result": "40 hours saved/week",
                "technologies": ["Python", "TensorFlow"],
                "duration": "2 months",
            },
        ],
        "faq": [
            {
                "id": 1,
                "question": "What is your typical project timeline?",
                "answer": "Simple: 1-2 weeks. Medium: 1-3 months. " "Complex: 3-6 months.",
            },
            {
                "id": 2,
                "question": "Do you provide post-launch support?",
                "answer": "Yes, 30 days free. Extended packages available.",
            },
            {
                "id": 3,
                "question": "What technologies do you specialize in?",
                "answer": "Python, JavaScript, React, Flutter, AI/ML, Docker.",
            },
            {
                "id": 4,
                "question": "Can you handle large-scale projects?",
                "answer": "Yes, enterprise-level applications.",
            },
            {
                "id": 5,
                "question": "What's your process?",
                "answer": "Discovery → Planning → Development → Testing → " "Deployment → Support",
            },
            {
                "id": 6,
                "question": "Do you offer maintenance?",
                "answer": "Yes, flexible maintenance packages available.",
            },
        ],
        "pricing_plans": [
            {
                "id": 1,
                "name": "Starter",
                "price": 1500,
                "currency": "SAR",
                "duration": "per project",
                "features": ["Basic website", "5 pages", "Responsive"],
                "best_for": "Small businesses",
            },
            {
                "id": 2,
                "name": "Professional",
                "price": 5000,
                "currency": "SAR",
                "duration": "per project",
                "features": ["Custom website", "APIs", "Analytics"],
                "best_for": "Growing companies",
                "popular": True,
            },
            {
                "id": 3,
                "name": "Enterprise",
                "price": "Custom",
                "currency": "SAR",
                "duration": "negotiable",
                "features": ["24/7 Support", "Dedicated team", "Custom"],
                "best_for": "Corporations",
            },
        ],
        "products": [
            {
                "id": 1,
                "title": "wassistant.site",
                "description": "WhatsApp AI Assistant Platform - Intelligent automation for seamless communication",
                "category": "Web App",
                "image": "https://wassistant.site/static/cover.png",
                "link": "https://wassistant.site/",
                "tags": ["Python", "Flask", "AI", "WhatsApp"],
            },
            {
                "id": 2,
                "title": "E-Commerce Solution",
                "description": "Full-stack platform",
                "category": "Web App",
                "image": "https://via.placeholder.com/400x300",
                "link": "#",
                "tags": ["React", "Node.js"],
            },
            {
                "id": 3,
                "title": "AI Analytics Dashboard",
                "description": "Real-time analytics",
                "category": "Dashboard",
                "image": "https://via.placeholder.com/400x300",
                "link": "#",
                "tags": ["Python", "TensorFlow"],
            },
            {
                "id": 4,
                "title": "Mobile Fitness Tracker",
                "description": "Fitness tracking app",
                "category": "Mobile App",
                "image": "https://via.placeholder.com/400x300",
                "link": "#",
                "tags": ["Flutter"],
            },
            {
                "id": 5,
                "title": "Portfolio Development",
                "description": "Portfolio service",
                "category": "Service",
                "image": "https://via.placeholder.com/400x300",
                "link": "#",
                "tags": ["Web Design"],
                "price": "707 SAR",
            },
        ],
        "services": [
            {
                "icon": "⚡",
                "title": "Web Development",
                "description": "Modern web applications",
                "features": ["React", "Flask"],
            },
            {
                "icon": "🤖",
                "title": "AI Integration",
                "description": "ML solutions",
                "features": ["ML Models", "NLP"],
            },
            {
                "icon": "📱",
                "title": "Mobile Apps",
                "description": " Cross-platform apps",
                "features": ["iOS", "Android"],
            },
            {
                "icon": "🔧",
                "title": "Custom Tools",
                "description": "Tailored solutions",
                "features": ["APIs", "Automation"],
            },
            {
                "icon": "🎨",
                "title": "UI/UX Design",
                "description": "Modern interface design",
                "features": ["Figma", "Prototyping"],
            },
            {
                "icon": "☁️",
                "title": "Cloud & DevOps",
                "description": "Deployment management",
                "features": ["Docker", "CI/CD"],
            },
        ],
    }


class DevelopmentConfig(Config):
    """Development configuration"""

    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""

    DEBUG = False
    TESTING = False


class TestingConfig(Config):
    """Testing configuration"""

    TESTING = True
    DEBUG = True
    DATABASE_URL = "sqlite:///test.db"
    SQLALCHEMY_DATABASE_URI = DATABASE_URL


# Configuration dictionary
config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
    "default": DevelopmentConfig,
}


def get_config(env=None):
    """Get configuration based on environment"""
    if env is None:
        env = os.environ.get("FLASK_ENV", "development")
    return config.get(env, config["default"])
