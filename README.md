# Product Academy Metrics

MVP local-first para visualizar adopcion, avance, aprendizaje, utilidad percibida y feedback de Product Academy sin depender de GCP ni de Looker Studio.

## Stack

- Backend: FastAPI + Python
- Frontend: Next.js + React + TypeScript
- Datos locales: mocks JSON + generacion sintetica deterministica
- Jobs: Python
- Contenedores: Docker
- Base futura: BigQuery

## Estructura

```text
pm-academy-analytics/
  apps/
    api/
    web/
  jobs/
  packages/
  sql/
  infra/
  docs/
  config/
```

## Setup local rapido

1. Copia `.env.example` a `.env`.
2. Backend:
   ```bash
   pip install -r apps/api/requirements.txt
   uvicorn apps.api.app.main:app --reload --host 0.0.0.0 --port 8000
   ```
3. Frontend:
   ```bash
   cd apps/web
   npm install
   npm run dev
   ```
4. Abre:
   - API: `http://localhost:8000`
   - Docs API: `http://localhost:8000/docs`
   - Web: `http://localhost:3000`

## Docker Compose

```bash
docker compose up --build
```

## Lo que incluye este primer bloque

- API FastAPI con endpoints MVP
- Dashboard Next.js conectado a endpoints locales
- Datos sinteticos para 224 alumnos
- Jobs stub para futura sincronizacion con Google APIs
- SQL inicial para BigQuery
- Dockerfiles y `docker-compose.yml`
- Documentacion local y de futura integracion manual con GCP

## Seguridad

- No se incluyen secretos reales
- No se incluyen credenciales OAuth
- No se incluyen service account keys
- No se incluyen datos personales reales

## Proximos pasos sugeridos

- Reemplazar la capa mock por una capa repositorio compatible con BigQuery
- Agregar autenticacion para vistas internas
- Incorporar series temporales de adopcion y progreso historico

Documentacion ampliada:

- [docs/setup_local.md](docs/setup_local.md)
- [docs/setup_google_apis.md](docs/setup_google_apis.md)
- [docs/data_model.md](docs/data_model.md)
- [docs/metrics.md](docs/metrics.md)
- [docs/deployment_runbook_gcp.md](docs/deployment_runbook_gcp.md)
