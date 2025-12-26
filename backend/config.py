import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Application configuration"""
    
    # MongoDB
    MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/ai-study-pal')
    DATABASE_NAME = os.getenv('DATABASE_NAME', 'ai-study-pal')
    
    # Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'dev-jwt-secret-key-change-in-production')
    JWT_ALGORITHM = 'HS256'
    JWT_EXPIRATION_DELTA = 86400  # 24 hours
    
    # Application
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    
    # ML Models
    _base_dir = os.path.dirname(os.path.abspath(__file__))
    _default_model_dir = os.path.join(_base_dir, 'models')
    MODEL_DIR = os.getenv('MODEL_DIR', _default_model_dir)
    # Ensure MODEL_DIR is absolute
    if not os.path.isabs(MODEL_DIR):
        MODEL_DIR = os.path.join(_base_dir, MODEL_DIR)
    GLOVE_EMBEDDINGS_PATH = os.getenv('GLOVE_EMBEDDINGS_PATH', os.path.join(MODEL_DIR, 'glove.6B.100d.txt'))
    
    # CORS
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', 'http://localhost:3000').split(',')
    
    # Rate Limiting
    RATELIMIT_STORAGE_URL = os.getenv('RATELIMIT_STORAGE_URL', 'memory://')
    RATELIMIT_DEFAULT = "100 per minute"

