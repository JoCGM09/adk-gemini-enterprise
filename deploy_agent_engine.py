import os
import vertexai
from vertexai.agent_engines import AdkApp
from vertexai.preview import reasoning_engines

# 1. Configurar Variables ANTES de importar agentes para asegurar que se capturen
os.environ["BRIDGE_API_URL"] = (
    "https://hacienda-bridge-api-64722344063.us-central1.run.app"
)
os.environ["ORACLE_DATA_SOURCE"] = "real"

from internaldb_assistant.agent import root_agent

# Configuración del Proyecto
PROJECT_ID = "co-xertica-demostraciones-prd"
LOCATION = "us-central1"
STAGING_BUCKET = "gs://hacienda-init-bucket-64722344063"

vertexai.init(project=PROJECT_ID, location=LOCATION, staging_bucket=STAGING_BUCKET)


def deploy():
    print("Preparando la aplicación ADK para Agent Engine...")

    # El objeto root_agent ya tiene acceso a las variables de os.environ
    adk_app = AdkApp(agent=root_agent)

    print(f"Iniciando actualización de despliegue en Vertex AI...")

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
        description="Asistente de RRHH (Vertex AI Edition) conectado a GCE.",
        extra_packages=["internaldb_assistant"],
    )

    print(f"✅ Despliegue completado!")
    print(f"Resource Name: {remote_agent.resource_name}")


if __name__ == "__main__":
    deploy()
