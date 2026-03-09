import json
import subprocess
import requests

# Configuración
PROJECT_ID = "co-xertica-demostraciones-prd"
LOCATION = "us-central1"
ENGINE_ID = "2410453844015185920"


def get_access_token():
    return (
        subprocess.check_output("gcloud auth print-access-token", shell=True)
        .decode()
        .strip()
    )


def test_remote_query():
    print(f"Enviando consulta HTTP directa a Vertex AI...")

    token = get_access_token()
    # Cambiamos a :streamQuery
    url = f"https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/{LOCATION}/reasoningEngines/{ENGINE_ID}:streamQuery"

    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

    payload = {
        "classMethod": "stream_query",  # Sigue siendo el mismo nombre del método
        "input": {
            "message": "¿Cuál es el salario promedio en la Direccion General de Hacienda?",
            "user_id": "test_user_http",
        },
    }

    try:
        # Usamos stream=True para capturar los eventos
        response = requests.post(url, headers=headers, json=payload, stream=True)
        response.raise_for_status()

        print("\n--- Respuesta del Agente (Stream) ---")
        for line in response.iter_lines():
            if line:
                # Vertex AI stream suele devolver JSON por línea
                chunk = json.loads(line)
                print(chunk)

    except Exception as e:
        print(f"Error en la consulta HTTP: {e}")
        if hasattr(e, "response") and e.response:
            print(f"Detalle del error: {e.response.text}")


if __name__ == "__main__":
    test_remote_query()
