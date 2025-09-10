from flask import Blueprint, request, jsonify
from werkzeug.security import check_password_hash
from flask_jwt_extended import create_access_token

bp = Blueprint('auth', __name__)

# placeholder users store
USERS = {
    'admin@example.com': {'password': 'pbkdf2:sha256:150000$abc$abc', 'roles': ['admin']}
}

@bp.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    email = data.get('email')
    password = data.get('password')
    user = USERS.get(email)
    if not user:
        return jsonify({'msg': 'credenciales inválidas'}), 401
    if not check_password_hash(user['password'], password):
        return jsonify({'msg': 'credenciales inválidas'}), 401
    token = create_access_token(identity={'email': email, 'roles': user['roles']})
    return jsonify({'access_token': token})

@bp.route('/auth/refresh', methods=['POST'])
def refresh():
    # in real impl use refresh tokens
    return jsonify({'msg': 'refresh placeholder'})
