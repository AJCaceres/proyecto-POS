from flask import Blueprint, jsonify, current_app
from time import time

bp = Blueprint('health', __name__)


@bp.route('/health')
def health():
    ok = True
    # quick DB check placeholder
    return jsonify({
        'status': 'ok',
        'time': int(time()),
        'db': ok
    })
