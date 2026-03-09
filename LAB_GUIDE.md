# Guía de Laboratorio: Asistente de RRHH con Vertex AI Agent Engine

Este laboratorio automatiza el despliegue de una arquitectura de IA empresarial que utiliza agentes inteligentes para consultar datos gubernamentales en una base de datos PostgreSQL.

## 🏗️ Arquitectura
1.  **Vertex AI Agent Engine**: Orquestación gestionada de agentes ADK.
2.  **Cloud Run**: Hospeda la Bridge API para desacoplamiento y seguridad.
3.  **Compute Engine (GCE)**: Servidor de base de datos PostgreSQL 15.

## 🛠️ Requisitos Previos
*   Tener instalado el **Google Cloud SDK** (gcloud).
*   Estar autenticado: `gcloud auth login`.
*   Tener un proyecto de GCP activo: `gcloud config set project [PROJECT_ID]`.
*   Python 3.11+ instalado localmente.

## 🚀 Despliegue Automático

Ejecuta el script maestro para levantar toda la infraestructura:

```bash
chmod +x setup_lab.sh
./setup_lab.sh
```

El script realizará las siguientes acciones:
1.  Habilitará las APIs de Vertex AI, Compute Engine y Cloud Run.
2.  Creará una VM de GCE e instalará PostgreSQL.
3.  Poblará la base de datos con el esquema de Hacienda.
4.  Desplegará la Bridge API en Cloud Run.
5.  Empaquetará y subirá el Agente ADK a **Agent Engine**.

## 🧪 Pruebas de Validación

Una vez finalizado el script, puedes validar el funcionamiento del asistente:

### Opción A: Prueba vía Script (Recomendado)
```bash
PYTHONPATH=. python test_agent_engine_http.py
```

### Opción B: Consulta HTTP Directa
Puedes enviar una petición POST al endpoint de Vertex AI obtenido al final del despliegue:
```json
{
  "classMethod": "stream_query",
  "input": {
    "message": "¿Qué empleados hay registrados?",
    "user_id": "test_user"
  }
}
```

## 🧹 Limpieza de Recursos
Para evitar cargos innecesarios, elimina la infraestructura cuando termines:
```bash
gcloud compute instances delete hacienda-db-vm --quiet
gcloud run services delete hacienda-bridge-api --quiet
# Eliminar el Reasoning Engine desde la consola de Vertex AI
```
