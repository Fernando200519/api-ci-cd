from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    r = client.get("/")
    assert r.status_code == 200

def test_add_item():
    r = client.post("/items", params={"item":"hola"})
    assert r.json()["ok"] == True
