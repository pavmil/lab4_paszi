import pytest
import httpx
import os
import uuid

BASE_URL = os.getenv("BASE_URL", "http://backend:8000")

@pytest.mark.asyncio
async def test_register_success():
    async with httpx.AsyncClient(base_url=BASE_URL) as client:
        unique_suffix = uuid.uuid4().hex[:8]
        payload = {
            "login": f"sakuradata_{unique_suffix}",
            "password": "Th3_d@rk3r_th3_n1ght_th3_br1ght3r_th3_st@rs"
        }
        response = await client.post("/api/v1/auth/register", json=payload)
        assert response.status_code == 200
        assert "id" in response.json()

@pytest.mark.asyncio
async def test_register_duplicate_login():
    async with httpx.AsyncClient(base_url=BASE_URL) as client:
        unique_suffix = uuid.uuid4().hex[:8]
        login = f"sakuradata_{unique_suffix}"

        first_payload = {
            "login": login,
            "password": "Th3_d@rk3r_th3_n1ght_th3_br1ght3r_th3_st@rs"
        }
        first_response = await client.post("/api/v1/auth/register", json=first_payload)
        assert first_response.status_code == 200

        duplicate_payload = {
            "login": login,
            "password": "When_s@kura_bl0ss0ms"
        }
        response = await client.post("/api/v1/auth/register", json=duplicate_payload)
        assert response.status_code == 409

@pytest.mark.asyncio
async def test_register_unprocessable_password():
    async with httpx.AsyncClient(base_url=BASE_URL) as client:
        unique_suffix = uuid.uuid4().hex[:8]
        payload = {
            "login": f"newuser_{unique_suffix}",
            "password": "123"
        }
        response = await client.post("/api/v1/auth/register", json=payload)
        assert response.status_code == 422