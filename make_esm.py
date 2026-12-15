"""ESM athlete testing pipeline: one abstract cover, one labelled diagram, per mode.

The cover carries no words, like every other cover here: five mismatched
sources, one reconciled spine, one ordered record. The diagram names the parts.

    python3 make_esm.py   ->  assets/covers/esm_pipeline_<mode>.png
                              assets/figures/esm_diagram_<mode>.png
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["font.family"] = ["Helvetica Neue", "Helvetica", "Arial"]

DPI, DIAG_DPI = 100, 152
INK, MID, GREY, FAINT = "#14181D", "#5A6472", "#99A1AC", "#DDE3EA"
MODES = {"analyst": ("#990000", "#FFCC00"), "sports": ("#0064A4", "#FFD200")}

os.makedirs("assets/covers", exist_ok=True)
for _m in MODES:
    os.makedirs(f"assets/figures/{_m}", exist_ok=True)


def track(t):
    """Matplotlib has no letter-spacing, so space the small caps by hand."""
    return "\u2009".join(t).replace("\u2009 \u2009", "\u2009\u2009 \u2009\u2009")


def canvas(w, h, dpi=DPI):
    """w, h are output pixels; a higher dpi scales every label up inside them."""
    fig = plt.figure(figsize=(w / dpi, h / dpi), dpi=dpi)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes((0, 0, 1, 1))
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    return fig, ax


# ---------------------------------------------------------------- the cover
def cover(mode):
    """Five sources that don't agree, one reconciled spine, one ordered record."""
    accent, gold = MODES[mode]
    rng = np.random.default_rng(11)
    fig, ax = canvas(1600, 420)

    bands = [(0.235, 0.024, 0.000), (0.368, 0.016, 0.020), (0.500, 0.027, -0.024),
             (0.632, 0.018, 0.011), (0.765, 0.022, -0.015)]
    spine_x, spine_lo, spine_hi = 0.450, 0.255, 0.745
    grid_x0 = 0.580

    for y, sd, dx in bands:
        xs = np.clip(rng.normal(0.112 + dx, 0.026, 130), 0.035, 0.205)
        ys = rng.normal(y, sd, 130)
        ax.scatter(xs, ys, s=9, color=GREY, alpha=.8, edgecolor="none", zorder=3)
        for i in rng.choice(130, 16, replace=False):
            x0, y0 = xs[i], ys[i]
            y1 = rng.uniform(spine_lo + .02, spine_hi - .02)
            t = np.linspace(0, 1, 50)
            ax.plot((1 - t) ** 2 * x0 + 2 * (1 - t) * t * 0.30 + t ** 2 * spine_x,
                    (1 - t) ** 2 * y0 + 2 * (1 - t) * t * y0 + t ** 2 * y1,
                    color=FAINT, lw=.65, alpha=.75, zorder=1)

    # everything arrives in one column, on one set of terms
    ax.plot([spine_x, spine_x], [spine_lo, spine_hi], color=gold, lw=3.4,
            solid_capstyle="round", zorder=4)
    sy = rng.uniform(spine_lo, spine_hi, 120)
    ax.scatter(np.full(120, spine_x) + rng.normal(0, .0035, 120), sy,
               s=11, color=accent, alpha=.9, edgecolor="none", zorder=5)

    # and leaves as one ordered record
    gx = np.linspace(grid_x0, 0.972, 32)
    gy = np.linspace(0.255, 0.745, 7)
    GX, GY = np.meshgrid(gx, gy)
    ax.scatter(GX, GY, s=9, color=FAINT, edgecolor="none", zorder=2)
    pick = rng.random(GX.shape) < 0.12
    ax.scatter(GX[pick], GY[pick], s=11, color=accent, alpha=.8,
               edgecolor="none", zorder=3)
    for r in (1, 5):                       # two athletes read all the way across
        ax.scatter(gx, np.full(gx.size, gy[r]), s=12, color=accent, alpha=.95,
                   edgecolor="none", zorder=4)

    for k in range(22):
        y0 = rng.uniform(spine_lo, spine_hi)
        y1 = rng.uniform(0.255, 0.745)
        t = np.linspace(0, 1, 30)
        ax.plot((1 - t) ** 2 * spine_x + 2 * (1 - t) * t * 0.515 + t ** 2 * grid_x0,
                (1 - t) ** 2 * y0 + 2 * (1 - t) * t * ((y0 + y1) / 2) + t ** 2 * y1,
                color=FAINT, lw=.65, alpha=.8, zorder=1)

    fig.savefig(f"assets/covers/esm_pipeline_{mode}.png", dpi=DPI, facecolor="white")
    plt.close(fig)
    print(f"  cover esm_pipeline_{mode}")


# ------------------------------------------------------------- the diagram
def box(ax, x, y, w, h, label, sub=None, edge=None, lw=1.1, fs=13, bold=False,
        face="white", head_gap=0.075, line_gap=0.052, subhead=None):
    """Title sits a fixed distance below the box top, so tall boxes don't float."""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.010",
                                linewidth=lw, edgecolor=edge or "#E4E9EF", facecolor=face,
                                zorder=3, mutation_aspect=1 / 2.6))
    cx = x + w / 2
    ty = y + h - head_gap
    ax.text(cx, ty, label, ha="center", va="center", fontsize=fs,
            color=INK, fontweight="bold" if bold else "normal", zorder=4)
    if subhead:
        ax.text(cx, ty - 0.070, track(subhead), ha="center", va="center",
                fontsize=8.5, color="#AEB6C0", fontweight="bold", zorder=4)
    if sub:
        off = 0.135 if subhead else line_gap * 1.25
        for i, line in enumerate(sub.split("\n")):
            ax.text(cx, ty - off - line_gap * i, line, ha="center", va="center",
                    fontsize=10.5, color=MID, zorder=4)


def arrow(ax, x0, x1, y, color=GREY, lw=1.2):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="-|>",
                                 mutation_scale=11, linewidth=lw, color=color,
                                 shrinkA=0, shrinkB=0, zorder=2))


def diagram(mode):
    accent, gold = MODES[mode]
    fig, ax = canvas(1600, 780, dpi=DIAG_DPI)

    TOP, BOT = 0.820, 0.115
    HSPAN = TOP - BOT

    ax.text(0.030, 0.962, track("FROM MACHINE EXPORT TO A REPORT SOMEONE CAN USE"),
            fontsize=10.5, color=MID, fontweight="bold", va="center")
    ax.plot([0.030, 0.970], [0.930, 0.930], color="#E4E9EF", lw=1)

    for x, t, note, col in [
            (0.030, "FIVE-PLUS SYSTEMS", "each exports raw, in its own units", GREY),
            (0.255, "RECONCILE", "where most of the work is", GREY),
            (0.545, "ONE RECORD", "clean and raw, side by side", GREY),
            (0.780, "WHAT COMES OUT", "ready in about five seconds", accent)]:
        ax.text(x, 0.888, track(t), fontsize=9.5, color=GREY, fontweight="bold",
                va="center")
        ax.text(x, 0.852, note, fontsize=10.5, color=col, va="center",
                fontweight="bold" if col is accent else "normal")

    # 1. the systems
    srcs = ["Speed & acceleration", "Force & power", "Hockey dynamics",
            "Body composition", "Manual sheets"]
    bh = 0.113
    gap = (HSPAN - 5 * bh) / 4
    for i, s in enumerate(srcs):
        y = BOT + i * (bh + gap)
        box(ax, 0.030, y, 0.185, bh, srcs[4 - i], fs=12, head_gap=bh / 2)
        arrow(ax, 0.220, 0.250, y + bh / 2, color="#CBD3DC")

    # 2. reconcile
    box(ax, 0.255, BOT, 0.245, HSPAN, "Clean, convert, unify",
        subhead="WHAT IT FIXES",
        sub="one ID per athlete\nunits reconciled across systems\nmetrics computed, not read off\nwhich trial counts, and why",
        edge=accent, lw=1.6, fs=14, bold=True, head_gap=0.095, line_gap=0.088)
    ax.text(0.3775, BOT + 0.072, "written into the data dictionary",
            ha="center", fontsize=10, color=GREY, style="italic", zorder=4)
    arrow(ax, 0.503, 0.542, BOT + HSPAN / 2, color=accent, lw=1.6)

    # 3. the record
    box(ax, 0.545, BOT, 0.195, HSPAN, "One database",
        subhead="WHO IS IN IT", sub="elite high school\ncollege\nprofessional",
        edge=INK, lw=1.6, fs=14, bold=True, face="#FAFBFC",
        head_gap=0.095, line_gap=0.088)
    # a few rows of the record itself, echoing the cover
    rng = np.random.default_rng(3)
    gx = np.linspace(0.575, 0.710, 16)
    gy = np.linspace(0.205, 0.300, 5)
    GX, GY = np.meshgrid(gx, gy)
    ax.scatter(GX, GY, s=7, color="#DDE3EA", edgecolor="none", zorder=4)
    pick = rng.random(GX.shape) < 0.20
    ax.scatter(GX[pick], GY[pick], s=8, color=accent, alpha=.8,
               edgecolor="none", zorder=5)
    ax.add_patch(FancyBboxPatch((0.545, TOP - 0.012), 0.195, 0.012,
                                boxstyle="round,pad=0,rounding_size=0.003",
                                linewidth=0, facecolor=gold, zorder=5,
                                mutation_aspect=1 / 2.6))
    ax.text(0.6425, BOT + 0.042, "raw tables kept alongside", ha="center",
            fontsize=10, color=GREY, style="italic", zorder=4)

    # 4. what comes out
    outs = [("Quadrant report", "a new athlete, against\nthe right population"),
            ("Progress dashboard", "an existing athlete,\nagainst their own history"),
            ("Cluster evaluation", "baseball players grouped\non many dimensions")]
    oh = 0.200
    ogap = (HSPAN - 3 * oh) / 2
    for i, (t, sub) in enumerate(outs):
        y = BOT + i * (oh + ogap)
        t, sub = outs[2 - i]
        arrow(ax, 0.745, 0.777, y + oh / 2, color="#CBD3DC")
        box(ax, 0.780, y, 0.190, oh, t, sub=sub, fs=12.5, bold=True, head_gap=0.062)

    # who opens them
    ax.plot([0.030, 0.970], [0.062, 0.062], color="#E4E9EF", lw=1)
    ax.text(0.030, 0.028, track("OPENED BY"), fontsize=9.5, color=GREY,
            fontweight="bold", va="center")
    ax.text(0.205, 0.028,
            "data scientists   ·   strength & conditioning coaches   ·   skills coaches"
            "   ·   agents   ·   athletes",
            fontsize=11.5, color=INK, va="center")

    fig.savefig(f"assets/figures/{mode}/pipeline.png", dpi=DIAG_DPI, facecolor="white")
    plt.close(fig)
    print(f"  diagram {mode}/pipeline")


if __name__ == "__main__":
    for m in MODES:
        cover(m)
        diagram(m)
