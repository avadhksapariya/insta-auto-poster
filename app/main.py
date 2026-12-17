import uuid

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from app.core.config import (
    OUTPUT_DIR,
    OLLAMA_MODEL,
    PUBLIC_BASE_URL,
    IG_USER_ID,
    IG_ACCESS_TOKEN,
)
from app.schemas import GenerateRequest
from app.services.content_gen import generate_post_content
from app.services.image_gen import render_post_image
from app.services.publisher import publish_image_to_instagram

app = FastAPI(title="Instagram Auto Poster")

# Expose /output directory publicly so Instagram Graph API can fetch images
app.mount("/media", StaticFiles(directory=str(OUTPUT_DIR)), name="media")


@app.post("/run-pipeline")
def run_pipeline(req: GenerateRequest):
    content = generate_post_content(topic=req.topic, model=OLLAMA_MODEL)

    filename = f"{uuid.uuid4().hex[:10]}.jpg"
    local_path = OUTPUT_DIR / filename
    render_post_image(content=content, output_path=str(local_path))

    public_url = f"{PUBLIC_BASE_URL}/media/{filename}" if PUBLIC_BASE_URL else None

    result = {
        "status": "rendered",
        "local_file": str(local_path),
        "public_url": public_url,
        "generated_content": content.model_dump(),
    }

    if req.publish:
        if not all([IG_USER_ID, IG_ACCESS_TOKEN, PUBLIC_BASE_URL]):
            raise HTTPException(
                status_code=400,
                detail="Missing IG credentials or PUBLIC_BASE_URL in .env",
            )

        ig_response = publish_image_to_instagram(
            ig_user_id=IG_USER_ID,
            access_token=IG_ACCESS_TOKEN,
            public_image_url=public_url,
            caption=content.caption,
        )
        result["status"] = "published"
        result["instagram_response"] = ig_response

    return result
