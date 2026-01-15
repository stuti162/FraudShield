"""
Configuration settings for FraudShield backend
"""

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application configuration"""
    
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    SECRET_KEY = os.getenv('SECRET_KEY', 'fraudshield-secret-key-2024')
    
    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://localhost/fraudshield')
    REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379')
    
    # Model settings
    MODEL_PATH = os.getenv('MODEL_PATH', './models/trained/')
    DEFAULT_CONTAMINATION = 0.1
    DEFAULT_N_ESTIMATORS = 100
    
    # API settings
    API_RATE_LIMIT = 1000
    MAX_BATCH_SIZE = 10000
    
    # Security
    JWT_SECRET = os.getenv('JWT_SECRET', 'jwt-secret-key')
    JWT_EXPIRY_HOURS = 24
