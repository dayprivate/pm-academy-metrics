# Runbook de despliegue futuro a GCP

Este documento describe un camino manual de despliegue futuro. No hay automatizacion ni recursos creados en este repositorio.

## Backend

Objetivo futuro: desplegar en Cloud Run usando la imagen construida desde `apps/api/Dockerfile`.

## Frontend

Objetivo futuro: desplegar en Cloud Run usando la imagen construida desde `apps/web/Dockerfile`.

## Datos

Objetivo futuro:

1. Jobs Python sincronizan Classroom y Forms
2. Normalizacion local
3. Carga a BigQuery
4. API consulta BigQuery

## Secretos

- Guardar credenciales en Secret Manager
- Inyectar variables de entorno en Cloud Run
- Nunca versionar secretos

## Scheduling

- `Cloud Scheduler` para lanzar jobs periodicos
- Posible destino: Cloud Run Job o servicio interno

## Checklist sugerido antes de desplegar

- Validar variables de entorno
- Ejecutar pruebas backend
- Confirmar que el frontend consume la URL productiva del backend
- Revisar CORS
- Revisar politicas de acceso a datos

