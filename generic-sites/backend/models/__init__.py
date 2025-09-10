# models package for gradual migration
# For now re-export legacy models
try:
    from app.domain.models.models import *
except Exception:
    pass
