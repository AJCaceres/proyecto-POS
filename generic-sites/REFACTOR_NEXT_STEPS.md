Siguientes pasos:

1. Crear rama `refactor/backend-structure` y commitear estos cambios.
2. Ejecutar tests: `pytest -q`.
3. Migrar 1-2 endpoints a `endpoints/v1/` usando `wrappers/route.route` y `wrappers/auth.auth_required`.
4. Ejecutar `scripts/smoke_check.py`.
