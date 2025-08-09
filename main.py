from fastapi import FastAPI

# Create FastAPI app
app = FastAPI()

# Create items 
items = []

# Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to our FastAPI application!"}


# POST example to create an item
@app.post("/items")
def create_item(item: str):
    items.append(item)
    return {"item": item}