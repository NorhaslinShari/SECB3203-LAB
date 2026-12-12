"""Week 9 - NumPy for a genes x samples count matrix."""
import numpy as np


def cpm(counts: np.ndarray) -> np.ndarray:
    """Counts per million, computed per sample (column)."""
    counts = np.asarray(counts, dtype=float)
    library = counts.sum(axis=0)
    if np.any(library == 0):
        raise ValueError("A sample has zero total counts.")
    return counts / library * 1_000_000


def log2p(x: np.ndarray, pseudocount: float = 1.0) -> np.ndarray:
    """log2(x + pseudocount); the pseudocount avoids log2(0)."""
    x = np.asarray(x, dtype=float)
    if pseudocount <= 0:
        raise ValueError("pseudocount must be positive.")
    if np.any(x < 0):
        raise ValueError("values must be non-negative.")
    return np.log2(x + pseudocount)


def zscore_rows(x: np.ndarray) -> np.ndarray:
    """Standardise each row (gene) to mean 0 and standard deviation 1.

    Uses the population standard deviation. Rows with zero variance become 0.0.
    """
    x = np.asarray(x, dtype=float)
    means = x.mean(axis=1, keepdims=True)
    stds = x.std(axis=1, keepdims=True, ddof=0)
    
    out = np.zeros_like(x)
    np.divide(x - means, stds, out=out, where=stds > 0)
    return out

z = zscore_rows(np.array([[1.0, 2.0, 3.0], [5.0, 5.0, 5.0]]))
print(z[0])  # Should print approximately [-1.2247449, 0.0, 1.2247449]


def top_variable(x: np.ndarray, n: int) -> np.ndarray:
    """Indices of the n rows with the highest variance, most variable first."""
    x = np.asarray(x, dtype=float)
    variances = x.var(axis=1)
    return np.argsort(variances, kind="stable")[::-1][:n]

