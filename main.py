from fastapi import FastAPI
from pydantic import BaseModel

# Create FastAPI app
app = FastAPI()

# Pydantic model for POST requests
class Item(BaseModel):
    name: str
    price: float

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to FastAPI!"}

# GET example
@app.get("/items/{item_id}")
def get_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}

# POST example
@app.post("/items")
def create_item(item: Item):
    return {"message": "Item created successfully", "item": item}
