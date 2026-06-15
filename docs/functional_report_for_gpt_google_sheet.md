# Informe funcional para GPT: Product Academy Metrics

## 1. Contexto general

**Product Academy Metrics** es un dashboard analitico interno orientado a monitorear la adopcion, el avance, el aprendizaje, la utilidad percibida y el feedback de una academia de producto.

Hoy la herramienta existe como **MVP local-first**, con:

- frontend en **Next.js + React + TypeScript**
- backend en **FastAPI + Python**
- datos mock/sinteticos en archivos JSON
- endpoints locales de metricas ya construidos

La integracion real con Google Classroom / Google Forms / Google APIs aun no esta habilitada por falta de ambiente y permisos.

Mientras eso ocurre, se necesita una **vista interactiva alternativa que consuma datos desde Google Sheets**.

Este documento resume:

1. lo que hoy ya refleja la herramienta
2. que comportamiento funcional debe mantenerse
3. como deberia reinterpretarse en una version interactiva conectada a Google Sheets

---

## 2. Objetivo funcional del producto

La herramienta debe permitir visualizar de forma ejecutiva:

- cantidad total de personas inscritas
- avance por modulo y contenido
- distribucion por jornada / area
- desempeno academico
- rating de utilidad del contenido
- feedback cualitativo
- seguimiento individual por alumno

El tono del producto debe sentirse:

- corporativo
- claro
- ejecutivo
- moderno
- alineado a una estetica inspirada en LATAM Airlines

---

## 3. Estado actual del MVP

### 3.1 Nombre actual del producto

**Product Academy Metrics**

### 3.2 Estado de datos actual

- fuente actual: **mocks JSON locales**
- total de alumnos sinteticos: **224**
- modulos definidos: **0 a 6**
- modulos actualmente liberados en el MVP: **0, 1, 2 y 3**
- modulos proximos: **4, 5 y 6**

### 3.3 Areas / jornadas actualmente modeladas

- eCargo
- Passenger
- eLoyalty
- Aircraft - eMantto
- Aircraft - Ops
- Aircraft - Airports
- Accelerators Tech
- Accelerators ADO
- Accelerators Cyber
- Accelerators DCA

---

## 4. Contenidos actualmente reflejados

### Modulo 0

- Fundamentos de Producto
- Outcome VS Output
- Equipos de producto y trabajo en triada
- Ciclo de vida de un producto
- Vision de Producto
- Estrategia de Productos
- Gestion de Stakeholders
- Introduccion a Discovery

### Modulo 1

- Introduccion AI-PDLC con Helix IA
- 01. Comprension del problema y el contexto
- 02. Cuantificacion del impacto y definicion de hipotesis

### Modulo 2

- Descubrir necesidades del usuario y senales de mercado
- Del Problema a la Decision
- Disenar la Propuesta de Valor
- Como escribir el PR-FAQ

### Modulo 3

- Que es Define & Viability y por que existe?
- Valor, viabilidad y priorizacion de portafolio
- Riesgos, Assumption Mapping y Trade-offs
- MVP, MMP, Alcance y Future State Journey
- Lean Inception
- User Story Mapping - V1.0
- Escalabilidad transversal: feature, capability o plataforma
- Requerimientos macro, Roadmap y PRD como artefactos de decision

### Modulos 4, 5 y 6

Actualmente marcados como:

- **Proximamente**
- contenido aun no definido en el mock

---

## 5. Vistas actuales del producto

## 5.1 Overview

La vista de Overview actualmente muestra:

- total de inscritos
- cantidad de modulos liberados
- cantidad de contenidos liberados
- porcentaje de avance general
- promedio general de nota
- rating promedio de utilidad
- total de feedbacks
- resumen por modulo
- heatmap de desempeno por jornada y contenido

### Heatmap actual

El heatmap esta al final de la vista y cruza:

- filas: area / jornada
- columnas: contenidos liberados
- celda: porcentaje de completitud por area y contenido

Reglas visuales actuales del heatmap:

- verde alto: avance >= 85%
- verde/amarillo medio: avance entre 60% y 84%
- bajo: avance menor a 60%
- guion `—` cuando no hay participantes o no aplica

---

## 5.2 Modulos

La vista de Modulos ya fue evolucionada desde una lista a una experiencia por **pestanas**.

Comportamiento actual:

- muestra KPIs generales arriba:
  - modulos activos
  - contenidos activos
  - completitud promedio
- debajo presenta pestanas por modulo:
  - Modulo 0
  - Modulo 1
  - Modulo 2
  - Modulo 3
  - Modulo 4
  - Modulo 5
  - Modulo 6
- cada pestana tiene estado:
  - **Liberado**
  - **Proximamente**
- al seleccionar una pestana se muestran:
  - contenidos del modulo
  - estado del contenido
  - completitud
  - nota promedio
  - utilidad
  - cantidad de feedbacks

Esto es importante mantenerlo en la version que consuma Google Sheets.

---

## 5.3 Areas

La vista de Areas actualmente muestra:

- cantidad de areas monitoreadas
- total de alumnos
- area con mayor concentracion
- barras de participacion por area
- tabla comparativa con:
  - alumnos
  - avance
  - nota promedio
  - utilidad

---

## 5.4 Alumnos

La vista de Alumnos actualmente muestra:

- cantidad de alumnos visibles segun filtro
- alumnos con actividad
- promedio visible
- tabla individual con:
  - nombre
  - email
  - area
  - contenidos completados
  - pendientes
  - promedio
  - ultima actividad

Filtros actuales:

- area
- modulo

---

## 5.5 Feedback

La vista de Feedback actualmente muestra:

- cantidad de comentarios visibles
- cantidad de comentarios de alta utilidad
- cobertura total o filtrada
- filtros por:
  - area
  - modulo
  - rating
- cards de feedback con:
  - rating
  - fecha
  - contenido
  - modulo
  - area
  - comentario

---

## 6. Endpoints actualmente disponibles

El backend actual expone estos endpoints:

- `GET /health`
- `GET /metrics/overview`
- `GET /metrics/modules`
- `GET /metrics/modules/{module_id}`
- `GET /metrics/contents/{content_id}`
- `GET /metrics/areas`
- `GET /metrics/heatmap`
- `GET /students`
- `GET /students/{student_email}`
- `GET /feedback`
- `GET /sync/status`
- `POST /sync/run`

Para la futura version conectada a Google Sheets, no es obligatorio reproducir exactamente estos endpoints si se hace una app directamente conectada a Sheets, pero **si es importante mantener la misma semantica funcional**.

---

## 7. Modelo funcional actual de datos

La herramienta trabaja conceptualmente con estas entidades:

### students

- student_id
- student_email
- student_name
- area
- course_id
- enrollment_status

### contents

- content_id
- module_id
- module_name
- content_name
- form_id
- release_date
- is_released

### form_responses

- response_id
- content_id
- module_id
- student_email
- student_name
- submitted_at
- area
- score
- max_score
- normalized_score
- utility_rating
- feedback_text

### derivados funcionales

De estos datos se calculan:

- completitud por contenido
- completitud por modulo
- completitud por area
- completitud por alumno
- promedios de nota
- promedios de utilidad
- feedback count
- heatmap de desempeno

---

## 8. Comportamiento actual de las metricas

### 8.1 Overview

Actualmente calcula:

- `total_students`
- `released_modules`
- `released_contents`
- `overall_progress_percent`
- `average_score`
- `average_utility_rating`
- `feedback_count`
- `pending_submissions`

### 8.2 Modules

Por modulo calcula:

- `content_count`
- `completion_rate`
- `average_score`
- `max_score`
- `min_score`
- `average_utility_rating`
- `average_completion_days`
- `feedback_count`
- `status_label`

### 8.3 Areas

Por area calcula:

- `students`
- `completion_rate`
- `average_score`
- `average_utility_rating`
- `feedback_count`

### 8.4 Students

Por alumno calcula:

- `completed_contents`
- `pending_contents`
- `average_score`
- `latest_activity`

### 8.5 Heatmap

Por interseccion area x contenido calcula:

- `participants`
- `completion_percent`

---

## 9. Qué debe construir GPT en la version con Google Sheets

Se necesita una **vista interactiva** que consuma datos desde **Google Sheets** y replique la experiencia funcional principal de Product Academy Metrics mientras no exista aun integracion con APIs reales y despliegue en ambiente formal.

### Objetivo de esta nueva version

Construir una interfaz que:

- lea datos desde una Google Sheet
- permita navegar y filtrar como el MVP actual
- mantenga la estructura mental de las vistas actuales
- sea presentable para demo interna

---

## 10. Requerimientos funcionales para la version Google Sheets

### Debe incluir al menos estas vistas

1. **Overview**
2. **Modulos**
3. **Areas**
4. **Alumnos**
5. **Feedback**

### Debe incluir al menos estas visualizaciones

- cards KPI
- tablas con filtros
- comparativos por modulo
- comparativos por area
- heatmap por jornada y contenido
- listado de feedback

### Debe mantener

- branding `Product Academy Metrics`
- logo LATAM disponible localmente
- lenguaje visual corporativo
- navegacion lateral
- tabs para modulos

---

## 11. Propuesta de estructura minima de Google Sheet

Si GPT necesita una estructura concreta para leer desde Sheets, esta es la recomendada:

### Hoja 1: `students`

Columnas sugeridas:

- student_id
- student_email
- student_name
- area
- enrollment_status

### Hoja 2: `contents`

Columnas sugeridas:

- content_id
- module_id
- module_name
- content_name
- release_date
- is_released
- form_id

### Hoja 3: `form_responses`

Columnas sugeridas:

- response_id
- content_id
- module_id
- student_email
- student_name
- area
- submitted_at
- score
- max_score
- normalized_score
- utility_rating
- feedback_text

Con estas tres hojas ya se puede reconstruir casi toda la herramienta actual.

---

## 12. Lógica esperada si la nueva vista usa Google Sheets

GPT debe asumir:

1. Google Sheet sera la fuente de verdad temporal
2. los datos pueden venir en formato tabular simple
3. la vista debe recalcular metricas en tiempo real del lado cliente o del lado servidor liviano
4. no hay que depender de GCP ni BigQuery por ahora
5. no hay que usar secretos reales en el codigo compartido

---

## 13. Reglas de UX / UI a respetar

La nueva vista debe conservar esta linea:

- corporativa
- ejecutiva
- limpia
- moderna
- premium
- inspirada en LATAM, sin sobrecargar

### Paleta sugerida

- navy profundo como base
- morado inspirado en logo LATAM
- acentos magenta
- fondos grises muy suaves
- tarjetas blancas

### Patrones importantes

- sidebar clara y consistente
- KPIs grandes
- tablas limpias
- filtros simples
- lectura rapida
- scroll horizontal cuando haya muchas columnas

---

## 14. Qué NO debe asumir GPT

- no asumir acceso a Google Classroom API
- no asumir acceso a Google Forms API
- no asumir acceso a GCP
- no asumir despliegue en Cloud Run
- no asumir secretos ni credenciales reales
- no reemplazar el comportamiento funcional actual por una vista totalmente distinta

---

## 15. Instrucción sugerida para pasar a GPT

Se puede usar este texto como prompt base:

> Necesito que construyas una vista interactiva para Product Academy Metrics que consuma datos desde Google Sheets en lugar de APIs reales. Debe replicar la experiencia funcional del dashboard actual: Overview, Modulos, Areas, Alumnos y Feedback. Debe incluir KPIs, tablas filtrables, tabs por modulo, heatmap por jornada y contenido, y mantener una estetica ejecutiva corporativa inspirada en LATAM Airlines. La fuente temporal de datos sera una Google Sheet con hojas `students`, `contents` y `form_responses`. No usar GCP ni credenciales reales. Mantener el producto local-first y orientado a demo interna.

---

## 16. Resumen ejecutivo

Hoy la herramienta ya refleja correctamente:

- branding del producto
- modulos liberados y proximos
- contenidos reales del tramo liberado
- KPIs ejecutivos
- tabs por modulo
- vista por areas
- vista por alumnos
- vista de feedback
- heatmap area x contenido

Lo que falta no es producto ni modelado funcional, sino **cambiar temporalmente la fuente de datos** hacia Google Sheets mientras se habilita el ambiente definitivo.

