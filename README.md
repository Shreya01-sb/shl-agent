# SHL Conversational Assessment Recommender

## Features

- FastAPI API
- Gemini LLM
- FAISS semantic search
- SHL assessment recommendations
- Clarification
- Comparison
- Recommendation refinement
- Stateless conversations

## Installation

```bash
pip install -r requirements.txt
```

Create `.env`

```
GOOGLE_API_KEY=your_api_key
```

Run

```bash
uvicorn app:app --reload
```

Health

```
GET /health
```

Chat

```
POST /chat
```