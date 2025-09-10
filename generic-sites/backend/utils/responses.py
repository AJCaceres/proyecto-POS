def _wrap(ok, data=None, message=None, code=None, **meta):
    body = {'ok': ok}
    if data is not None:
        body['data'] = data
    if message or code:
        body['error'] = {'message': message, 'code': code}
    if meta:
        body['meta'] = meta
    return body


def ok(data=None, **meta):
    return (_wrap(True, data, **meta), 200)

def created(data=None):
    return (_wrap(True, data), 201)

def bad_request(m='Bad request', code='bad_request'):
    return (_wrap(False, None, m, code), 400)

def unauthorized(m='Unauthorized'):
    return (_wrap(False, None, m, 'unauthorized'), 401)

def forbidden(m='Forbidden'):
    return (_wrap(False, None, m, 'forbidden'), 403)

def not_found(m='Not found'):
    return (_wrap(False, None, m, 'not_found'), 404)

def server_error(m='Server error'):
    return (_wrap(False, None, m, 'server_error'), 500)
