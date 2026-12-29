import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    # Your code here
    rot = a.copy()
    rot[1:] = a[1:] - a[:-1]
    return rot
