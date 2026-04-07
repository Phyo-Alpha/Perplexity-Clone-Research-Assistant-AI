# Perplexity Clone AI Research Assistant

A Perplexity-inspired research assistant built with Python. Ask any question and get a streamed, cited answer sourced from the web in real time.

I built this as a hobby project to explore how AI integration works in Python — coming from using [Mastra AI](https://mastra.dev) for agent development in JavaScript/TypeScript, I wanted to understand how the same concepts (agents, tools, streaming) translate to the Python ecosystem with LangChain.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)
![LangChain](https://img.shields.io/badge/LangChain-1.2-orange)

---

## What it does

- Takes a natural language research question
- Uses a LangChain agent to search the web via Tavily
- Streams the answer token-by-token to the browser in real time
- Renders the response as formatted markdown with cited sources

---

## Motivation

I've been building production apps with [Mastra AI](https://mastra.dev) in the JavaScript ecosystem — it handles agents, tools, and workflows with a very clean API. I was curious how the same patterns work in Python.

This project is my exploration of that:

- **LangChain** is the Python equivalent of Mastra's agent/tool system
- **`astream_events`** in LangChain maps to Mastra's streaming step callbacks
- **FastAPI + SSE** replaces the Next.js API routes I'd normally use for streaming to the UI

The core concepts are the same. The Python ecosystem feels more research-oriented while Mastra/JS feels more production-focused out of the box — but both get the job done well.

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | [FastAPI](https://fastapi.tiangolo.com/) — async Python web framework |
| AI Agent | [LangChain](https://python.langchain.com/) — agent orchestration |
| LLM | [OpenAI GPT-4o-mini](https://openai.com/) — reasoning and response generation |
| Web Search | [Tavily](https://tavily.com/) — real-time web search tool |
| Streaming | Server-Sent Events (SSE) via `StreamingResponse` |
| Frontend | Vanilla JS + [Tailwind CSS](https://tailwindcss.com/) (CDN) + [marked.js](https://marked.js.org/) |
| Templating | Jinja2 (served by FastAPI) |
| Deployment | Docker + [Render](https://render.com/) |

---

## Project Structure

```
research-assistant/
├── app/
│   ├── main.py                 # FastAPI app entry point
│   ├── api/routes/
│   │   └── research.py         # POST /api/research — SSE streaming endpoint
│   ├── agent/
│   │   ├── researcher.py       # LangChain agent + async token streaming
│   │   ├── tools.py            # Tavily search tool
│   │   └── prompts.py          # System prompt with citation instructions
│   └── core/
│       └── config.py           # Pydantic settings (env var validation)
├── templates/
│   └── index.html              # Perplexity-like UI
├── Dockerfile
├── render.yaml
├── .env.example
└── requirements.txt
```

---

## How Streaming Works

```
User submits query
  → POST /api/research
    → LangChain agent searches the web (Tavily)
      → LLM generates answer token by token
        → FastAPI yields each token as an SSE chunk
          → Browser reads the stream and renders markdown live
```

The frontend uses the browser's `fetch` + `ReadableStream` API to consume the SSE stream without any additional libraries.

---

## Getting Started

### Prerequisites

- Python 3.12+
- An [OpenAI API key](https://platform.openai.com/)
- A [Tavily API key](https://tavily.com/) (free tier available)

### 1. Clone the repo

```bash
git clone https://github.com/Phyo-Alpha/Perplexity-Clone-Research-Assistant-AI.git
cd research-assistant
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

```bash
cp .env.example .env
```

Edit `.env` and fill in your keys:

```env
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

### 5. Run the app

```bash
uvicorn app.main:app --reload
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

---

## Deploy to Render

1. Push the repo to GitHub
2. Go to [render.com](https://render.com) → New → Web Service → Connect your GitHub repo
3. Render auto-detects `render.yaml` — no manual config needed
4. Add your environment variables in the Render dashboard:
   - `OPENAI_API_KEY`
   - `TAVILY_API_KEY`
5. Click **Deploy** — your app will be live at `https://research-assistant.onrender.com`

> **Note:** Render's free tier spins down after 15 minutes of inactivity. The first request after sleep takes ~30 seconds to wake up.
