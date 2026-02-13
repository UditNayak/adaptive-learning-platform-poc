# Adaptive Learning Platform (PoC)

An AI-powered adaptive learning system that generates personalized explanations, quizzes, remediation, and interactive chat support based on user skill level.

Built with:

- Streamlit (Frontend)
- FastAPI (Backend)
- Groq (LLM - llama-3.1-8b-instant)
- Docker & Docker Compose

---

# Features

- Beginner & Pro adaptive content
- AI-generated quizzes
- Remediation for incorrect answers
- Chat-based doubt clarification
- Fully containerized setup
- Factory-based LLM architecture (Open–Closed principle)

---

# Prerequisites

You must have the following installed:

## 1. Docker

Check if Docker is installed:

```bash
docker --version
```

## 2. Docker Compose

Check if Docker Compose is installed:

```bash
docker compose version
```



#  Setup Instructions

## 1. Clone the Repository

```bash
git clone <your-repo-url>
cd adaptive-learning
```

---

## 2. Create Environment File

Copy the example file:

```bash
cp .env.example .env
```

Open `.env` and add your Groq API key:

```
GROQ_API_KEY=your_real_key_here
GROQ_MODEL=llama-3.1-8b-instant
```

Get API key from: https://console.groq.com/


# Run the Project (Docker)

Build and start both frontend & backend:

```bash
docker compose up --build
```


# Access the Application

Frontend (Streamlit):
```
http://localhost:8501
```

Backend API (Swagger Docs):
```
http://localhost:8000/docs
```

Health Check:
```
http://localhost:8000/health
```


# Stop the Application

Press:

```
CTRL + C
```

Or run:

```bash
docker compose down
```


# Project Structure

```
adaptive-learning/
│
├── frontend/              # Streamlit UI
├── backend/               # FastAPI backend
│   ├── routes/            # API endpoints
│   ├── services/          # Business logic
│   ├── llm/               # LLM abstraction layer
│   ├── schemas/           # Pydantic models
│   └── config/            # Settings loader
│
├── Dockerfile.backend
├── Dockerfile.frontend
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```


# Architecture Overview

```
User → Streamlit Frontend → FastAPI Backend
        ↓
    Service Layer
        ↓
    LLM Factory
        ↓
    Groq (llama-3.1-8b-instant)
```

The system follows:

- Layered architecture
- Open–Closed principle (LLM factory pattern)
- Clean separation of concerns


# Future Improvements

- Add Gemini / OpenRouter support
- Add prompt versioning
- Add caching layer
- Add structured JSON validation guard
- Add RAG (vector database)
- Add user authentication
