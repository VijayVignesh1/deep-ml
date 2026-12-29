import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    N = np.arange(n)
    return (N[:, None] == N[None, :]).astype(float)
    
    