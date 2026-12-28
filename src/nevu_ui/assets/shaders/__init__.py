from pathlib import Path

_DIR = Path(__file__).parent

line = _DIR / "line.frag"
gradient = _DIR / "gradient.frag"
base_vertex = _DIR / "base.vert"

from . import glassy, standard
__all__ = [
    "line",
    "gradient",
    "base_vertex",
    "glassy",
    "standard"
]
