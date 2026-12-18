"""Generate the synthetic pendulum dataset used by the demo notebook.

Periods follow T = 2*pi*sqrt(L/g) with g = 9.81 m/s^2, plus Gaussian timing
noise. The seed is fixed so the CSV is reproducible.
"""

from pathlib import Path

import numpy as np
import pandas as pd

G = 9.81  # m/s^2
LENGTHS_M = (0.40, 0.60, 0.80, 1.00, 1.20)
TRIALS = 5
NOISE_S = 0.02  # s, per-period noise SD; the ten-swing time gets 10 * NOISE_S = 0.2 s
SEED = 20261218


def make_table(seed: int = SEED) -> pd.DataFrame:
    """Return one row per trial: length, ten-swing time, and period."""
    rng = np.random.default_rng(seed)
    rows = []
    for length in LENGTHS_M:
        period = 2 * np.pi * np.sqrt(length / G)
        for trial in range(1, TRIALS + 1):
            t10 = round(10 * period + rng.normal(0, NOISE_S * 10), 2)
            rows.append(
                {
                    "length_m": length,
                    "trial": trial,
                    "t10_s": t10,
                    "period_s": round(t10 / 10, 3),
                }
            )
    return pd.DataFrame(rows)


if __name__ == "__main__":
    out = Path(__file__).resolve().parents[1] / "data" / "pendulum_synthetic.csv"
    make_table().to_csv(out, index=False)
    print(f"wrote {out}")
