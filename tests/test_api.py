import pytest
from httpx import AsyncClient, ASGITransport
from main import app


@pytest.mark.asyncio
async def test_health_endpoint():
    """Test the health check endpoint for Cloud Run deployments"""
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        response = await ac.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_query_endpoint():
    """Test the query endpoint"""
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        response = await ac.post(
            "/api/v1/query",
            json={"user_id": "test_user", "session_id": "test_sess", "query": "Hola"},
        )
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
