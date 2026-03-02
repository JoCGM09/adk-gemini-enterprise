from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


def fetch_oracle_data(
    endpoint: str, query_params: Optional[dict] = None
) -> Dict[str, Any]:
    """
    Fetches data from the Oracle REST Data Services (ORDS) API.

    Args:
        endpoint: The API endpoint path (e.g., '/employees', '/departments').
        query_params: Optional dictionary of query parameters to filter the results.

    Returns:
        A dictionary containing the JSON response from the Oracle API.
    """
    logger.info(
        f"Tool execution: fetch_oracle_data for endpoint '{endpoint}' with params {query_params}"
    )

    # In a real scenario, we would use requests:
    # url = f"{settings.oracle_api_base_url}/{endpoint.lstrip('/')}"
    # headers = {"Authorization": f"Bearer {settings.oracle_api_token}"}
    # response = requests.get(url, headers=headers, params=query_params)
    # response.raise_for_status()
    # return response.json()

    # MOCK implementation for the PoC
    mock_db = {
        "/employees": [
            {
                "emp_id": 1,
                "name": "Alice Smith",
                "department": "Engineering",
                "salary": 120000,
            },
            {"emp_id": 2, "name": "Bob Jones", "department": "Sales", "salary": 85000},
            {
                "emp_id": 3,
                "name": "Charlie Brown",
                "department": "Engineering",
                "salary": 110000,
            },
        ],
        "/departments": [
            {"dept_id": 10, "name": "Engineering", "location": "New York"},
            {"dept_id": 20, "name": "Sales", "location": "Chicago"},
        ],
    }

    data = mock_db.get(endpoint, [])

    # Simple mock filtering
    if query_params and data:
        for key, value in query_params.items():
            data = [
                item
                for item in data
                if str(item.get(key, "")).lower() == str(value).lower()
            ]

    return {"items": data, "count": len(data), "endpoint": endpoint}
