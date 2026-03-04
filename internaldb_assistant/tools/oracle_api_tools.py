from typing import Dict, Any, Optional
import logging
import os

# Optional: python-oracledb is required for real DB connection
try:
    import oracledb
except ImportError:
    oracledb = None

from internaldb_assistant.core.config import settings

logger = logging.getLogger(__name__)


def fetch_oracle_data(
    endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """
    Fetches HR and personnel cost data from Oracle.
    Can switch between Mock data or Real Oracle Database based on 'ORACLE_DATA_SOURCE' environment variable.
    """
    # Check data source from environment (set by main.py per request)
    data_source = os.environ.get("ORACLE_DATA_SOURCE", "mock").lower()

    if data_source == "real":
        return _fetch_real_oracle_data(endpoint, query_params)

    return _fetch_mock_oracle_data(endpoint, query_params)


def _fetch_mock_oracle_data(
    endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """Internal mock implementation (Government HR context)"""
    logger.info(f"MOCK: fetch_oracle_data for '{endpoint}' with params {query_params}")

    mock_db = {
        "/hr/employees": [
            {
                "emp_id": 101,
                "full_name": "Juan Pérez",
                "department_id": 10,
                "job_title": "Director General",
                "salary": 5500.00,
                "status": "ACTIVO",
                "region": "Metropolitana",
                "level": "Director",
            },
            {
                "emp_id": 102,
                "full_name": "María García",
                "department_id": 10,
                "job_title": "Analista Senior",
                "salary": 3200.00,
                "status": "ACTIVO",
                "region": "Metropolitana",
                "level": "Analista",
            },
            {
                "emp_id": 103,
                "full_name": "Carlos Rodríguez",
                "department_id": 20,
                "job_title": "Jefe de Departamento",
                "salary": 4100.00,
                "status": "ACTIVO",
                "region": "Metropolitana",
                "level": "Jefe",
            },
            {
                "emp_id": 104,
                "full_name": "Ana Martínez",
                "department_id": 30,
                "job_title": "Analista de Salud",
                "salary": 2800.00,
                "status": "ACTIVO",
                "region": "Metropolitana",
                "level": "Analista",
            },
            {
                "emp_id": 105,
                "full_name": "Roberto Silva",
                "department_id": 30,
                "job_title": "Especialista en Salud",
                "salary": 3500.00,
                "status": "ACTIVO",
                "region": "Norte",
                "level": "Analista",
            },
            {
                "emp_id": 106,
                "full_name": "Lucía Méndez",
                "department_id": 20,
                "job_title": "Analista Contable",
                "salary": 2900.00,
                "status": "INACTIVO",
                "region": "Sur",
                "level": "Analista",
            },
        ],
        "/hr/departments": [
            {
                "department_id": 10,
                "department_name": "Dirección General de Hacienda",
                "parent_department_id": None,
                "region": "Metropolitana",
            },
            {
                "department_id": 20,
                "department_name": "Departamento de Finanzas",
                "parent_department_id": 10,
                "region": "Metropolitana",
            },
            {
                "department_id": 30,
                "department_name": "Dirección de Salud Pública",
                "parent_department_id": None,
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
                # Partial match for names, exact for IDs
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


def _fetch_real_oracle_data(
    endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """Real implementation using python-oracledb (Thick or Thin mode)"""
    if oracledb is None:
        logger.error("python-oracledb is not installed.")
        return {"error": "python-oracledb not installed", "items": []}

    logger.info(f"REAL DB: Querying Oracle for '{endpoint}'")

    try:
        # Connect to real Oracle Database
        conn = oracledb.connect(
            user=settings.oracle_db_user,
            password=settings.oracle_db_password,
            dsn=settings.oracle_db_dsn,
        )
        cursor = conn.cursor()

        # Mapping endpoints to real SQL (Example)
        if "/hr/employees" in endpoint:
            sql = "SELECT emp_id, full_name, department_id, job_title, salary, status, region, level FROM HR_EMPLOYEES"
            # Add dynamic filtering based on query_params if needed
            cursor.execute(sql)
            desc = cursor.description
            if desc is not None:
                columns = [str(c[0]).lower() for c in desc]
                items = [dict(zip(columns, row)) for row in cursor.fetchall()]
            else:
                items = []
        elif "/hr/departments" in endpoint:
            sql = "SELECT department_id, department_name, parent_department_id, region FROM HR_DEPARTMENTS"
            cursor.execute(sql)
            desc = cursor.description
            if desc is not None:
                columns = [str(c[0]).lower() for c in desc]
                items = [dict(zip(columns, row)) for row in cursor.fetchall()]
            else:
                items = []
        else:
            items = []

        conn.close()
        return {"items": items, "count": len(items), "endpoint": endpoint}

    except Exception as e:
        logger.error(f"Error connecting to real Oracle DB: {e}")
        return {"error": str(e), "items": []}
