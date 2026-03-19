from fastapi import FastAPI
from routes import router

app = FastAPI(title="Trade Opportunities API")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "API is running successfully"}