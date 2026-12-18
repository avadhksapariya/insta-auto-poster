import requests

from fastapi import APIRouter

from app.core.config import (
    IG_ACCESS_TOKEN,
    IG_USER_ID,
    OLLAMA_MODEL,
    OUTPUT_DIR,
    PUBLIC_BASE_URL,
)
from app.shared.schemas import APIResponse
from app.shared.responses import success, failure

router = APIRouter(tags=["Health"])


@router.get("/", response_model=APIResponse[dict])
def root():
    return success(
        message="Instagram Auto-Poster API is running",
        data={"docs": "/docs", "health": "/health"},
    )


@router.get("/health", response_model=APIResponse[dict])
def health_check():
    ollama_reachable = False
    try:
        resp = requests.get("http://localhost:11434/api/tags", timeout=2)
        ollama_reachable = resp.status_code == 200
    except requests.RequestException:
        ollama_reachable = False

    checks = {
        "api": "ok",
        "output_dir_exists": OUTPUT_DIR.exists(),
        "ollama_reachable": ollama_reachable,
        "ollama_model": OLLAMA_MODEL,
        "ig_configured": bool(IG_USER_ID and IG_ACCESS_TOKEN),
        "public_url_configured": bool(PUBLIC_BASE_URL),
    }

    if not (checks["output_dir_exists"] and checks["ollama_reachable"]):
        return failure(
            message="One or more required local services are unavailable",
            status_code=503,
            data=checks,
        )

    return success(message="All systems operational", data=checks)
