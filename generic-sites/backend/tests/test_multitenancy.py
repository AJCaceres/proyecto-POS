from app.core.multitenancy import get_tenant_from_request
from flask import Flask


def test_tenant_header():
    app = Flask(__name__)
    with app.test_request_context('/', headers={'X-Tenant': 'default'}):
        t = get_tenant_from_request()
        assert t == 'default'
