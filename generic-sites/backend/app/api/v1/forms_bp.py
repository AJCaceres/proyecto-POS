from flask import Blueprint, request, jsonify, current_app, g
from app.core.db import SessionLocal

bp = Blueprint('forms', __name__)

@bp.route('/forms/<form_key>')
def get_form(form_key):
    try:
        data = current_app.json_loader.load(g.tenant, 'forms.json')
        form = data.get(form_key)
    except Exception:
        form = None
    if not form:
        return jsonify({'msg': 'no encontrado'}), 404
    return jsonify(form)

@bp.route('/forms/<form_key>/submit', methods=['POST'])
def submit_form(form_key):
    data = request.get_json() or {}
    # store as lead in simple file for placeholder
    # In real use, insert into DB
    print(f'Lead for {form_key}:', data)
    return jsonify({'status': 'ok'})
