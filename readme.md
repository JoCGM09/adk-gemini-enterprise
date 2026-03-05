# Hacienda Oracle/Postgres Assistant (Google ADK)

Asistente conversacional inteligente para la gestión de Recursos Humanos y Costos de Personal del Ministerio de Hacienda. Impulsado por **Google Agent Development Kit (ADK)** y modelos **Gemini**.

## 🚀 Arquitecturas Disponibles

Este repositorio contiene tres implementaciones del sistema:

### 1. Agent Engine + GCE (Postgres) - RAMA: `gcp-agent-engine-gce` (RECOMENDADA)
Implementación empresarial avanzada con orquestación gestionada.
- **IA**: Vertex AI Agent Engine (Reasoning Engines).
- **Base de Datos**: PostgreSQL 15 en Google Compute Engine (VM).
- **Acceso**: Bridge API en Cloud Run con acceso por red interna a la VM.

### 2. Cloud Run + Cloud SQL (Postgres) - RAMA: `main` / `gcp-cloudsql`
Implementación nativa de la nube diseñada para escalabilidad.
- **IA**: Google ADK en Cloud Run.
- **Base de Datos**: PostgreSQL 15 en Google Cloud SQL.

### 3. On-Premise (Oracle 21c + ORDS) - RAMA: `oracle-baseline`
Implementación baseline para entornos Oracle.
- **Base de Datos**: Oracle 21c Express Edition.

## 📁 Estructura del Proyecto

- `internaldb_assistant/`: Núcleo del asistente y agentes ADK.
- `bridge_api/`: Microservicio intermedio para conexión segura con DB.
- `deploy_agent_engine.py`: Script de despliegue para Vertex AI.


## 🛠️ Cómo Iniciar (Local)

1. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configurar variables**:
   Crea un archivo `.env` basado en los ejemplos de las guías correspondientes.

3. **Ejecutar**:
   ```bash
   python -m uvicorn main:app --reload
   ```

## 🧠 Capacidades del Asistente

El asistente puede resolver consultas complejas como:
- "¿Cuántos empleados activos hay por dirección general?"
- "Muéstrame un desglose de costos salariales por región."
- "Genera un reporte de empleados nivel 'Director' en la zona Metropolitana."

---
*Desarrollado para el Ministerio de Hacienda utilizando Google Agent Development Kit.*
