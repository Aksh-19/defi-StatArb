import numpy as np

def benjamini_hochberg(pvalues, alpha: float = 0.05) -> np.ndarray:
    """Boolean mask of discoveries, controlling the false discovery rate at alpha."""
    p = np.asarray(pvalues, float)
    m = len(p)
    order = np.argsort(p)
    thresholds = alpha * np.arange(1, m + 1) / m
    below = p[order] <= thresholds
    reject = np.zeros(m, dtype=bool)
    if below.any():
        k = np.max(np.nonzero(below)[0])     # largest rank passing its threshold
        reject[order[: k + 1]] = True
    return reject