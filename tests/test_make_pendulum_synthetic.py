import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from make_pendulum_synthetic import LENGTHS_M, TRIALS, G, make_table


def test_shape_and_columns():
    df = make_table()
    assert len(df) == len(LENGTHS_M) * TRIALS
    assert list(df.columns) == ["length_m", "trial", "t10_s", "period_s"]


def test_reproducible():
    assert make_table().equals(make_table())


def test_slope_recovers_g():
    df = make_table()
    slope = np.polyfit(df["length_m"], df["period_s"] ** 2, 1)[0]
    g_fit = 4 * np.pi**2 / slope
    assert abs(g_fit - G) < 0.3
