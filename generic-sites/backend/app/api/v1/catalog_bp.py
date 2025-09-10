from flask import Blueprint, jsonify, current_app, g, request

bp = Blueprint('catalog', __name__)

@bp.route('/catalog/categories')
def categories():
    try:
        data = current_app.json_loader.load(g.tenant, 'catalog.json')
        cats = data.get('categories', [])
    except Exception:
        cats = []
    return jsonify(cats)

@bp.route('/catalog/products')
def products():
    try:
        data = current_app.json_loader.load(g.tenant, 'catalog.json')
        products = data.get('products', [])
    except Exception:
        products = []
    # simple filters
    category = request.args.get('category')
    if category:
        products = [p for p in products if p.get('category') == category]
    return jsonify(products)

@bp.route('/catalog/product/<slug>')
def product(slug):
    try:
        data = current_app.json_loader.load(g.tenant, 'catalog.json')
        products = data.get('products', [])
        p = next((x for x in products if x.get('slug') == slug), None)
    except Exception:
        p = None
    if not p:
        return jsonify({'msg': 'no encontrado'}), 404
    return jsonify(p)
