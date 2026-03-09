# Asistente de Hacienda - Gemini Enterprise Edition (Google ADK)

Asistente conversacional inteligente diseñado para la gestión de Recursos Humanos y Costos de Personal del Ministerio de Hacienda. Esta versión está optimizada para **Gemini Enterprise** utilizando **Vertex AI Agent Engine (Reasoning Engines)** y una base de datos **PostgreSQL** alojada en **Google Compute Engine (GCE)**.

## 🏗️ Arquitectura de Solución

La arquitectura sigue los más altos estándares de seguridad y escalabilidad empresarial en Google Cloud:

1.  **Vertex AI Agent Engine**: Orquestación gestionada de agentes de IA (Google ADK). Permite el despliegue de razonamiento complejo con escalabilidad automática.
2.  **Bridge API (Cloud Run)**: Microservicio intermedio que desacopla la lógica de la IA de la base de datos, actuando como una puerta de enlace segura (REST).
3.  **Hacienda DB (Compute Engine)**: Servidor de base de datos PostgreSQL 15 dedicado, configurado para albergar los datos de personal de forma persistente y segura.

## 📁 Estructura del Repositorio

-   `internaldb_assistant/`: Núcleo del asistente, definición de agentes ADK y herramientas.
-   `bridge_api/`: Microservicio intermedio para la conexión segura con la base de datos.
-   `deploy_agent_engine.py`: Script de automatización para el despliegue en Vertex AI.
-   `setup_lab.sh`: Script maestro de automatización (VM + DB + API + Agent).
-   `LAB_GUIDE.md`: Guía detallada paso a paso para replicar el entorno.

## 🚀 Despliegue Rápido (GCP)

Para desplegar todo el ecosistema (VM, DB, API y Agente) de forma automática:

1.  **Configura tu proyecto**:
    ```bash
    gcloud config set project [TU_PROJECT_ID]
    ```
2.  **Ejecuta el script de automatización**:
    ```bash
    chmod +x setup_lab.sh
    ./setup_lab.sh
    ```

## 🧠 Casos de Uso del Negocio

El asistente está entrenado para responder consultas analíticas sobre el personal:
-   **Análisis Salarial**: "¿Cuál es el salario promedio en el departamento de Finanzas?"
-   **Control de Dotación**: "¿Cuántos empleados activos tenemos registrados?"
-   **Distribución Regional**: "Dame un listado de empleados en la región Norte."
-   **Reportes Ejecutivos**: "Genera un reporte de directores del Ministerio."

---
*Desarrollado con Google Agent Development Kit para el Ministerio de Hacienda.*
