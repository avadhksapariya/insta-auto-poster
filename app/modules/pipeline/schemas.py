from typing import Any
from pydantic import BaseModel, Field


class PostContent(BaseModel):
    category: str = Field(description="Short 1-2 word tag, e.g., TECH TIP or MINDSET")
    headline: str = Field(description="Punchy 6-10 word hook for the image")
    subtext: str = Field(description="Supporting 15-25 word insight for the image")
    caption: str = Field(description="Engaging Instagram caption with 3-5 hashtags")


class PipelineResult(BaseModel):
    state: str  # "rendered" or "published"
    local_file: str
    public_file: str | None = None
    generated_content: PostContent
    instagram_response: dict[str, Any] | None = None


class GenerateRequest(BaseModel):
    topic: str
    publish: bool = False  # Keep False first to verify image output locally
