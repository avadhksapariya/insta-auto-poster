# Insta Auto Poster

A zero-cost, self-hosted automation pipeline that generates structured Instagram content using a local LLM, renders dynamic HTML/CSS post templates into JPEGs, and auto-publishes them via the official Meta Graph API.

## Tech Stack

- Backend : Python, FastAPI, Uvicorn
- AI / LLM: Ollama (local - Self Hosted)
- Rendering: Playwright (Chromium) + HTML/CSS
- Publishing: Instagram Graph API + Cloudflare Tunnel (cloudflared)

## Necessary Commands

- Virtual environment:
  - Create : `python -m venv .venv`
  - Activate : `.\venv\Scripts\Activate`

- Dependencies:
  - Refresh : `pip freeze > requirements.txt`
  - Install : `pip install -r requirements.txt`, `playwright install chromium`

- Execution:
  - Terminal 1 Self hosted (Local) LLM :  
    `ollama serve`
  - Terminal 2 Free Cloudflare Quick Tunnel :  
    `cloudflared tunnel --url http://localhost:8000`
  - Terminal 3 FastAPI app :  
    `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
