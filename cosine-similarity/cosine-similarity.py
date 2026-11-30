import numpy as np
 

def cosine_similarity(a,b):
    a = np.asarray(a,dtype=float)
    b = np.asarray(b,dtype=float)
    a_norm = np.linalg.norm(a)
    b_norm = np.linalg.norm(b)
    if a_norm == 0 or b_norm ==0:
        return 0.0
    return float(np.dot(a,b)/(a_norm * b_norm))
