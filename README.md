# LLM Platform

A clean and modular FastAPI template for building LLM applications and services.

## Project Structure

```
llm-platform/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── request.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── llm_service.py
│   └── core/
│       ├── __init__.py
│       └── config.py
├── tests/
│   ├── test_health.py
│   └── test_generate.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone & Navigate
```bash
cd /home/eneskacar/Desktop/repos/enes_ai/llm_platform
```

### 2. Create Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
cp .env.example .env
```

### 5. Run the Application
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Interactive API documentation is available at [http://localhost:8000/docs](http://localhost:8000/docs).

## Running Tests

```bash
pytest
```
