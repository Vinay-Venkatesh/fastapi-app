from fastapi import FastAPI
import os

app = FastAPI()

VERSION = os.getenv("APP_VERSION", "1.0.0")

@app.get("/version")
async def get_version():
    return {"version": VERSION}

@app.get("/")
async def root():
    return {"message": "Welcome to the FastAPI Version App. Go to /version to see the current version."}
