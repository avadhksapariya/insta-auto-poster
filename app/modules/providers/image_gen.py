from pathlib import Path
from playwright.sync_api import sync_playwright

from app.modules.pipeline.schemas import PostContent
from app.core.exceptions import RenderError


def render_post_image(content: PostContent, output_path: str) -> str:
    html = Path("templates/quote_card.html").read_text(encoding="utf-8")
    html = (
        html.replace("{{CATEGORY}}", content.category.upper())
        .replace("{{HEADLINE}}", content.headline)
        .replace("{{SUBTEXT}}", content.subtext)
    )

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1080, "height": 1350})
            page.set_content(html)
            page.screenshot(path=output_path, type="jpeg", quality=95)
            browser.close()

        return output_path
    except Exception as e:
        raise RenderError(message=f"Playwright failed to render template: {e}")
