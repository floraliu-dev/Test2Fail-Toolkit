"""Generate the synthetic sample datasets shipped in dataset/.

Every value is drawn from a known distribution with a fixed seed, so the
files are reproducible and contain no measured data from any source.
"""
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "dataset"
N = 70

# name: (distribution, parameters)
SETS = {
    "dataset-1.csv": ("weibull", dict(beta=2.0, eta=24_000)),
    "dataset-2.csv": ("weibull", dict(beta=3.2, eta=32_000)),
    "dataset-3.csv": ("lognormal", dict(mu=9.9, sigma=0.45)),
}


def draw(rng, dist, p):
    if dist == "weibull":
        return p["eta"] * rng.weibull(p["beta"], N)
    return rng.lognormal(p["mu"], p["sigma"], N)


def main():
    rng = np.random.default_rng(20261011)
    OUT.mkdir(exist_ok=True)
    for name, (dist, p) in SETS.items():
        cycles = np.round(draw(rng, dist, p)).astype(int)
        lines = ["cycles_to_failure"] + [str(c) for c in cycles]
        (OUT / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"{name}: {dist} {p}, n={N}, mean={cycles.mean():.0f}")


if __name__ == "__main__":
    main()
