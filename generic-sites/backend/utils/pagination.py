from flask import request


def parse_pagination(request, default=20, max_limit=100):
    try:
        limit = min(int(request.args.get('limit', default)), max_limit)
    except Exception:
        limit = default
    try:
        page = max(int(request.args.get('page', 1)), 1)
    except Exception:
        page = 1
    return page, limit
