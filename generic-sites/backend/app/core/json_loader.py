import json
import os
import time
from jsonschema import validate, ValidationError

class JsonLoader:
    def __init__(self, config_path):
        self.config_path = config_path
        self.cache = {}

    def _path(self, tenant, filename):
        return os.path.join(self.config_path, tenant, filename)

    def load(self, tenant, filename):
        key = f"{tenant}:{filename}"
        path = self._path(tenant, filename)
        try:
            mtime = os.path.getmtime(path)
        except FileNotFoundError:
            raise
        cached = self.cache.get(key)
        if cached and cached['mtime'] == mtime:
            return cached['data']
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        # validation could be added here using schemas folder
        self.cache[key] = {'mtime': mtime, 'data': data}
        return data
