# generic-sites

Monorepo para landings y e-commerce genéricos, multi-tenant y configurables por JSON.

Estructura principal y pasos de arranque rápido:

- make up: levanta mysql, backend y frontend (docker-compose)
- make migrate: aplica migraciones (Alembic)
- make seed: importa semillas desde configs/tenants/default/

Ver `./configs/tenants/default/` para ejemplos de `site.json`, `theme.json`, `pages.json`, `catalog.json`, `forms.json`, `checkout.json`, `features.json`.

Docs rápidas:
- Backend: `http://localhost:8000` (API en `/v1`, Swagger en `/docs`)
- Frontend: `http://localhost:4200`

Cómo agregar un tenant:
- Copiar `configs/tenants/default/` a `configs/tenants/{nuevo}` y ajustar `site.json`.
- Las APIs usan header `X-Tenant` o `?tenant=` o subdominio `{tenant}.localhost`.

Requisitos: Docker, docker-compose, Python 3.10+, Node 18+.
