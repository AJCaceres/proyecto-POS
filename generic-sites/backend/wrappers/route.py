from functools import wraps
from backend.utils.responses import server_error


def route(bp, method='GET', path='/', status=200):
    def dec(fn):
        @wraps(fn)
        def wrapped(*a, **k):
            try:
                resp = fn(*a, **k)
                return resp if isinstance(resp, tuple) else (resp, status)
            except Exception as e:
                # TODO: add logging
                return server_error(str(e))
        bp.add_url_rule(path, view_func=wrapped, methods=[method])
        return wrapped
    return dec
