import requests
import os

BASE = os.getenv('BASE_URL', 'http://localhost:8000')


def check_health():
    r = requests.get(f"{BASE}/v1/health")
    print('health', r.status_code, r.text)
    return r.ok


def list_routes():
    r = requests.get(f"{BASE}/v1/openapi.json")
    print('openapi', r.status_code)
    return r.ok


if __name__ == '__main__':
    ok = check_health()
    ok = ok and list_routes()
    print('SMOKE OK' if ok else 'SMOKE FAIL')
    exit(0 if ok else 2)
