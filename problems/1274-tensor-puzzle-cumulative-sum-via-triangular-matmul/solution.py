import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    N = np.arange(len(a))
    low_tri = (N[:, None] <= N[None, :]).astype(float)

    return a@low_tri