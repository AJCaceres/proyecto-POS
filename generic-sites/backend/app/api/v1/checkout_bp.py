from flask import Blueprint, request, jsonify, current_app, g
from app.payments.dummy import DummyGateway

bp = Blueprint('checkout', __name__)

@bp.route('/checkout/cart', methods=['POST'])
def cart():
    data = request.get_json() or {}
    # minimal: echo cart
    return jsonify({'cart': data})

@bp.route('/checkout/place-order', methods=['POST'])
def place_order():
    data = request.get_json() or {}
    # build fake order
    order = {'id': 1, 'tenant': g.tenant, 'status': 'created', 'total': data.get('total', 0)}
    return jsonify({'order': order})

@bp.route('/checkout/start-payment', methods=['POST'])
def start_payment():
    data = request.get_json() or {}
    gateway = DummyGateway()
    result = gateway.start_payment(data.get('order', {}))
    return jsonify(result)

@bp.route('/checkout/confirm-payment', methods=['POST'])
def confirm_payment():
    data = request.get_json() or {}
    gateway = DummyGateway()
    result = gateway.confirm(data)
    return jsonify(result)
