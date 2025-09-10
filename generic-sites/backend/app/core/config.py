import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'change-me')
    JWT_SECRET = os.getenv('JWT_SECRET', 'change-me')
    DB_HOST = os.getenv('DB_HOST', 'mysql')
    DB_PORT = int(os.getenv('DB_PORT', '3306'))
    DB_USER = os.getenv('DB_USER', 'app')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'app')
    DB_NAME = os.getenv('DB_NAME', 'generic_sites')
    DEFAULT_TENANT = os.getenv('DEFAULT_TENANT', 'default')
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*')
    CONFIGS_PATH = os.getenv('CONFIGS_PATH', '/configs/tenants')
    JSON_CACHE_TTL = int(os.getenv('JSON_CACHE_TTL', '5'))
