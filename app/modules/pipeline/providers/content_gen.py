import ollama

from app.modules.pipeline.schemas import PostContent
from app.core.exceptions import ServiceUnavailableError


def generate_post_content(topic: str, model: str = "qwen2.5:1.5b") -> PostContent:
    prompt = f"""
    Create an Instagram educational post about: "{topic}".

    Rules:
    - headline: 6-10 punchy words for the card. NO hashtags, NO emojis.
    - subtext: 15-22 words explaining the core idea for the card. NEVER include hashtags.
    - caption: Write a full, engaging Instagram caption (80-130 words):
      1. One strong hook line.
      2. Two to three helpful, concrete sentences.
      3. One short call-to-action question at the end.
      4. Put 4-6 hashtags on a separate final line.
    """
    try:
        response = ollama.chat(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            format=PostContent.model_json_schema(),
        )
        return PostContent.model_validate_json(response.message.content)
    except Exception as e:
        raise ServiceUnavailableError(
            message=f"Ollama failed while generating content: {e}"
        )
