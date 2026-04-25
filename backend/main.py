from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import ollama

app = FastAPI()


class PromptRequest(BaseModel):
    prompt: str
    model: str = "mistral:latest"  # Default model


@app.get("/models")
def list_models():
    """Auto-detect all locally installed Ollama models."""
    try:
        models_response = ollama.list()
        models = [m.model for m in models_response.models]
        return {"models": models}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list models: {str(e)}")


@app.post("/generate")
def generate(request: PromptRequest):
    try:
        response = ollama.chat(
            model=request.model,
            messages=[{"role": "user", "content": request.prompt}],
        )
        return {"response": response["message"]["content"]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ollama error: {str(e)}")