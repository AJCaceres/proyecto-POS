from flask import Blueprint, jsonify, current_app, g

bp = Blueprint('content', __name__)

@bp.route('/content/pages')
def pages():
    try:
        data = current_app.json_loader.load(g.tenant, 'pages.json')
        pages = [{'slug': p.get('slug'), 'title': p.get('title')} for p in data.get('pages', [])]
    except Exception:
        pages = []
    return jsonify(pages)

@bp.route('/content/page/<slug>')
def page(slug):
    try:
        data = current_app.json_loader.load(g.tenant, 'pages.json')
        p = next((x for x in data.get('pages', []) if x.get('slug') == slug), None)
    except Exception:
        p = None
    if not p:
        return jsonify({'msg': 'no encontrado'}), 404
    return jsonify(p)
