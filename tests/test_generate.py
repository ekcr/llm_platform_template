from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_generate_success():
    payload = {
        "prompt": "Hello LLM, summarize this project.",
        "temperature": 0.5,
        "max_tokens": 100,
    }
    response = client.post("/api/v1/generate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "text" in data
    assert "model" in data
    assert data["prompt_tokens"] > 0
    assert data["completion_tokens"] > 0


def test_generate_invalid_empty_prompt():
    payload = {
        "prompt": "",
    }
    response = client.post("/api/v1/generate", json=payload)
    assert response.status_code == 422
