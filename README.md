# 🤖 AI Chatbot (Ollama + FastAPI + Web UI)

A simple AI chatbot web application built using **Python**, **FastAPI**, and a local LLM powered by Ollama.
This project runs completely **locally (no API cost)** and provides a basic ChatGPT-like interface.

---

## 🚀 Features

* 💬 Chat UI in browser
* ⚡ FastAPI backend
* 🧠 Local AI using Ollama (Mistral model)
* 🔌 No internet/API cost required
* 🧱 Simple and extendable architecture

---

## 🏗️ Architecture

```
Browser (UI)
     ↓
FastAPI Backend
     ↓
Ollama (Local AI Model)
```

---

## 📁 Project Structure

```
ai-chat-ui/
│── main.py        # FastAPI backend
│── index.html     # Chat UI
```

---

## ⚙️ Requirements

* Python 3.8+
* Ollama installed
* pip packages:

  * fastapi
  * uvicorn
  * requests

---

## 📦 Installation

### 1. Install dependencies

```bash
pip install fastapi uvicorn requests
```

### 2. Install and run Ollama

Download Ollama and run:

```bash
ollama run mistral
```

---

## ▶️ Run the Application

### Start backend

```bash
uvicorn main:app --reload
```

### Open in browser

```
http://127.0.0.1:8000/
```

---

## 💡 Usage

1. Open the web UI
2. Type a message
3. Click **Send**
4. Get AI response instantly

---

## 🧪 API Endpoint

### POST `/chat`

**Request:**

```json
{
  "text": "Hello"
}
```

**Response:**

```json
{
  "response": "Hi! How can I help you?"
}
```

---

## ⚠️ Troubleshooting

### ❌ No response from chatbot

* Make sure Ollama is running:

  ```bash
  ollama run mistral
  ```

### ❌ 404 Not Found

* Ensure `index.html` is served from FastAPI

### ❌ Method Not Allowed

* `/chat` only accepts **POST**, not GET

### ❌ No UI loading

* Add this route in `main.py`:

```python
from fastapi.responses import FileResponse

@app.get("/")
def home():
    return FileResponse("index.html")
```

---

## 🔥 Future Improvements

* Add chat memory
* Streaming responses (typing effect)
* Better UI (React)
* Odoo integration (AI ERP assistant)
* Authentication system

---

## 🧠 Learning Outcomes

* FastAPI backend development
* REST API integration
* Local AI usage with Ollama
* Basic frontend + backend communication

---

## 📌 Author

**Naim Reza**

---

## 📜 License

This project is open-source and free to use.
