#!/usr/bin/env python3
"""Build the Honey theme into dist/honey.theme.css.

Discord's dark theme is drawn from one grey ramp (--neutral-1 … --neutral-100,
as `H S% L%` triplets). Re-tinting that ramp warm moves every surface, text and
icon together, so the hand-written part only has to set roles and type.

  python3 build.py            → writes dist/honey.theme.css
  python3 build.py --install  → also copies it to Vesktop's themes folder
                                 (or the folder given by $VESKTOP_THEMES)
"""
import os, pathlib, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
VERSION = "1.0.0"
REPO = "https://github.com/digothy/honey-vesktop"
DISCORD_L = {  # lightness of Discord's --neutral-N (2026-11 build), N: L%
    1: 100, 2: 98.43, 3: 97.06, 4: 95.49, 5: 94.12, 6: 92.55, 7: 91.37, 8: 89.80, 9: 88.43,
    10: 86.86, 11: 85.49, 12: 83.92, 13: 82.75, 14: 81.18, 15: 79.80, 16: 78.24, 17: 77.06,
    18: 75.49, 19: 74.12, 20: 72.55, 21: 71.37, 22: 70.00, 23: 68.43, 24: 67.25, 25: 65.69,
    26: 64.31, 27: 63.14, 28: 61.57, 29: 60.39, 30: 59.02, 31: 57.65, 32: 56.27, 33: 55.10,
    34: 53.53, 35: 52.35, 36: 50.98, 37: 49.61, 38: 48.24, 39: 47.06, 40: 45.88, 41: 44.31,
    42: 43.14, 43: 41.96, 44: 40.59, 45: 39.41, 46: 38.24, 47: 36.86, 48: 35.49, 49: 34.31,
    50: 33.14, 51: 32.35, 52: 31.76, 53: 31.18, 54: 30.59, 55: 29.80, 56: 29.22, 57: 28.43,
    58: 28.04, 59: 27.26, 60: 26.47, 61: 25.88, 62: 25.29, 63: 24.71, 64: 23.92, 65: 23.53,
    66: 22.75, 67: 22.16, 68: 21.57, 69: 20.98, 70: 20.39, 71: 19.61, 72: 19.22, 73: 18.43,
    74: 18.04, 75: 17.26, 76: 16.67, 77: 16.28, 78: 15.49, 79: 15.10, 80: 14.31, 81: 13.73,
    82: 13.33, 83: 12.55, 84: 12.16, 85: 11.37, 86: 10.98, 87: 10.39, 88: 9.80, 89: 9.22,
    90: 8.82, 91: 8.04, 92: 7.45, 93: 6.86, 94: 5.88, 95: 5.10, 96: 4.31, 97: 3.14, 98: 2.16,
    99: 0.98, 100: 0,
}


def honey(L, hue=33, s_lo=9, s_hi=30):
    """Discord lightness → HONEY lightness and saturation, hue 33 (warm umber).
    The top is capped at the bright ivory (#F2EAE0, L≈91); surfaces below 30%
    sink toward lacquer so the app sits as dark as the rest of the desktop."""
    if L >= 60:
        L2 = 60 + (L - 60) * (91 - 60) / 40
    elif L >= 30:
        L2 = 18 + (L - 30) * (60 - 18) / 30
    else:
        L2 = L * 0.6
    S = s_lo + (s_hi - s_lo) * max(0.0, (L2 - 50) / 41)   # darks → ivory
    return round(S, 1), round(L2, 2)


def ramp(hue=33, s_lo=9, s_hi=30):
    lines = []
    for n, L in DISCORD_L.items():
        S, L2 = honey(L, hue, s_lo, s_hi)
        lines.append(f"  --neutral-{n}-hsl: {hue} {S}% {L2}%;")
    return "\n".join(lines)


NAME = "Honey"
DESC = "Warm, dark and monospaced, like a TUI dashboard: square hairline boxes, names set into their borders, amber for focus."
OUT = "honey.theme.css"


def meta(name, desc):
    return (f"/**\n * @name {name}\n * @description {desc}\n * @author digothy\n"
            f" * @version {VERSION}\n * @source {REPO}\n */")


def themes_dir():
    if os.environ.get("VESKTOP_THEMES"):
        return pathlib.Path(os.environ["VESKTOP_THEMES"])
    if sys.platform == "win32":
        return pathlib.Path(os.environ["APPDATA"]) / "vesktop/themes"
    if sys.platform == "darwin":
        return pathlib.Path.home() / "Library/Application Support/vesktop/themes"
    base = os.environ.get("XDG_CONFIG_HOME") or pathlib.Path.home() / ".config"
    return pathlib.Path(base) / "vesktop/themes"


def main():
    """The base theme, then the Terminal look on top of it (src/variants/terminal.css)."""
    src = (HERE / "src/honey.src.css").read_text()
    text = (src.replace("/* @@NEUTRAL_RAMP@@ */", ramp()).replace("/* @@META@@ */", meta(NAME, DESC))
            + "\n\n/* ── Look: Terminal ── */\n"
            + ":root:root:root, .theme-dark.theme-dark.theme-dark {\n" + ramp() + "\n}\n"
            + (HERE / "src/variants/terminal.css").read_text())
    assert "@@" not in text
    dist = HERE / "dist"
    dist.mkdir(exist_ok=True)
    out = dist / OUT
    out.write_text(text)
    print("built", out.relative_to(HERE), len(text), "bytes")
    if "--install" in sys.argv:
        dest = themes_dir()
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out, dest / OUT)
        print("installed", dest / OUT, "- enable it in Vencord > Themes")


if __name__ == "__main__":
    main()
