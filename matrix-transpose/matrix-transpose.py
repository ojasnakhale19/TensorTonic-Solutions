import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    a = np.asarray(A,dtype=int)
    return np.linalg.matrix_transpose(a)
    pass
