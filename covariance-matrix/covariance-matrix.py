import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    x = np.array(X)
    x = np.subtract(x,np.mean(x, axis=0))
    p = (x.T@x)/(len(x)-1)
    return p.tolist()
    