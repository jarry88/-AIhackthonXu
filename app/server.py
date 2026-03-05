"""
Lightweight HTML portal server — proxies to n8n to avoid CORS.

Serves app/index.html and proxies POST /api/inquiry to n8n Webhook.
Run: python app/server.py
"""

from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import httpx

APP_DIR = Path(__file__).resolve().parent
N8N_WEBHOOK = "http://localhost:5678/webhook/student-inquiry"

app = FastAPI(title="XU Student Services Portal")


def _normalize_n8n_response(data):
    """Extract payload from n8n: [{"json": {...}}] or [{...}] or {...}."""
    if isinstance(data, list) and len(data) > 0:
        first = data[0]
        if isinstance(first, dict):
            if "json" in first and isinstance(first["json"], dict):
                return first["json"]
            return first
        return {"answer": str(first)}
    if isinstance(data, dict):
        if "json" in data and isinstance(data["json"], dict):
            return data["json"]
        return data
    return {"answer": str(data)}


@app.get("/", response_class=HTMLResponse)
def index():
    html_path = APP_DIR / "index.html"
    return HTMLResponse(html_path.read_text())


@app.post("/api/inquiry")
async def submit_inquiry(body: dict):
    from fastapi import HTTPException

    query = body.get("query", "").strip()
    user = body.get("user", "portal-user")
    if not query:
        raise HTTPException(status_code=400, detail="query is required")

    async with httpx.AsyncClient(timeout=120.0) as client:
        try:
            r = await client.post(
                N8N_WEBHOOK,
                json={"query": query, "user": user},
            )
            r.raise_for_status()
            data = r.json()
            # n8n may return [{"json": {...}}] or [{...}] — normalize for frontend
            return _normalize_n8n_response(data)
        except httpx.HTTPError as e:
            raise HTTPException(status_code=502, detail=str(e))


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8503)
