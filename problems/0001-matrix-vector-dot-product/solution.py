
import numpy as np

def matrix_dot_vector(a, b):
    ar1 = np.array(a)
    ar2 = np.array(b)

    if ar1.shape[1] != ar2.shape[0]:
        return -1

    return (ar1 @ ar2).tolist()
