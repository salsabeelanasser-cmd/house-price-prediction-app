from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200

def test_predict_success():
    payload = {
        "carpet_area_sqft": 1000,
        "floor_num": 2,
        "bathroom": 2,
        "balcony": 1,
        "location_grouped": "other",
        "Furnishing": "Semi-Furnished",
        "Transaction": "Resale",
        "Ownership": "Freehold",
        "facing": "East"
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    assert "predicted_price" in response.json()