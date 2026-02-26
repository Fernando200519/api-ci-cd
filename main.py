from fastapi import FastAPI

app = FastAPI()

db = []

@app.get("/")
def home():
    return {"mensaje": "API funcionando v2"}

@app.get("/items")
def obtener_items():
    return db

@app.post("/items")
def agregar_item(item: str):
    db.append(item)
    return {"ok": True}
