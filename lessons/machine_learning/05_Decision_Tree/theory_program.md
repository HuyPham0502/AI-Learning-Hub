# Chương trình Decision Tree từ đầu bằng NumPy

Dưới đây là mã nguồn tự triển khai thuật toán **Decision Tree (Phân loại với Gini Impurity)** từ đầu sử dụng NumPy.

## Triển khai Decision Tree Scratch

```python
import numpy as np


class Node:
    def __init__(self, feature=None, threshold=None, left=None, right=None, value=None):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.value = value  # Chỉ có giá trị ở Leaf Node


class DecisionTreeClassifierScratch:
    def __init__(self, max_depth=5, min_samples_split=2):
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.root = None

    def _gini(self, y):
        _, counts = np.unique(y, return_counts=True)
        probs = counts / len(y)
        return 1.0 - np.sum(probs ** 2)

    def _best_split(self, X, y):
        n_samples, n_features = X.shape
        best_gain = -1.0
        split_idx, split_thresh = None, None
        parent_gini = self._gini(y)

        for feat_idx in range(n_features):
            thresholds = np.unique(X[:, feat_idx])
            for thresh in thresholds:
                left_mask = X[:, feat_idx] <= thresh
                right_mask = ~left_mask
                if np.sum(left_mask) == 0 or np.sum(right_mask) == 0:
                    continue

                # Tính Gini trung bình có trọng số sau khi chia
                n_left, n_right = np.sum(left_mask), np.sum(right_mask)
                child_gini = (n_left / n_samples) * self._gini(y[left_mask]) + (
                    n_right / n_samples
                ) * self._gini(y[right_mask])
                gain = parent_gini - child_gini

                if gain > best_gain:
                    best_gain = gain
                    split_idx = feat_idx
                    split_thresh = thresh

        return split_idx, split_thresh, best_gain

    def _build_tree(self, X, y, depth=0):
        n_samples = len(y)
        n_classes = len(np.unique(y))

        # Điều kiện dừng -> tạo Leaf Node
        if depth >= self.max_depth or n_classes == 1 or n_samples < self.min_samples_split:
            values, counts = np.unique(y, return_counts=True)
            return Node(value=values[np.argmax(counts)])

        feat_idx, thresh, gain = self._best_split(X, y)
        if gain <= 0 or feat_idx is None:
            values, counts = np.unique(y, return_counts=True)
            return Node(value=values[np.argmax(counts)])

        left_mask = X[:, feat_idx] <= thresh
        left_child = self._build_tree(X[left_mask], y[left_mask], depth + 1)
        right_child = self._build_tree(X[~left_mask], y[~left_mask], depth + 1)
        return Node(feature=feat_idx, threshold=thresh, left=left_child, right=right_child)

    def fit(self, X, y):
        self.root = self._build_tree(np.array(X), np.array(y))

    def _predict_one(self, x, node):
        if node.value is not None:
            return node.value
        if x[node.feature] <= node.threshold:
            return self._predict_one(x, node.left)
        return self._predict_one(x, node.right)

    def predict(self, X):
        return np.array([self._predict_one(x, self.root) for x in np.array(X)])


if __name__ == "__main__":
    # Dữ liệu mẫu: [Nhiệt độ, Độ ẩm] -> Đi xem phim (1) / Ở nhà (0)
    X_train = np.array([[22, 60], [25, 70], [32, 85], [35, 90], [20, 50], [33, 80]])
    y_train = np.array([1, 1, 0, 0, 1, 0])

    tree = DecisionTreeClassifierScratch(max_depth=3)
    tree.fit(X_train, y_train)

    X_test = np.array([[24, 65], [34, 88]])
    print("Dự đoán:", tree.predict(X_test))  # Kỳ vọng: [1, 0]
```
