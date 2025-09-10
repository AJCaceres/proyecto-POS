from flask import Blueprint, jsonify, current_app, request, g
from app.core.json_loader import JsonLoader
from app.core.config import Config

bp = Blueprint('settings', __name__)


@bp.before_app_request
def inject_tenant():
    from app.core.multitenancy import get_tenant_from_request
    g.tenant = get_tenant_from_request()


@bp.route('/settings/site')
def site_settings():
    try:
        data = current_app.json_loader.load(g.tenant, 'site.json')
    except Exception:
        data = {}
    return jsonify(data)


@bp.route('/settings/theme')
def theme_settings():
    try:
        data = current_app.json_loader.load(g.tenant, 'theme.json')
    except Exception:
        data = {}
    return jsonify(data)


@bp.route('/settings/layout')
def layout_settings():
    try:
        data = current_app.json_loader.load(g.tenant, 'layout.json')
    except Exception:
        data = {}
    return jsonify(data)


@bp.route('/settings/features')
def features_settings():
    try:
        data = current_app.json_loader.load(g.tenant, 'features.json')
    except Exception:
        data = {}
    return jsonify(data)
