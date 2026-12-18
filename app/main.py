from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.config import OUTPUT_DIR
from app.core.exceptions import register_exception_handlers
from app.modules.health.router import router as health_router
from app.modules.pipeline.router import router as pipeline_router


def create_app() -> FastAPI:
    app = FastAPI(title="Instagram Auto Poster")

    # Serve rendered media publicly for Instagram Graph API
    app.mount("/media", StaticFiles(directory=str(OUTPUT_DIR)), name="media")

    # Global exception handlers
    register_exception_handlers(app)

    # Feature routers
    app.include_router(health_router)
    app.include_router(pipeline_router)

    return app


app = create_app()
