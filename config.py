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
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-me'
    FLASK_APP = os.environ.get('FLASK_APP', 'app.py')
    
    # Server
    PORT = int(os.environ.get('PORT', 5000))
    HOST = os.environ.get('HOST', '0.0.0.0')
    
    # Database
    DATABASE_URL = os.environ.get(
        'DATABASE_URL',
        'sqlite:///portfolio.db'
    )
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Email
    MAIL_SERVER = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = int(os.environ.get('MAIL_PORT', 587))
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'True') == 'True'
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    MAIL_DEFAULT_SENDER = os.environ.get('MAIL_DEFAULT_SENDER', 'www@m6r.site')
    ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL', 'www@m6r.site')
    
    # Portfolio Owner Info
    OWNER_NAME = 'Matar al Matar'
    OWNER_TITLE = 'Software Producer'
    OWNER_EMAIL = 'www@m6r.site'
    OWNER_PHONE = '+966 559 707 955'
    OWNER_WEBSITE = 'www.m6r.site'
    OWNER_LOCATION = 'Saudi Arabia'
    
    # Security
    RATE_LIMIT_ENABLED = os.environ.get(
        'RATE_LIMIT_ENABLED',
        'True'
    ) == 'True'
    CORS_ENABLED = os.environ.get('CORS_ENABLED', 'True') == 'True'
    ALLOWED_ORIGINS = os.environ.get(
        'ALLOWED_ORIGINS',
        'http://localhost:5000'
    ).split(',')
    
    # Logging
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    LOG_FILE = os.environ.get('LOG_FILE', 'app.log')
    
    # Caching
    ENABLE_CACHING = os.environ.get('ENABLE_CACHING', 'True') == 'True'
    CACHE_TYPE = os.environ.get('CACHE_TYPE', 'simple')
    CACHE_DEFAULT_TIMEOUT = int(
        os.environ.get('CACHE_DEFAULT_TIMEOUT', 300)
    )
    
    # Contact Form
    MAX_MESSAGE_LENGTH = int(
        os.environ.get('MAX_MESSAGE_LENGTH', 5000)
    )
    MIN_MESSAGE_LENGTH = int(
        os.environ.get('MIN_MESSAGE_LENGTH', 10)
    )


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
    DATABASE_URL = 'sqlite:///test.db'
    SQLALCHEMY_DATABASE_URI = DATABASE_URL


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}


def get_config(env=None):
    """Get configuration based on environment"""
    if env is None:
        env = os.environ.get('FLASK_ENV', 'development')
    return config.get(env, config['default'])
