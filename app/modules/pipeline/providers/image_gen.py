import html
from pathlib import Path
from playwright.sync_api import sync_playwright

from app.core.exceptions import RenderError
from app.modules.pipeline.design.registry import resolve_design
from app.modules.pipeline.schemas import PostContent


def render_post_image(
    content: PostContent,
    output_path: str,
    handle: str = "@nmfuturetech",
    index_label: str = "01",
) -> tuple[str, dict]:
    try:
        design = resolve_design(
            theme=content.theme,
            layout=content.layout,
            graphic=content.graphic,
        )

        # Wrap the CSS variables inside a :root block
        theme_block = f":root {{\n{design['css_vars']}\n}}"

        raw_html = Path("templates/quote_card.html").read_text(encoding="utf-8")
        rendered_html = (
            raw_html.replace("/* {{THEME_CSS_VARS}} */", theme_block)
            .replace("{{LAYOUT}}", design["layout"])
            .replace("{{GRAPHIC_SVG}}", design["graphic_svg"])
            .replace("{{CATEGORY}}", html.escape(content.category.upper()))
            .replace("{{HEADLINE}}", html.escape(content.headline))
            .replace("{{SUBTEXT}}", html.escape(content.subtext))
            .replace("{{HANDLE}}", html.escape(handle))
            .replace("{{INDEX_LABEL}}", html.escape(index_label))
        )

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1080, "height": 1350})
            page.set_content(rendered_html, wait_until="networkidle")
            page.screenshot(path=output_path, type="jpeg", quality=95)
            browser.close()

        return output_path, design
    except Exception as exc:
        raise RenderError(f"Playwright failed to render template: {exc}") from exc
