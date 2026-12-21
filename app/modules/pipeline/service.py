import uuid

from app.core.config import (
    IG_USER_ID,
    IG_ACCESS_TOKEN,
    PUBLIC_BASE_URL,
    OLLAMA_MODEL,
    OUTPUT_DIR,
)
from app.core.exceptions import BadRequestError, ServiceUnavailableError
from app.modules.pipeline.schemas import GenerateRequest, PipelineResult
from app.modules.pipeline.providers.content_gen import generate_post_content
from app.modules.pipeline.providers.image_gen import render_post_image
from app.modules.pipeline.providers.publisher import publish_image_to_instagram


def execute_pipeline(req: GenerateRequest) -> tuple[str, PipelineResult]:
    topic = req.topic.strip()
    if not topic:
        raise BadRequestError("Topic cannot be empty")

    if req.publish and not all([IG_USER_ID, IG_ACCESS_TOKEN, PUBLIC_BASE_URL]):
        raise BadRequestError(
            "Missing IG_USER_ID, IG_ACCESS_TOKEN, or PUBLIC_BASE_URL in .env"
        )

    # 1. Generate structured script
    content = generate_post_content(topic=topic, model=OLLAMA_MODEL)

    # 2. Render template to JPEG
    filename = f"{uuid.uuid4().hex[:10]}.jpg"
    local_path = OUTPUT_DIR / filename

    local_path_str, design = render_post_image(
        content=content,
        output_path=str(local_path),
    )

    public_url = f"{PUBLIC_BASE_URL}/media/{filename}" if PUBLIC_BASE_URL else None

    result = PipelineResult(
        state="rendered",
        local_file=local_path_str,
        public_file=public_url,
        generated_content=content,
        design={
            "theme": design["theme"],
            "layout": design["layout"],
            "graphic": design["graphic"],
        },
    )

    # 3. Publish to Instagram if requested
    if req.publish:
        try:
            ig_response = publish_image_to_instagram(
                ig_user_id=IG_USER_ID,
                access_token=IG_ACCESS_TOKEN,
                public_image_url=public_url,
                caption=content.caption,
            )
            result.state = "published"
            result.instagram_response = ig_response
        except Exception as e:
            raise ServiceUnavailableError(message=str(e), data={**result.model_dump()})

        return "Post generated and published to Instagram", result

    return "Post image generated locally", result
