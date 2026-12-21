"""Regenerate every chart on the site from the CSV files in data/.

Usage:  python3 scripts/make_figures.py
Output: public/figures/*.svg

All numbers come from the tables in the project reports (see data/README.md);
nothing here is simulated. Requires matplotlib and numpy.
"""

from pathlib import Path
import csv
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FixedLocator, NullLocator  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "public" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

# Palette: validated categorical slots (light surface), in fixed order.
BLUE, ORANGE, AQUA, YELLOW = "#0a0a0a", "#ff3b00", "#9a9a9a", "#cfcfcf"  # site palette: ink, accent, two greys
SITE_FONT = "'JetBrains Mono', ui-monospace, Menlo, Consolas, monospace"
TEXT, TEXT2, GRID, SURFACE = "#0a0a0a", "#6b6b6b", "#eeeeee", "#ffffff"

plt.rcParams.update({
    "svg.fonttype": "none",  # keep text as text so the site font is used
    "font.family": ["DejaVu Sans Mono"],  # metrics only; swapped for the site font below
    "font.size": 10,
    "axes.edgecolor": GRID,
    "axes.labelcolor": TEXT2,
    "axes.titlecolor": TEXT,
    "axes.titlesize": 11,
    "axes.titleweight": "normal",
    "axes.titlelocation": "left",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": GRID,
    "grid.linewidth": 0.8,
    "xtick.color": TEXT2,
    "ytick.color": TEXT2,
    "xtick.major.size": 0,
    "ytick.major.size": 0,
    "ytick.minor.size": 0,
    "legend.frameon": False,
    "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE,
    "lines.linewidth": 2,
    "lines.markersize": 7,
})


def read(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


def save(fig, name):
    fig.tight_layout()
    path = OUT / name
    fig.savefig(path, format="svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    # Text is kept as text: render it in the site's font stack rather than DejaVu.
    svg = path.read_text().replace("'DejaVu Sans Mono'", SITE_FONT).replace("DejaVu Sans Mono", SITE_FONT)
    path.write_text(svg)
    print("wrote", OUT / name)


def batch_axis(ax, batches):
    ax.set_xscale("log", base=2)
    ax.xaxis.set_major_locator(FixedLocator(batches))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels([str(b) for b in batches])
    ax.set_xlabel("Mini-batch size")


# ---------------------------------------------------------------- sharpness
rows = read("sharpness.csv")
series = {"SGD": BLUE, "Adam": ORANGE}
batches = sorted({int(r["batch"]) for r in rows})

fig, ax = plt.subplots(figsize=(6.4, 3.9))
for opt, color in series.items():
    rs = [r for r in rows if r["optimizer"] == opt]
    x = [int(r["batch"]) for r in rs]
    y = [float(r["top_eig_mean"]) for r in rs]
    e = [float(r["top_eig_std"]) for r in rs]
    lo = [min(err, val * 0.95) for val, err in zip(y, e)]  # keep bars positive on log axis
    ax.errorbar(x, y, yerr=[lo, e], color=color, marker="o", capsize=0, elinewidth=1.2,
                markeredgecolor=SURFACE, markeredgewidth=1.5, label=opt)
    ax.annotate(opt, (x[-1], y[-1]), xytext=(8, 0), textcoords="offset points",
                va="center", color=TEXT, fontsize=11)
ax.set_yscale("log")
batch_axis(ax, batches)
ax.set_ylabel("Top Hessian eigenvalue (log)")
ax.set_title("Sharpness rises with batch size for both optimizers")
ax.set_xlim(batches[0] / 1.3, batches[-1] * 1.9)
save(fig, "sharpness-vs-batch.svg")

fig, ax = plt.subplots(figsize=(6.4, 3.9))
for opt, color in series.items():
    rs = [r for r in rows if r["optimizer"] == opt]
    ax.errorbar([float(r["top_eig_mean"]) for r in rs], [float(r["test_acc_mean"]) for r in rs],
                yerr=[float(r["test_acc_std"]) for r in rs], fmt="o", color=color, elinewidth=1.2,
                markeredgecolor=SURFACE, markeredgewidth=1.5, label=opt)
ax.set_xscale("log")
ax.set_ylim(86, 94)
ax.set_xlabel("Top Hessian eigenvalue (log)")
ax.set_ylabel("Test accuracy (%)")
ax.set_title("Curvature spans ~100x, accuracy stays in 89-92%")
ax.legend(loc="lower right")
save(fig, "accuracy-vs-sharpness.svg")

pre = read("adam_preconditioned.csv")
fig, ax = plt.subplots(figsize=(6.4, 3.9))
x = [int(r["batch"]) for r in pre]
for key, label, color in [("raw_top_eig", "Raw Hessian", BLUE),
                          ("precond_top_eig", "Preconditioned", ORANGE)]:
    y = [float(r[key]) for r in pre]
    ax.plot(x, y, marker="o", color=color, markeredgecolor=SURFACE, markeredgewidth=1.5, label=label)
    ax.annotate(label, (x[-1], y[-1]), xytext=(8, 0), textcoords="offset points",
                va="center", color=TEXT, fontsize=11)
ax.axhline(3.8e4, color=TEXT2, linestyle=(0, (4, 3)), linewidth=1)
ax.annotate(r"Adam edge of stability, $38/\eta$", (x[0], 3.8e4), xytext=(0, 6),
            textcoords="offset points", color=TEXT2, fontsize=10)
ax.set_yscale("log")
batch_axis(ax, x)
ax.set_xlim(x[0] / 1.3, x[-1] * 2.6)
ax.set_ylim(10, 1.5e5)
ax.set_ylabel("Adam top eigenvalue (log)")
ax.set_title("In its own geometry, Adam's curvature is 50-90x larger")
save(fig, "adam-preconditioned.svg")

# ---------------------------------------------------------- tweet sentiment
rows = read("tweet_sentiment.csv")
models = ["MLP", "1D CNN", "LSTM", "Transformer encoder"]
colors = [BLUE, ORANGE, AQUA, YELLOW]
configs = [("200k", "20"), ("200k", "100"), ("2.5M", "20"), ("2.5M", "100")]
acc = {(r["model"], r["train_size"], r["emb_dim"]): float(r["best_val_acc"]) * 100 for r in rows}

fig, ax = plt.subplots(figsize=(7.2, 4.0))
width = 0.2
for i, (m, c) in enumerate(zip(models, colors)):
    xs = [j + (i - 1.5) * width for j in range(len(configs))]
    ys = [acc[(m, s, d)] for s, d in configs]
    ax.bar(xs, ys, width=width - 0.03, color=c, label=m, zorder=3)
ax.set_xticks(range(len(configs)))
ax.set_xticklabels([f"{s} tweets\n{d}-d GloVe" for s, d in configs])
ax.set_ylim(70, 89)
ax.grid(axis="x", visible=False)
ax.set_ylabel("Best validation accuracy (%)")
ax.set_title("The 1D CNN matches the LSTM on the full dataset")
ax.legend(ncol=4, loc="upper left", fontsize=10, handlelength=1, columnspacing=1.2)
save(fig, "tweet-sentiment-accuracy.svg")

# ------------------------------------------------------- Shor energy scale
# <H_tot> ~ (hbar*omega/2) * 2^(36 n^2), hbar*omega = 1e-24 J (report, section 6.3-6.4)
ns = list(range(2, 13))
log10E = [math.log10(0.5e-24) + 36 * n * n * math.log10(2) for n in ns]
fig, ax = plt.subplots(figsize=(6.4, 3.9))
ax.plot(ns, log10E, marker="o", color=BLUE, markeredgecolor=SURFACE, markeredgewidth=1.5)
ax.axhline(math.log10(4e69), color=ORANGE, linewidth=1.5, linestyle=(0, (4, 3)))
ax.annotate("Mass-energy of the observable universe (about 4 × 10⁶⁹ J)", (4.2, math.log10(4e69)),
            xytext=(0, -16), textcoords="offset points", color=TEXT, fontsize=10)
for n, label in [(7, "two-digit N"), (10, "three-digit N")]:
    y = log10E[ns.index(n)]
    ax.annotate(f"{label}: $10^{{{y:.0f}}}$ J", (n, y), xytext=(-10, 0), textcoords="offset points",
                ha="right", va="center", color=TEXT, fontsize=10)
ax.set_xlabel("Bit length n of the number N to factor")
ax.set_ylabel("Energy, log₁₀(J)")
ax.set_title(r"Required oscillator energy grows as $2^{\Theta(n^2)}$")
ax.set_xticks(ns)
ax.set_ylim(-180, 1650)
save(fig, "shor-energy.svg")
