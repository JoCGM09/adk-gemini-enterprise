from typing import Dict, Any, Optional
import logging
import os
import requests

from internaldb_assistant.core.config import settings

logger = logging.getLogger(__name__)


def get_bridge_config():
    """Obtiene la configuración actual de forma dinámica."""
    url = os.getenv("BRIDGE_API_URL", settings.bridge_api_url)
    source = os.environ.get("ORACLE_DATA_SOURCE", settings.oracle_data_source).lower()
    return url, source


def fetch_oracle_data(
    endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """
    Fetches HR and personnel cost data.
    Acceso dinámico para compatibilidad con Agent Engine.
    """
    bridge_url, data_source = get_bridge_config()

    logger.info(f"Modo detectado: {data_source} | API: {bridge_url}")

    if data_source == "real":
        return _fetch_bridge_api_data(bridge_url, endpoint, query_params)

    return _fetch_mock_oracle_data(endpoint, query_params)


def _fetch_bridge_api_data(
    bridge_url: str, endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """Consumo de la Bridge API (Cloud Run)"""
    url = f"{bridge_url.rstrip('/')}/{endpoint.lstrip('/')}"

    try:
        response = requests.get(url, params=query_params, timeout=15)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        logger.error(f"Error en Bridge API: {e}")
        return {"error": str(e), "items": [], "count": 0, "endpoint": endpoint}


def _fetch_mock_oracle_data(
    endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """Mock local optimizado para Agent Engine"""
    mock_db = {
        "/hr/employees": [
            {
                "emp_id": 1,
                "full_name": "Admin Mock",
                "job_title": "Soporte",
                "salary": 1000,
                "status": "ACTIVO",
            }
        ],
        "/hr/departments": [
            {
                "department_id": 1,
                "department_name": "Soporte Tecnico",
                "region": "Global",
            }
        ],
    }

    path = endpoint if endpoint.startswith("/") else f"/{endpoint}"
    data = mock_db.get(path, [])
    return {"items": data, "count": len(data), "endpoint": path}
