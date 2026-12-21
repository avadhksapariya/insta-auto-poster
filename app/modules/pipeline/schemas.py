from typing import Any, Literal
from pydantic import BaseModel, Field


class PostContent(BaseModel):
    category: str = Field(
        description="Short 1-2 word uppercase tag, e.g., WELLBEING or TECH TIP. No hashtags."
    )
    headline: str = Field(
        description="Punchy 6-10 word hook for the image card. No hashtags, no emojis."
    )
    subtext: str = Field(
        description="Supporting 15-22 word insight for the image card. Plain text only, NEVER include hashtags."
    )
    caption: str = Field(
        description=(
            "Full Instagram caption of 4-6 sentences separated by line breaks: "
            "a strong opening hook, 2-3 sentences of practical value, a short question "
            "to encourage comments, and 4-6 relevant hashtags on the last line."
        )
    )


class PipelineResult(BaseModel):
    state: str  # "rendered" or "published"
    local_file: str
    public_file: str | None = None
    generated_content: PostContent
    design: dict[str, str] | None = None
    instagram_response: dict[str, Any] | None = None


class GenerateRequest(BaseModel):
    topic: str
    publish: bool = False  # Keep False first to verify image output locally
