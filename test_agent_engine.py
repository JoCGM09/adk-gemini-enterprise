import vertexai
from vertexai.preview import reasoning_engines

# Configuración
PROJECT_ID = "co-xertica-demostraciones-prd"
LOCATION = "us-central1"
ENGINE_ID = "6276090436670980096"  # Obtenido del comando anterior

vertexai.init(project=PROJECT_ID, location=LOCATION)


def test_agent():
    print(f"Probando agente: {ENGINE_ID}...")

    try:
        # Cargar el motor remoto
        remote_agent = reasoning_engines.ReasoningEngine(ENGINE_ID)

        # Realizar una consulta de prueba usando el método registrado por ADK
        # Según el archivo cli_deploy.py de ADK, el método es 'stream_query' (síncrono/stream)
        # o 'async_stream_query'

        query = "¿Qué empleados (GCE VM) hay registrados?"
        print(f"Pregunta: {query}")

        # Probamos con stream_query que es el estándar de ADK para Agent Engine
        user_id = "test_user"
        response = remote_agent.stream_query(message=query, user_id=user_id)

        print("\n--- Respuesta del Agente ---")
        for chunk in response:
            print(chunk, end="", flush=True)
        print("\n----------------------------")

    except Exception as e:
        print(f"Error al probar el agente: {e}")
        # Intento alternativo por si fallan los métodos dinámicos
        print("Intentando con listado de atributos...")
        print(dir(remote_agent))


if __name__ == "__main__":
    test_agent()
