# Chương trình K-Nearest Neighbors (KNN) Scratch

Dưới đây là phần triển khai thuật toán K-Nearest Neighbors (KNN) từ đầu sử dụng thư viện NumPy.

## Thuật toán KNN bằng Python

```python
import numpy as np

def KNN(x, X, Y, k=5):
    """
    x : (n_features,)
    X : (n_samples, n_features)
    Y : (n_samples,)
    """

    X = np.asarray(X)
    Y = np.asarray(Y)
    x = np.asarray(x)

    assert k > 0, "k must be positive."
    assert k <= len(X), "k exceeds the number of training samples."

    # Step 1: Compute Euclidean distances
    distances = np.linalg.norm(X - x, axis=1)

    # Step 2: Select k nearest neighbors
    nearest = np.argsort(distances)[:k]

    # Step 3: Majority voting
    labels = Y[nearest]

    values, counts = np.unique(labels, return_counts=True)

    return values[np.argmax(counts)]
```
