from pathlib import Path

_DIR = Path(__file__).parent

inter_regular = str(_DIR / "inter.ttf")
inter_italic = str(_DIR / "inter_italic.ttf")
inter_bold = str(_DIR / "inter_bold.ttf")
inter_semibold = str(_DIR / "inter_semibold.ttf")

jetbrains_mono_regular = str(_DIR / "mono.ttf")
jetbrains_mono_bold = str(_DIR / "mono_bold.ttf")
jetbrains_mono_italic = str(_DIR / "mono_italic.ttf")
jetbrains_mono_semibold = str(_DIR / "mono_semibold.ttf")

__all__ = [
    "inter_regular",
    "inter_italic",
    "inter_bold",
    "inter_semibold",
    "jetbrains_mono_regular",
    "jetbrains_mono_bold",
    "jetbrains_mono_italic",
    "jetbrains_mono_semibold",
]
