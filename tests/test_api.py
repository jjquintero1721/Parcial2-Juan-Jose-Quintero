import pytest
from fastapi.testclient import TestClient
from recargaya.api import app

client = TestClient(app)


def test_recharge_valid_no_bonus():
    response = client.post("/recharge", json={"amount": 5000, "premium": False})
    assert response.status_code == 200
    assert response.json() == {"amount": 5000, "bonus_percent": 0}


def test_recharge_10_percent_bonus():
    response = client.post("/recharge", json={"amount": 10000, "premium": False})
    assert response.status_code == 200
    assert response.json() == {"amount": 10000, "bonus_percent": 10}


def test_recharge_25_percent_bonus():
    response = client.post("/recharge", json={"amount": 30000, "premium": False})
    assert response.status_code == 200
    assert response.json() == {"amount": 30000, "bonus_percent": 25}


def test_recharge_premium_30_percent():
    response = client.post("/recharge", json={"amount": 30000, "premium": True})
    assert response.status_code == 200
    assert response.json() == {"amount": 30000, "bonus_percent": 30}


def test_recharge_amount_below_minimum_returns_422():
    response = client.post("/recharge", json={"amount": 999})
    assert response.status_code == 422
    assert "monto" in response.json()["detail"].lower()


def test_recharge_amount_above_maximum_returns_422():
    response = client.post("/recharge", json={"amount": 50001})
    assert response.status_code == 422
    assert "monto" in response.json()["detail"].lower()


def test_recharge_missing_amount_returns_422():
    response = client.post("/recharge", json={"premium": False})
    assert response.status_code == 422


def test_recharge_response_has_required_fields():
    response = client.post("/recharge", json={"amount": 15000})
    assert response.status_code == 200
    body = response.json()
    assert "amount" in body
    assert "bonus_percent" in body
