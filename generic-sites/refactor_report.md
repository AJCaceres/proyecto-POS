# Refactor Report

Fecha: 2025-09-09

1) Árbol principal (backend relevante)

backend/
  Dockerfile
  alembic.ini
  requirements.txt
  migrations/
  app/
    __init__.py
    main.py
    openapi/
      swagger.json
    api/
      v1/
        auth_bp.py
        catalog_bp.py
        content_bp.py
        checkout_bp.py
        forms_bp.py
        health_bp.py
        settings_bp.py
    core/
      config.py
      db.py
      json_loader.py
      multitenancy.py
      security.py
      wrappers/
    domain/
      models/
        models.py
    seeds/
      seed.py
    tests/
      test_json_loader.py
      test_multitenancy.py

2) Blueprints y rutas detectadas (v1)

- health_bp (Blueprint 'health')
  - GET /v1/health

- settings_bp (Blueprint 'settings')
  - GET /v1/settings/site
  - GET /v1/settings/theme
  - GET /v1/settings/layout
  - GET /v1/settings/features

- content_bp (Blueprint 'content')
  - GET /v1/content/pages
  - GET /v1/content/page/<slug>

- catalog_bp (Blueprint 'catalog')
  - GET /v1/catalog/categories
  - GET /v1/catalog/products
  - GET /v1/catalog/product/<slug>

- checkout_bp (Blueprint 'checkout')
  - POST /v1/checkout/cart
  - POST /v1/checkout/place-order
  - POST /v1/checkout/start-payment
  - POST /v1/checkout/confirm-payment

- forms_bp (Blueprint 'forms')
  - GET /v1/forms/<form_key>
  - POST /v1/forms/<form_key>/submit

- auth_bp (Blueprint 'auth')
  - POST /v1/auth/login
  - POST /v1/auth/refresh

3) Detección de uso de DB, JWT y middlewares

- DB (SQLAlchemy): `backend/app/core/db.py` define `engine` y `SessionLocal`.
  - `seeds/seed.py` usa `SessionLocal()` para insertar datos.
  - Algunos endpoints importan `SessionLocal` (ej. `forms_bp.py`).
  - Modelos están en `app/domain/models/models.py`.

- JWT: `flask_jwt_extended` es usado; `main.py` inicializa `JWTManager(app)` y `core/security.py` usa `verify_jwt_in_request` y `get_jwt_identity`.

- Middlewares: multitenancy se gestiona con helper `get_tenant_from_request` y `settings_bp` ejecuta `@bp.before_app_request` para inyectar tenant en `g`.

4) Top imports frecuentes (top ~30 observados)

from app.core.config import Config
from app.core.json_loader import JsonLoader
from app.core.db import engine, SessionLocal
from app.core.multitenancy import get_tenant_from_request
from app.core.security import ...
from app.api.v1.health_bp import bp as health_bp
from app.api.v1.settings_bp import bp as settings_bp
from app.api.v1.content_bp import bp as content_bp
from app.api.v1.catalog_bp import bp as catalog_bp
from app.api.v1.checkout_bp import bp as checkout_bp
from app.api.v1.forms_bp import bp as forms_bp
from app.api.v1.auth_bp import bp as auth_bp
from flask import Blueprint, jsonify, current_app, request, g
from flask_jwt_extended import create_access_token
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base
from app.payments.dummy import DummyGateway

5) Recomendaciones inmediatas para el refactor incremental

- Crear rama git: `git checkout -b refactor/backend-structure` y trabajar ahí.
- Añadir la estructura objetivo (`backend/config`, `backend/utils`, `backend/wrappers`, `backend/models`, `backend/svc`, `backend/endpoints`) como shims vacíos inicialmente y reexportaciones para mantener compatibilidad.
- Implementar `wrappers/request_ctx.py` para exponer `g.s()` y `g.user` sin romper imports actuales.
- Implementar `utils/db.py` que envuelva el engine existente (`app.core.db.engine`).
- Implementar `wrappers/auth.py` y `wrappers/route.py` y empezar a migrar handlers por lotes, manteniendo las rutas antiguas registradas hasta verificar la nueva.

6) Archivos que modificaré/crearé primero (batch 1)

- `backend/config/settings.py` (adapter)
- `backend/utils/db.py` (wrapper)
- `backend/wrappers/request_ctx.py` (g.s, g.user)
- `backend/wrappers/auth.py` (@auth_required, @roles_required)
- `backend/wrappers/route.py` (@route helper)
- `backend/compat/__init__.py` (shims)
- `refactor_map.json` (para tracking)

7) Riesgos y notas

- Muchos imports usan `app.core.*` y `app.api.v1.*`; crear shims que reexporten desde las nuevas ubicaciones permitirá migración gradual.
- Alembic no está configurado plenamente; al mover modelos, tener cuidado con los scripts de migración.
- Tests mínimos añadidos; priorizar crear `scripts/smoke_check.py` para validación post-refactor.

---
Generado automáticamente por el escaneo del repo. Próximo: crear rama y añadir la estructura inicial + shims e implementar `wrappers/request_ctx.py`.
