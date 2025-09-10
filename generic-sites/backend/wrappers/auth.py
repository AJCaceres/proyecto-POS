from functools import wraps
from flask import request, g
from backend.utils.responses import unauthorized, forbidden


def _get_bearer():
    h = request.headers.get('Authorization', '')
    return h.split(' ', 1)[1] if h.startswith('Bearer ') else None


def auth_required(fn):
    @wraps(fn)
    def wrapper(*a, **k):
        token = _get_bearer()
        if not token:
            return unauthorized('Missing token')
        try:
            from backend.utils.jwt_tools import decode_jwt
            payload = decode_jwt(token)
        except Exception:
            return unauthorized('Invalid token')
        # load user - try legacy models location first
        try:
            from backend.models.user import User
        except Exception:
            from app.domain.models.models import User
        user = g.s().query(User).get(payload.get('sub'))
        if not user or getattr(user, 'is_active', True) is False:
            return unauthorized('User inactive')
        g.user = user
        return fn(*a, **k)
    return wrapper


def roles_required(*roles):
    def dec(fn):
        @wraps(fn)
        def wrapper(*a, **k):
            if not getattr(g, 'user', None):
                return unauthorized('Not authenticated')
            try:
                from backend.models.user import Role, UserRole
            except Exception:
                from app.domain.models.models import Role, UserRole
            q = (g.s().query(Role.name)
                 .join(UserRole, UserRole.role_id == Role.id)
                 .filter(UserRole.user_id == g.user.id))
            if not (set(r[0] for r in q.all()) & set(roles)):
                return forbidden('Insufficient role')
            return fn(*a, **k)
        return wrapper
    return dec
