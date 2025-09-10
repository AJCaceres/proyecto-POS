from app.main import app


def test_health():
    client = app.test_client()
    r = client.get('/v1/health')
    assert r.status_code == 200
