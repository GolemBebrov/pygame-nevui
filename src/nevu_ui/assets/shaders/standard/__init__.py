from pathlib import Path

_DIR = Path(__file__).parent

border = _DIR / "border.frag"
sdf = _DIR / "sdf.frag"

__all__ = [
    "border",
    "sdf"
]
