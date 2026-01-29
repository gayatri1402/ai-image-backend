import os
import requests
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

API_TOKEN = os.getenv("REPLICATE_API_TOKEN")

class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
def home():
    return {"message": "AI Image Generator API is running"}

@app.post("/generate-image/")
def generate_image(req: PromptRequest):
    headers = {
        "Authorization": f"Token {API_TOKEN}",
        "Content-Type": "application/json"
    }

    data = {
        "version": "stability-ai/sdxl",
        "input": {"prompt": req.prompt}
    }

    response = requests.post(
        "https://api.replicate.com/v1/predictions",
        headers=headers,
        json=data
    )

    return response.json()
