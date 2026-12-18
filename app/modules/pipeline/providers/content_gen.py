import ollama

from app.modules.pipeline.schemas import PostContent
from app.core.exceptions import ServiceUnavailableError


def generate_post_content(topic: str, model: str = "qwen2.5:1.5b") -> PostContent:
    prompt = f"""
    Create an engaging Instagram educational post about: {topic}.
    Keep the headline bold and concise so it fits cleanly on a visual card.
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
