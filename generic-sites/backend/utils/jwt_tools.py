import os
import jwt
from backend.config.settings import JWT_SECRET


def decode_jwt(token):
    return jwt.decode(token, JWT_SECRET, algorithms=['HS256'])


def encode_jwt(payload):
    return jwt.encode(payload, JWT_SECRET, algorithm='HS256')
