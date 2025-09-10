from flask import request, g
from app.core.config import Config


def get_tenant_from_request():
    # priority: header X-Tenant, query param tenant, subdomain
    t = request.headers.get('X-Tenant') or request.args.get('tenant')
    if t:
        return t
    host = request.host.split(':')[0]
    parts = host.split('.')
    if len(parts) > 2:
        return parts[0]
    return Config.DEFAULT_TENANT


def inject_tenant():
    g.tenant = get_tenant_from_request()

