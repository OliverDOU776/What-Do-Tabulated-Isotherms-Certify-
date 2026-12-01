"""Shared Nature Chemical Engineering figure styling and data loaders."""
from pathlib import Path
import json
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parent.parent
FIGDATA_DIR = ROOT / "figdata"
GEN_DIR = ROOT / "generated"
FONTS_DIR = ROOT / "fonts"
OUT_DIR = ROOT / "figures"

# Consistent colour palette across all figures
BLUE = "#1f5fa8"        # Certified interval / band (Langmuir-site class)
BLUE_FILL = "#dbe9f6"   # Certified band light fill
RED = "#c0392b"         # Well-fitting parametric models / outside-window flags
ORANGE = "#e08a1e"      # Model ensemble
TEAL = "#2a9d8f"        # Shape-only / monotone class
BLACK = "#1f242b"       # Measured data points and primary ink
DARK_GREY = "#4a5560"   # Dark neutral for non-certified primary comparisons
GREY = "#76808c"        # Context / secondary series
GREY_LIGHT = "#cfd6de"  # Muted background intervals / reference lines
GREY_PALE = "#eef2f6"   # Subtle region shading

GAS_LABELS = {
    "Carbon Dioxide/Methane": "CO\u2082/CH\u2084",
    "Methane/Nitrogen": "CH\u2084/N\u2082",
    "Carbon Dioxide/Nitrogen": "CO\u2082/N\u2082",
    "Ethene/Ethane": "C\u2082H\u2084/C\u2082H\u2086",
    "Ethane/Methane": "C\u2082H\u2086/CH\u2084",
    "Oxygen/Nitrogen": "O\u2082/N\u2082",
    "Acetylene/Ethene": "C\u2082H\u2082/C\u2082H\u2084",
    "Carbon Dioxide/Carbon monoxide": "CO\u2082/CO",
    "Propene/N-propane": "C\u2083H\u2086/C\u2083H\u2088",
    "Acetylene/Carbon Dioxide": "C\u2082H\u2082/CO\u2082",
    "Carbon Dioxide/Hydrogen": "CO\u2082/H\u2082",
    "Carbon Dioxide/Ethene": "CO\u2082/C\u2082H\u2084",
    "N-propane/Ethene": "C\u2083H\u2088/C\u2082H\u2084",
    "Propene/Ethene": "C\u2083H\u2086/C\u2082H\u2084",
    "Carbon Dioxide/N-propane": "CO\u2082/C\u2083H\u2088",
    "Carbon Dioxide/Propene": "CO\u2082/C\u2083H\u2086",
}

SUPERSCRIPTS = str.maketrans("0123456789-", "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079\u207b")


def mm(val_mm: float) -> float:
    """Convert millimetres to inches."""
    return val_mm / 25.4


def setup_style() -> None:
    """Register Calibri TTFs and set Nature-grade matplotlib rcParams."""
    for ttf in sorted(FONTS_DIR.glob("CALIBRI*.TTF")):
        font_manager.fontManager.addfont(str(ttf))

    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Calibri"],
        "font.size": 6.6,
        "axes.titlesize": 7.2,
        "axes.labelsize": 7.2,
        "xtick.labelsize": 6.5,
        "ytick.labelsize": 6.5,
        "legend.fontsize": 6.5,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "mathtext.fontset": "custom",
        "mathtext.rm": "Calibri",
        "mathtext.it": "Calibri:italic",
        "mathtext.bf": "Calibri:bold",
        "mathtext.sf": "Calibri",
        "mathtext.default": "regular",
        "axes.linewidth": 0.65,
        "axes.edgecolor": BLACK,
        "axes.labelcolor": BLACK,
        "xtick.color": BLACK,
        "ytick.color": BLACK,
        "text.color": BLACK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.minor.width": 0.4,
        "ytick.minor.width": 0.4,
        "xtick.major.size": 2.8,
        "ytick.major.size": 2.8,
        "xtick.minor.size": 1.6,
        "ytick.minor.size": 1.6,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "legend.frameon": False,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
    })


def load_figdata(stem: str) -> dict:
    """Load figdata/<stem>.json."""
    with open(FIGDATA_DIR / f"{stem}.json", "r", encoding="utf-8") as fh:
        return json.load(fh)


def clean_tex(val: str) -> str:
    """Convert LaTeX macro string formatting to plain text."""
    return str(val).replace("{,}", ",").replace("\\%", "%").strip()


def tex_to_float(val: str) -> float:
    """Parse a clean numeric float from a LaTeX macro string."""
    s = clean_tex(val).replace(",", "").replace("%", "")
    return float(s)


def load_numbers() -> dict:
    """Load generated/numbers_nce.json with cleaned display strings."""
    with open(GEN_DIR / "numbers_nce.json", "r", encoding="utf-8") as fh:
        raw = json.load(fh)
    return {k: clean_tex(v) for k, v in raw.items()}


def pow10_str(exp: int) -> str:
    """Format 10^exp using Unicode superscripts so font size stays >= 6.5 pt."""
    return "10" + str(exp).translate(SUPERSCRIPTS)


def plain_log_fmt(val, _pos=None) -> str:
    """Human-readable log tick formatter without tiny mathtext superscripts."""
    if val <= 0:
        return "0"
    import math
    lg = math.log10(val)
    r = round(lg)
    if abs(lg - r) < 1e-6:
        if r == -3:
            return "0.001"
        if r == -2:
            return "0.01"
        if r == -1:
            return "0.1"
        if r == 0:
            return "1"
        if r == 1:
            return "10"
        if r == 2:
            return "100"
        if r == 3:
            return "1,000"
        return pow10_str(r)
    return f"{val:g}"


LOG_FMT = FuncFormatter(plain_log_fmt)


def add_panel_label(fig: plt.Figure, x: float, y: float, letter: str) -> None:
    """Add bold lowercase 8 pt Nature panel label in figure coordinates."""
    fig.text(x, y, letter, fontsize=8.0, fontweight="bold", color=BLACK, ha="left", va="top")


def place_inline_parts(
    fig: plt.Figure,
    x_fig: float,
    y_fig: float,
    parts: list,
    fontsize: float = 7.2,
    subsize: float = 6.2,
    color: str = BLACK,
    fontweight: str = "normal",
    align: str = "center",
    va: str = "bottom",
) -> None:
    """Place horizontal text with >= 6 pt Calibri subscripts and zero span overlap."""
    fig.set_dpi(300)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    objs = []
    for txt, is_sub in parts:
        t = fig.text(
            0.5, y_fig, txt,
            fontsize=subsize if is_sub else fontsize,
            color=color, fontweight=fontweight,
            ha="left", va=va,
        )
        objs.append((t, is_sub))
    fig.canvas.draw()
    widths = [t.get_window_extent(renderer).width / fig.bbox.width for t, _ in objs]
    gap_fig = (1.1 / 72.0) / fig.get_figwidth()
    dy_sub_fig = (-1.1 / 72.0) / fig.get_figheight() if va == "bottom" else (-1.8 / 72.0) / fig.get_figheight()
    total_w = sum(widths) + gap_fig * max(0, len(objs) - 1)
    if align == "center":
        x_cur = x_fig - 0.5 * total_w
    elif align == "right":
        x_cur = x_fig - total_w
    else:
        x_cur = x_fig
    for (t, is_sub), w in zip(objs, widths):
        t.set_position((x_cur, y_fig + (dy_sub_fig if is_sub else 0.0)))
        x_cur += w + gap_fig


def place_vertical_parts(
    fig: plt.Figure,
    x_fig: float,
    yc_fig: float,
    parts: list,
    fontsize: float = 7.2,
    subsize: float = 6.2,
    color: str = BLACK,
) -> None:
    """Place 90-degree rotated y-axis label with >= 6 pt Calibri subscripts and zero overlap."""
    fig.set_dpi(300)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    objs = []
    for txt, is_sub in parts:
        t = fig.text(
            x_fig, 0.5, txt,
            fontsize=subsize if is_sub else fontsize,
            color=color, rotation=90,
            ha="center", va="bottom",
        )
        objs.append((t, is_sub))
    fig.canvas.draw()
    heights = [t.get_window_extent(renderer).height / fig.bbox.height for t, _ in objs]
    gap_fig = (1.1 / 72.0) / fig.get_figheight()
    dx_sub_fig = (1.1 / 72.0) / fig.get_figwidth()
    total_h = sum(heights) + gap_fig * max(0, len(objs) - 1)
    y_cur = yc_fig - 0.5 * total_h
    for (t, is_sub), h in zip(objs, heights):
        t.set_position((x_fig + (dx_sub_fig if is_sub else 0.0), y_cur))
        y_cur += h + gap_fig


def save_figure(fig: plt.Figure, stem: str) -> None:
    """Save PDF and 300-dpi PNG to figures/ preserving exact canvas dimensions."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DIR / f"{stem}.pdf", format="pdf")
    fig.savefig(OUT_DIR / f"{stem}.png", format="png", dpi=300)
    plt.close(fig)
