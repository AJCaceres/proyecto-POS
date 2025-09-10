from flask import g
from flask_jwt_extended import JWTManager, create_access_token, get_jwt_identity, verify_jwt_in_request
from functools import wraps

jwt = JWTManager()


def auth_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        g.current_user = get_jwt_identity()
        return fn(*args, **kwargs)
    return wrapper


def roles_required(*roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            identity = get_jwt_identity()
            user_roles = identity.get('roles', []) if isinstance(identity, dict) else []
            for r in roles:
                if r not in user_roles:
                    from flask import jsonify
                    return jsonify({'msg': 'forbidden'}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator
