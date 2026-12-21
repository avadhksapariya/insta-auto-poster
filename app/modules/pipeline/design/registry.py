import json
import threading

from pathlib import Path

from app.modules.pipeline.design.graphics import GRAPHICS

DESIGN_DIR = Path(__file__).resolve().parent
THEMES: dict[str, dict[str, str]] = json.loads(
    (DESIGN_DIR / "themes.json").read_text(encoding="utf-8")
)
THEME_NAMES = list(THEMES.keys())
LAYOUTS = ("editorial_left", "centered_impact", "split_accent")
GRAPHIC_NAMES = list(GRAPHICS.keys())


_lock = threading.Lock()
_state = {
    "theme_idx": 0,
    "layout_idx": 0,
    "graphic_idx": 0,
}


def _next_item(items: list[str] | tuple[str, ...], key: str) -> str:
    with _lock:
        idx = _state[key] % len(items)
        _state[key] = (idx + 1) % len(items)
        return items[idx]


def resolve_design(
    theme: str | None = None, layout: str | None = None, graphic: str | None = None
) -> dict:
    resolved_theme = theme if theme in THEMES else _next_item(THEME_NAMES, "theme_idx")
    resolved_layout = layout if layout in LAYOUTS else _next_item(LAYOUTS, "layout_idx")
    resolved_graphic = (
        graphic if graphic in GRAPHICS else _next_item(GRAPHIC_NAMES, "graphic_idx")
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
