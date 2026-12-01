import numpy as np
import pandas as pd
from src.statistics.hedge_ratio import rolling_hedge_ratio

def test_rolling_tracks_drifting_beta():
    rng = np.random.default_rng(7)
    n = 4000
    x = np.cumsum(rng.normal(0, 0.01, n))
    beta_true = np.linspace(1.0, 1.4, n)
    noise = np.zeros(n)
    for t in range(1, n):
        noise[t] = 0.9 * noise[t - 1] + rng.normal(0, 0.003)
    y = beta_true * x + noise

    out = rolling_hedge_ratio(pd.Series(y), pd.Series(x), 168).dropna()
    rolling_err = (out["beta"] - beta_true[out.index]).abs().mean()
    static_beta = np.polyfit(x, y, 1)[0]
    static_err = np.abs(beta_true - static_beta).mean()
    assert rolling_err < static_err