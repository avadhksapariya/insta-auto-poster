import json
import random

from pathlib import Path

from app.modules.pipeline.design.graphics import GRAPHICS

DESIGN_DIR = Path(__file__).resolve().parent
THEMES: dict[str, dict[str, str]] = json.loads(
    (DESIGN_DIR / "themes.json").read_text(encoding="utf-8")
)

LAYOUTS = ("editorial_left", "centered_impact", "split_accent")


def resolve_design(
    theme: str | None = None, layout: str | None = None, graphic: str | None = None
) -> dict:
    resolved_theme = theme if theme in THEMES else random.choice(list(THEMES.keys()))
    resolved_layout = layout if layout in LAYOUTS else random.choice(LAYOUTS)
    resolved_graphic = (
        graphic if graphic in GRAPHICS else random.choice(list(GRAPHICS.keys()))
    )

    palette = THEMES[resolved_theme]

    # Convert JSON keys (bg_1) to CSS variables (--bg-1: #070b14;)
    css_vars = "\n".join(
        f"    --{k.replace('_', '-')}: {v};" for k, v in palette.items()
    )

    return {
        "theme": resolved_theme,
        "layout": resolved_layout,
        "graphic": resolved_graphic,
        "css_vars": css_vars,
        "graphic_svg": GRAPHICS[resolved_graphic],
    }
