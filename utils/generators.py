import numpy as np

def generate_random_dataset(dist_type, rows, cols, low=0, high=100):
    if dist_type == "Integer":
        return np.random.randint(low, high, size=(rows, cols))
    elif dist_type == "Float":
        return np.random.uniform(low, high, size=(rows, cols))
    elif dist_type == "Normal":
        return np.random.randn(rows, cols) * ((high-low)/4) + (high+low)/2
    elif dist_type == "Zeros":
        return np.zeros((rows, cols))
    elif dist_type == "Ones":
        return np.ones((rows, cols))
    elif dist_type == "Identity":
        return np.eye(rows, cols)
    return np.array([])
