from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

items = [
    {"id": 1, "name": "Item 1"},
    {"id": 2, "name": "Item 2"}
]
class ItemBody(BaseModel):
    name: str

@app.get("/items")
def get_items():
    return {"items": items}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    item = next((item for item in items if item["id"] == item_id), None)
    if item:
        return {"item": item}
    raise HTTPException(status_code=404, detail="Item not found")

@app.post("/items", status_code=201)
def create_item(item_data: ItemBody):
    new_item = {"id": len(items) + 1, "name": item_data.name}
    items.append(new_item)
    return {"item": new_item}

@app.put("/items/{item_id}")
def update_item(item_id: int, item_data: ItemBody):
    item = next((item for item in items if item["id"] == item_id), None)
    if item:
        item["name"] = item_data.name
        return {"item": item}
    raise HTTPException(status_code=404, detail="Item not found")


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    global items
    items = [item for item in items if item["id"] != item_id]
    return {"result": True}