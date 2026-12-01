import pandas as pd

def rolling_hedge_ratio(y: pd.Series, x: pd.Series, window: int) -> pd.DataFrame:
    """Rolling OLS of y on x. Returns beta, alpha and the resulting spread."""
    beta = y.rolling(window).cov(x) / x.rolling(window).var()
    alpha = y.rolling(window).mean() - beta * x.rolling(window).mean()
    spread = y - alpha - beta * x
    return pd.DataFrame({"beta": beta, "alpha": alpha, "spread": spread})