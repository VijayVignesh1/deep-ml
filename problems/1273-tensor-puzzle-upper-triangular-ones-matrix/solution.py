import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    N = np.arange(n)
    return (N[:, None] <= N[None, :]).astype(float)