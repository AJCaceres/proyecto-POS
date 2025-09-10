from flask import g


def init_request_hooks(app):
    @app.before_request
    def _before():
        # lazy session per-request
        g.__session = None

        def _get_session():
            if getattr(g, '__session', None) is None:
                try:
                    from backend.utils.db import SessionLocal
                except Exception:
                    from app.core.db import SessionLocal
                g.__session = SessionLocal()
            return g.__session

        g.s = _get_session
        g.user = None

    @app.teardown_request
    def _teardown(exc):
        sess = getattr(g, '__session', None)
        if sess is not None:
            try:
                sess.close()
            finally:
                g.__session = None
