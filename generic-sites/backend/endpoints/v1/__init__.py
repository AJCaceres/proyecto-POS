from flask import Blueprint

bp = Blueprint('v1', __name__, url_prefix='/v1')

# Existing blueprints will be imported and registered here gradually
try:
    from app.api.v1 import health_bp, settings_bp, content_bp, catalog_bp, checkout_bp, forms_bp, auth_bp
    # register them here as needed
except Exception:
    pass
