import numpy as np
from sklearn.preprocessing import StandardScaler


def generate_synthetic_data(samples=1000):

    X = []
    y = []

    for _ in range(samples):

        # Normal traffic
        X.append([
            6,
            np.random.randint(40, 1500),
            np.random.randint(1024, 65535),
            np.random.randint(20, 1024)
        ])
        y.append(0)

        # DoS attack
        X.append([
            6,
            np.random.randint(1000, 1500),
            np.random.randint(1024, 65535),
            80
        ])
        y.append(1)

        # Brute Force
        X.append([
            6,
            np.random.randint(40, 200),
            np.random.randint(1024, 65535),
            22
        ])
        y.append(2)

        # Botnet
        X.append([
            17,
            np.random.randint(50, 1000),
            np.random.randint(1024, 65535),
            443
        ])
        y.append(3)

    X = np.array(X)
    y = np.array(y)

    scaler = StandardScaler()
    X = scaler.fit_transform(X)

    return X, y
