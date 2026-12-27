import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # Your code here
    # 1,2 1,3
    # 2,1 1,3
    # 2,3

    # 1  3,4,5
    # 2
    a = a.reshape(-1, 1)
    b = b.reshape(1, -1)
    return a @ b
