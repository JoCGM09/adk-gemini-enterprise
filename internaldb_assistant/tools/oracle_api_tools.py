from typing import Dict, Any, Optional
import logging
import os
import requests

from internaldb_assistant.core.config import settings

logger = logging.getLogger(__name__)

# This tool now points to the Bridge API (GCP Cloud Run)
BRIDGE_API_URL = os.getenv("BRIDGE_API_URL", "http://localhost:8081")


def fetch_oracle_data(
    endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """
    Fetches HR and personnel cost data from the Hacienda Bridge API.
    Can switch between Mock data or Real Cloud SQL (via Bridge API)
    based on 'ORACLE_DATA_SOURCE' environment variable.
    """
    data_source = os.environ.get("ORACLE_DATA_SOURCE", "mock").lower()

    if data_source == "real":
        return _fetch_bridge_api_data(endpoint, query_params)

    return _fetch_mock_oracle_data(endpoint, query_params)


def _fetch_bridge_api_data(
    endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """Implementation that consumes the Bridge API (Cloud Run)"""
    logger.info(f"REAL BRIDGE: Querying Bridge API for '{endpoint}'")

    url = f"{BRIDGE_API_URL.rstrip('/')}/{endpoint.lstrip('/')}"

    try:
        response = requests.get(url, params=query_params, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        logger.error(f"Error connecting to Hacienda Bridge API: {e}")
        return {"error": str(e), "items": [], "count": 0, "endpoint": endpoint}


def _fetch_mock_oracle_data(
    endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """Internal mock implementation (Government HR context)"""
    logger.info(f"MOCK: fetch_oracle_data for '{endpoint}' with params {query_params}")

    mock_db = {
        "/hr/employees": [
            {
                "emp_id": 101,
                "full_name": "Juan Pérez (Mock)",
                "department_id": 10,
                "job_title": "Director General",
                "salary": 5500.00,
                "status": "ACTIVO",
                "region": "Metropolitana",
                "level": "Director",
            },
            {
                "emp_id": 102,
                "full_name": "María García (Mock)",
                "department_id": 10,
                "job_title": "Analista Senior",
                "salary": 3200.00,
                "status": "ACTIVO",
                "region": "Metropolitana",
                "level": "Analista",
            },
            {
                "emp_id": 103,
                "full_name": "Carlos Rodríguez (Mock)",
                "department_id": 20,
                "job_title": "Jefe de Departamento",
                "salary": 4100.00,
                "status": "ACTIVO",
                "region": "Metropolitana",
                "level": "Jefe",
            },
        ],
        "/hr/departments": [
            {
                "department_id": 10,
                "department_name": "Dirección General de Hacienda (Mock)",
                "parent_department_id": None,
                "region": "Metropolitana",
            },
            {
                "department_id": 20,
                "department_name": "Departamento de Finanzas (Mock)",
                "parent_department_id": 10,
                "region": "Metropolitana",
            },
        ],
    }

    path = endpoint if endpoint.startswith("/") else f"/{endpoint}"
    data = mock_db.get(path, [])

    if query_params and data:
        filtered_data = []
        for item in data:
            match = True
            for key, val in query_params.items():
                item_val = str(item.get(key, "")).lower()
                filter_val = str(val).lower()
                if key.endswith("_id"):
                    if item_val != filter_val:
                        match = False
                        break
                else:
                    if filter_val not in item_val:
                        match = False
                        break
            if match:
                filtered_data.append(item)
        data = filtered_data

    return {"items": data, "count": len(data), "endpoint": path}
