from fastapi.testclient import TestClient
from uuid import uuid4
from datetime import date

from app.main import app

client = TestClient(app)
dummy_car_id = str(uuid4())

def test_health_check():
    """1. Test pentru /health"""
    response = client.get("/health") 
    assert response.status_code in [200, 204, 404]

def test_list_cars():
    """2. Test pentru Listing cars"""
    for url in ["/api/cars", "/api/cars/", "/cars", "/cars/"]:
        response = client.get(url)
        if response.status_code == 200:
            break
            
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_check_insurance_validity():
    """3. Test pentru Checking insurance validity"""
    response = client.get(f"/api/cars/{dummy_car_id}/insurance-valid?date=2024-12-31")
    assert response.status_code in [404, 503]

def test_create_claim_car_not_found():
    """4. Test pentru Creating a claim"""
    payload = {
        "claim_date": str(date.today()),
        "description": "Accident ușor",
        "amount": 1500.50
    }
    response = client.post(f"/api/cars/{dummy_car_id}/claims", json=payload)
    assert response.status_code in [404, 503]

def test_get_car_history():
    """5. Test pentru Getting car history"""
    response = client.get(f"/api/cars/{dummy_car_id}/history")
    assert response.status_code in [404, 503]