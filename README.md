# 💬 Chat Assist

A completely local, private, and lightweight AI chat assistant built with **FastAPI**, **Streamlit**, and **Ollama**. Chat Assist auto-detects all your locally downloaded Ollama models and lets you interact with them through a clean and responsive web interface.

## ✨ Features
- **100% Local & Private:** No API keys, no internet connection required for inference. Everything runs on your machine.
- **Auto-Detect Models:** Automatically fetches and populates the model dropdown with whatever you have installed via Ollama.
- **FastAPI Backend:** A robust backend to handle requests.
- **Streamlit Frontend:** A clean, modern chat interface for conversing with your LLM.

## 🚀 Prerequisites
1. **Python 3.8+**
2. **[Ollama](https://ollama.com/)** installed and running on your system.

### Install a Model
Before starting, make sure you have pulled at least one model via Ollama. For example:
```bash
ollama pull mistral
# or
ollama pull llama3
```

## 🛠️ Installation & Setup

**1. Clone the repository / Open the folder**

**2. Create a virtual environment**
```bash
python3 -m venv myenv
source myenv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Running the Application

You'll need three separate terminal windows/tabs for this. **Make sure your virtual environment is activated (`source myenv/bin/activate`) in each terminal!**

### Terminal 1: Start Ollama
Ensure the Ollama service is running. If you haven't started the desktop app, run:
```bash
ollama serve
```

### Terminal 2: Start the FastAPI Backend
Start the backend API to bridge your frontend with Ollama:
```bash
uvicorn backend.main:app --reload
```
*(The backend runs on `http://127.0.0.1:8000`)*

### Terminal 3: Start the Streamlit Frontend
Start the user interface:
```bash
streamlit run frontend/app.py
```
*(This will automatically open your default web browser to the chat interface)*

## 🔄 Refreshing Models
If you decide to download a new model using `ollama pull <model-name>` while the app is running, simply click the **"🔄 Refresh Models"** button in the sidebar of the web app to update your model list instantly.
