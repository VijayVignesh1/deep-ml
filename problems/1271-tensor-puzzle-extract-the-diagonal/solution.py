import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    # Your code here
    x = np.arange(len(A))
    y = np.arange(len(A[0]))
    return A[x,y]
