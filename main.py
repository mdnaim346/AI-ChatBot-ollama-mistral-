from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import requests

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    text: str

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.post("/chat")
def chat(msg: Message):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "mistral",
            "prompt": msg.text,
            "stream": False
        }
    )

    return {"response": response.json()["response"]}
  
@app.get("/")
def home():
    return FileResponse("index.html")