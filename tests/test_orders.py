import pytest
from fastapi.testclient import TestClient

from app import main
from app.repository import InMemoryOrderRepository
from app.service import OrderService


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(main, "service", OrderService(InMemoryOrderRepository()))
    with TestClient(main.app) as test_client:
        yield test_client


@pytest.fixture
def sample_order():
    return {
        "customer_name": "Anu",
        "items": [
            {"name": "Notebook", "quantity": 2, "unit_price": 50},
            {"name": "Pen", "quantity": 1, "unit_price": 20},
        ],
    }


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_order(client, sample_order):
    response = client.post("/orders", json=sample_order)
    assert response.status_code == 201
    assert response.json() == {
        "order_id": 1,
        **sample_order,
        "total": 120.0,
    }


def test_list_orders(client, sample_order):
    assert client.get("/orders").json() == []
    created = client.post("/orders", json=sample_order)
    assert created.status_code == 201
    response = client.get("/orders")
    assert response.status_code == 200
    assert response.json() == [created.json()]


def test_invalid_quantity(client):
    response = client.post(
        "/orders",
        json={
            "customer_name": "Anu",
            "items": [{"name": "Notebook", "quantity": 0, "unit_price": 50}],
        },
    )
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == [
        "body", "items", 0, "quantity"
    ]
    assert client.get("/orders").json() == []