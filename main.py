from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer

app = FastAPI()
security = HTTPBearer()

@app.get("/")
def welcome():
    return {
        "message" : "HTTP Learning Application"
    }

@app.get("/items")
def working_with_limit(limit: int, category: str = "all") -> dict:
    print("Endpoint executed")
    return {
        "limit" : limit,
        "category": category
    }

@app.get("/items/{item_id}")
def get_items(item_id : int, include_review: bool =False) -> dict :
    return {
        "items Id": item_id,
        "Include_reviews" : include_review
    }

@app.get("/protected")
def protected(credentials = Depends(security)):
    return {
        "message" :"You've accessed a protected resource",
        "credentials" :  credentials.credentials  
    }
