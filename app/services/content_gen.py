import ollama
from app.schemas import PostContent


def generate_post_content(topic: str, model: str = "qwen2.5:1.5b") -> PostContent:
    prompt = f"""
    Create an engaging Instagram educational post about: {topic}.
    Keep the headline bold and concise so it fits cleanly on a visual card.
    """
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        format=PostContent.model_json_schema(),
    )
    return PostContent.model_validate_json(response.message.content)
