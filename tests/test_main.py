from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_read_root():
    r = client.get("/")
    assert r.status_code == 200
    assert "message" in r.json()


def test_health_check():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_create_product():
    r = client.post("/products", json={"name": "Test Product", "price": 99.99})
    assert r.status_code == 201
    data = r.json()
    assert data["name"] == "Test Product"
    assert data["price"] == 99.99
    assert "id" in data


def test_get_products():
    client.post("/products", json={"name": "Product 1", "price": 50.0})
    r = client.get("/products")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_get_product():
    created = client.post("/products", json={"name": "Product 2", "price": 75.0}).json()
    pid = created["id"]
    r = client.get(f"/products/{pid}")
    assert r.status_code == 200
    assert r.json()["name"] == "Product 2"


def test_get_nonexistent_product():
    r = client.get("/products/9999")
    assert r.status_code == 404


def test_update_product():
    created = client.post("/products", json={"name": "Old Name", "price": 100.0}).json()
    pid = created["id"]
    r = client.put(f"/products/{pid}", json={"name": "New Name", "price": 150.0})
    assert r.status_code == 200
    body = r.json()
    assert body["name"] == "New Name"
    assert body["price"] == 150.0


def test_delete_product():
    created = client.post("/products", json={"name": "To Delete", "price": 25.0}).json()
    pid = created["id"]
    r = client.delete(f"/products/{pid}")
    assert r.status_code == 200
    r2 = client.get(f"/products/{pid}")
    assert r2.status_code == 404
