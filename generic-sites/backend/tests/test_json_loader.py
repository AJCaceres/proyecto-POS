import os
from app.core.json_loader import JsonLoader


def test_load_default_pages():
    cfg = os.path.join(os.getcwd(), 'configs', 'tenants')
    loader = JsonLoader(config_path=cfg)
    data = loader.load('default', 'pages.json')
    assert 'pages' in data
