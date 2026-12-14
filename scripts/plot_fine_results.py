"""Focused layout and N=100 arrival figures for the fine awareness sweep."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap

from pypibt.crowd.maps import make_map


def draw_layouts(output):
    specs = [
        ("barrier", 12, "Original barrier (5 × 5)"),
        ("barrier_tall", 12, "Tall barrier (5 × 20)"),
        ("walls", 12, "Original walls (length 12)"),
        ("walls_thick", 18, "Thick walls (length 18)")
    ]
    fig, axes = plt.subplots(2, 2, figsize=(7, 7), constrained_layout=True)
    colors = ListedColormap(["#344054", "#fafafa"])
    for ax, (kind, length, title) in zip(axes.flat, specs):
        grid = make_map(kind, length=length)
        ax.imshow(grid.astype(int), cmap=colors, vmin=0, vmax=1)
        ax.set(title=title, xticks=[], yticks=[])
    fig.savefig(output, dpi=160)
    plt.close(fig)


def draw_arrivals(aggregate, output):
    with Path(aggregate).open() as stream:
        rows = list(csv.DictReader(stream))
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True, constrained_layout=True)
    for ax, kind, title in zip(
        axes,
        ("barrier_tall", "walls_thick"),
        ("Tall barrier", "Thick walls"),
    ):
        subset = [r for r in rows if r["map"] == kind and r["n"] == "100"]
        baseline = next(r for r in subset if r["method"] == "distance")
        ax.axhline(float(baseline["capped_arrival"]), color="#343a40", label="Distance")
        for method, color, style in (
            ("traffic", "#2878b5", "--"),
            ("geometry", "#dc6b20", "-"),
        ):
            series = sorted(
                (r for r in subset if r["method"] == method),
                key=lambda r: float(r["fraction"]),
            )
            x = np.array([float(r["fraction"]) for r in series])
            y = np.array([float(r["capped_arrival"]) for r in series])
            low = np.array([float(r["capped_arrival_low"]) for r in series])
            high = np.array([float(r["capped_arrival_high"]) for r in series])
            ax.plot(x, y, style, color=color, label=method.capitalize())
            ax.fill_between(x, low, high, color=color, alpha=0.13)
        ax.set(title=title, xlabel="Aware fraction", xlim=(0, 1))
        ax.grid(alpha=0.2)
    axes[0].set_ylabel("Mean arrival steps")
    axes[1].legend()
    fig.suptitle("N=100, 20 paired seeds; bands show seed-bootstrap 95% intervals")
    fig.savefig(output, dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    directory = Path("results/fine")
    figures = directory / "figures"
    figures.mkdir(exist_ok=True)
    draw_layouts(figures / "layout-comparison.png")
    draw_arrivals(directory / "aggregate.csv", figures / "n100-arrival.png")
