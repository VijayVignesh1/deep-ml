import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    # Your code here
    n = len(values[0])

    return values * (lengths[:,None] > np.arange(n)[None,:]).astype(int)
