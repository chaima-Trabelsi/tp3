from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_soustraction_positive():
    response = client.get("/soustraction?a=10&b=5")

    assert response.status_code == 200
    assert response.json() == {
        "result a-b=": 5,
        "developer": "Dev1"
    }


def test_soustraction_negative():
    response = client.get("/soustraction?a=5&b=10")

    assert response.status_code == 200
    assert response.json()["result a-b="] == -5


def test_soustraction_zero():
    response = client.get("/soustraction?a=8&b=8")

    assert response.status_code == 200
    assert response.json()["result a-b="] == 0