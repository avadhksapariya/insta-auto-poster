from typing import Any, Literal
from pydantic import BaseModel, Field

ThemeName = Literal[
    "midnight_cyber",  # Deep navy + neon cyan/indigo
    "sunset_pulse",  # Warm charcoal + coral/amber glow
    "emerald_dark",  # Forest obsidian + bright mint/emerald
    "cream_editorial",  # Off-white paper + bold ink/terracotta
    "royal_violet",  # Deep plum + electric violet/gold
]

LayoutName = Literal[
    "editorial_left",  # Big badge top, headline middle-left, sleek footer
    "centered_impact",  # Bold centered poster style with accent ring
    "split_accent",  # Thick left accent bar + asymmetric typography
]

GraphicName = Literal[
    "grid_glow",  # Subtle tech grid + radial spotlight
    "soft_orbs",  # Floating blurred gradient orbs
    "dot_matrix",  # Modern halftone dot texture
    "geo_rings",  # Minimalist concentric vector rings
]


class PostContent(BaseModel):
    category: str = Field(description="Short 1-2 word tag, e.g., TECH TIP or MINDSET")
    headline: str = Field(description="Punchy 6-10 word hook for the image")
    subtext: str = Field(description="Supporting 15-25 word insight for the image")
    caption: str = Field(description="Engaging Instagram caption with 3-5 hashtags")

    # Art direction chosen dynamically by the LLM
    theme: ThemeName = Field(
        description="Pick the color theme that best matches the topic mood"
    )
    layout: ThemeName = Field(description="Pick the card layout arrangement")
    graphic: GraphicName = Field(description="Pick the background SVG graphic style")


class PipelineResult(BaseModel):
    state: str  # "rendered" or "published"
    local_file: str
    public_file: str | None = None
    generated_content: PostContent
    instagram_response: dict[str, Any] | None = None


class GenerateRequest(BaseModel):
    topic: str
    publish: bool = False  # Keep False first to verify image output locally
