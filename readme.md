# Hacienda Oracle/Postgres Assistant (Google ADK)

Asistente conversacional inteligente para la gestión de Recursos Humanos y Costos de Personal del Ministerio de Hacienda. Impulsado por **Google Agent Development Kit (ADK)** y modelos **Gemini**.

## 🚀 Arquitecturas Disponibles

Este repositorio contiene dos implementaciones del sistema, accesibles a través de sus respectivas ramas de Git:

### 1. Nube (GCP + Cloud SQL) - RAMA: `main` / `gcp-cloudsql`
Implementación nativa de la nube diseñada para producción.
- **Base de Datos**: PostgreSQL 15 en Google Cloud SQL.
- **Seguridad**: Bridge API intermedia en Cloud Run para desacoplar el SQL del agente.
- **Orquestación**: Google ADK en Cloud Run.
- **Secretos**: Secret Manager para claves de API.

![Arquitectura Nube](arquitectura-nube.drawio.png)

### 2. On-Premise (Oracle 21c + ORDS) - RAMA: `oracle-baseline`
Implementación baseline para entornos con bases de datos Oracle tradicionales.
- **Base de Datos**: Oracle 21c Express Edition.
- **Acceso**: Oracle REST Data Services (ORDS).
- **Mock**: Incluye un modo de simulación local completo.

![Arquitectura On-Premise](arquitectura-hacienda.drawio.png)

## 📁 Estructura del Proyecto

- `internaldb_assistant/`: Núcleo del asistente y definición de agentes ADK.
- `bridge_api/`: Microservicio intermedio para la conexión segura con Cloud SQL.
- `static/`: Interfaz web moderna (FastAPI Static Files).
- `GCP_SETUP.md`: Guía de despliegue en Google Cloud.
- `ORACLE_SETUP.md`: Guía de configuración para Oracle 21c.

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
