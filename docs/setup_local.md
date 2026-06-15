# Setup local

## Requisitos

- Python 3.11+
- Node.js 20+
- npm 10+
- Docker Desktop opcional

## Variables de entorno

Crear `.env` a partir de `.env.example`.

## Backend

```bash
pip install -r apps/api/requirements.txt
uvicorn apps.api.app.main:app --reload --host 0.0.0.0 --port 8000
```

## Frontend

```bash
cd apps/web
npm install
npm run dev
```

## Pruebas backend

```bash
pytest apps/api/tests
```

## Compose

```bash
docker compose up --build
```

## URLs

- Web: `http://localhost:3000`
- API: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`

