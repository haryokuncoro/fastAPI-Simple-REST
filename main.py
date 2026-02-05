from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

app = FastAPI()

items = [
    {"id": 1, "name": "Keyboard"},
    {"id": 2, "name": "Mouse"}
]

class Item(BaseModel):
    id: int
    name: str

@app.get("/")
def root():
    return {"message": "API is alive"}

@app.get("/items")
def get_items():
    return items

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
    return HTTPException(status_code=404, detail="Item not found")

@app.post("/items")
def create_item(item: Item):
    items.append(item.dict())
    return item
