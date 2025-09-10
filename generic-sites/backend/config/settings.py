import os
from app.core.config import Config as LegacyConfig

# Adapter: expose same names expected in new structure
SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{LegacyConfig.DB_USER}:{LegacyConfig.DB_PASSWORD}@{LegacyConfig.DB_HOST}:{LegacyConfig.DB_PORT}/{LegacyConfig.DB_NAME}"
JWT_SECRET = LegacyConfig.JWT_SECRET
APP_ENV = LegacyConfig.APP_ENV if hasattr(LegacyConfig, 'APP_ENV') else os.getenv('APP_ENV', 'local')
CORS_ORIGINS = LegacyConfig.CORS_ORIGINS
