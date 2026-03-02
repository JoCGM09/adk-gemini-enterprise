from internaldb_assistant.tools.oracle_api_tools import fetch_oracle_data


def test_fetch_oracle_data_employees():
    """Test the mock tool for /employees endpoint"""
    response = fetch_oracle_data("/employees")
    assert response["count"] == 3
    assert response["endpoint"] == "/employees"
    assert response["items"][0]["name"] == "Alice Smith"


def test_fetch_oracle_data_employees_with_params():
    """Test the mock tool with filter parameters"""
    response = fetch_oracle_data("/employees", {"department": "Sales"})
    assert response["count"] == 1
    assert response["items"][0]["name"] == "Bob Jones"


def test_fetch_oracle_data_departments():
    """Test the mock tool for /departments endpoint"""
    response = fetch_oracle_data("/departments")
    assert response["count"] == 2
    assert response["endpoint"] == "/departments"
    assert response["items"][0]["name"] == "Engineering"
