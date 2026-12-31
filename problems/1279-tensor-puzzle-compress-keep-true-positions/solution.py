import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    # Your code here
    n = len(v)
    dest = np.cumsum(g.astype(int)) - 1
    temp = dest[None, :] == np.arange(n)[:, None]

    temp = g & temp
    return np.sum(v[None, :] * temp.astype(int), axis = 1)
               
