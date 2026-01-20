"""
Configuration module for retrieving settings from environment variables.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / '.env')


class Config:
    """Configuration class for environment variables."""
    
    # Django settings
    SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-^q4_pf6u$_t_$9lk+div5fa(#*b#po%z87e)rd3@1ek6&4!$dc')
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '*').split(',')
    
    # Database settings
    DB_NAME = os.getenv('DB_NAME', 'students_db')
    DB_USER = os.getenv('DB_USER', 'postgres')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'postgres')
    DB_HOST = os.getenv('DB_HOST', 'db')
    DB_PORT = os.getenv('DB_PORT', '5432')
    
    # Application settings
    TIME_ZONE = os.getenv('TIME_ZONE', 'UTC')
    LANGUAGE_CODE = os.getenv('LANGUAGE_CODE', 'en-us')

