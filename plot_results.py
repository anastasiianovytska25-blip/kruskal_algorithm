"""Build docs/benchmark.png from results_avg.txt."""
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

data = {}
n = density = matrix = None
with open("results_avg.txt", encoding="utf-8") as f:
    for line in f:
        if m := re.search(r"n = (\d+)", line):
            n = int(m[1])
        elif m := re.search(r"Щільність = ([\d.]+)", line):
            density = float(m[1])
        elif m := re.search(r"середній час = ([\d.]+)", line):
            if line.startswith("Матриця"):
                matrix = float(m[1])
            else:
                data.setdefault(density, []).append((n, matrix * 1000, float(m[1]) * 1000))

fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, d in zip(axes, (0.2, 1.0)):
    ns, mat, lst = zip(*data[d])
    ax.plot(ns, mat, "o-", color="#2563eb", label="Adjacency matrix")
    ax.plot(ns, lst, "s--", color="#ea580c", label="Adjacency list")
    ax.set_title(f"Density = {d:g}")
    ax.set_xlabel("Vertices")
    ax.grid(alpha=0.3)
axes[0].set_ylabel("Mean time over 20 runs, ms")
axes[0].legend()
fig.tight_layout()
fig.savefig("docs/benchmark.png", dpi=150)
