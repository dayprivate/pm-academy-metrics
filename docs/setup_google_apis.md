# Setup futuro de Google APIs

Este MVP funciona sin Google Cloud ni credenciales reales. Cuando llegue el momento de conectar fuentes reales, la recomendacion es:

## APIs previstas

- Google Classroom API
- Google Forms API
- Google Drive API opcional

## Enfoque recomendado

1. Crear un proyecto GCP manualmente.
2. Habilitar solo las APIs necesarias.
3. Definir una cuenta de servicio o flujo OAuth segun el modelo de acceso.
4. Guardar secretos fuera del repositorio.
5. Exponer rutas de credenciales mediante variables de entorno.
6. Probar primero los jobs de `jobs/` de manera local.

## Variables de entorno previstas

- `GOOGLE_CLASSROOM_CREDENTIALS_PATH`
- `GOOGLE_FORMS_CREDENTIALS_PATH`
- `GOOGLE_DRIVE_CREDENTIALS_PATH`
- `GOOGLE_WORKSPACE_SUBJECT`
- `BIGQUERY_PROJECT_ID`
- `BIGQUERY_DATASET`

## Notas

- No subir `credentials.json`
- No subir tokens OAuth
- No subir llaves de service account
- Idealmente usar Secret Manager en despliegue futuro

