import os
import vertexai
from vertexai.agent_engines import AdkApp
from vertexai.preview import reasoning_engines
from internaldb_assistant.agent import root_agent

# Configuración del Proyecto
PROJECT_ID = "co-xertica-demostraciones-prd"
LOCATION = "us-central1"
STAGING_BUCKET = "gs://hacienda-init-bucket-64722344063"  # Reusing created bucket

# Inicializar Vertex AI
vertexai.init(project=PROJECT_ID, location=LOCATION, staging_bucket=STAGING_BUCKET)


def deploy():
    print("Preparando la aplicación ADK para Agent Engine...")

    # Crear el envoltorio AdkApp
    # Esto permite que Vertex AI gestione el agente como un Reasoning Engine
    adk_app = AdkApp(agent=root_agent)

    print("Iniciando despliegue en Vertex AI Agent Engine...")

    # Desplegar como Reasoning Engine
    # Se incluyen las dependencias necesarias y las variables de entorno
    remote_agent = reasoning_engines.ReasoningEngine.create(
        adk_app,
        requirements=[
            "google-adk==1.26.0",
            "google-cloud-aiplatform==1.140.0",
            "google-genai",
            "requests",
            "pydantic",
            "pydantic-settings",
            "sqlalchemy",
            "pg8000",
        ],
        display_name="hacienda-assistant-agent-engine",
        description="Asistente de RRHH del Ministerio de Hacienda desplegado en Agent Engine.",
        extra_packages=["internaldb_assistant"],  # Incluir el paquete local
    )

    print(f"✅ Despliegue completado!")
    print(f"Resource Name: {remote_agent.resource_name}")


if __name__ == "__main__":
    deploy()
