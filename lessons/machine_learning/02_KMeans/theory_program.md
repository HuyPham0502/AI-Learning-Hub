# Chương trình KMeans từ đầu bằng NumPy

Dưới đây là mã nguồn tự triển khai thuật toán KMeans từ đầu sử dụng thư viện NumPy.

## Triển khai KMeans Scratch

```python
import numpy as np

def kmeans(data, k: int= 2, max_iters=100):
  # Step 1: Initialize centroids
  centroids = [data[_] for _ in range(k)]

  for j in range(max_iters):

    # Step 2: Compute the distances by using Euclid Distance
    distances = np.sqrt(np.sum((data[ :, np.newaxis, :] - np.array(centroids)[np.newaxis, :, :])**2, axis=2))

    # Step 3: Assign the labels
    labels = np.argmin(distances, axis=1)

    # Step 4: Reassign the centroids
    centroids_new = [np.mean(data[labels == i], axis=0) for i in range(k)]

    # Step 5: Update centroids or return if convergence
    if np.array_equal(np.array(centroids), np.array(centroids_new)):
      print(f"Loop ends at: {j}")
      return centroids_new, labels
    else:
      centroids = centroids_new

if __name__ == "__main__":
    X = np.array([ [1, 2], [1.5, 1.8], [5, 8], [8, 8], [1, 0.6], [9, 11] ])
    print("\nOriginal Data\n")
    print(X)
    # Let's say we want 3 clusters
    centroids, labels = kmeans(X, k=3)

    print("\nFinal Centroids\n")
    print(centroids)

    print("\nLabels\n")
    print(labels)
```
