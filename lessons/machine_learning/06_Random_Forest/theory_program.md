# Chương trình Random Forest từ đầu bằng NumPy

Dưới đây là mã nguồn tự triển khai thuật toán **Random Forest (Bagging + Feature Randomness + Majority Voting)** sử dụng NumPy.

## Triển khai Random Forest Scratch

```python
import numpy as np


class SimpleDecisionTree:
    """Cây quyết định hỗ trợ chọn ngẫu nhiên tập con đặc trưng (max_features) tại mỗi nút."""

    def __init__(self, max_depth=5, max_features=None):
        self.max_depth = max_depth
        self.max_features = max_features
        self.root = None

    def _gini(self, y):
        _, counts = np.unique(y, return_counts=True)
        probs = counts / len(y)
        return 1.0 - np.sum(probs ** 2)

    def _best_split(self, X, y):
        n_samples, n_features = X.shape
        n_sub = self.max_features or n_features
        # Feature Randomness: chỉ xét ngẫu nhiên n_sub đặc trưng
        feat_indices = np.random.choice(n_features, size=n_sub, replace=False)

        best_gain = -1.0
        best_feat, best_thresh = None, None
        parent_gini = self._gini(y)

        for feat_idx in feat_indices:
            for thresh in np.unique(X[:, feat_idx]):
                left_mask = X[:, feat_idx] <= thresh
                right_mask = ~left_mask
                if np.sum(left_mask) == 0 or np.sum(right_mask) == 0:
                    continue

                child_gini = (np.sum(left_mask) / n_samples) * self._gini(y[left_mask]) + (
                    np.sum(right_mask) / n_samples
                ) * self._gini(y[right_mask])
                gain = parent_gini - child_gini

                if gain > best_gain:
                    best_gain = gain
                    best_feat = feat_idx
                    best_thresh = thresh

        return best_feat, best_thresh, best_gain

    def _build(self, X, y, depth=0):
        if depth >= self.max_depth or len(np.unique(y)) == 1 or len(y) < 2:
            vals, counts = np.unique(y, return_counts=True)
            return {"leaf": vals[np.argmax(counts)]}

        feat, thresh, gain = self._best_split(X, y)
        if gain <= 0 or feat is None:
            vals, counts = np.unique(y, return_counts=True)
            return {"leaf": vals[np.argmax(counts)]}

        left_mask = X[:, feat] <= thresh
        return {
            "feat": feat,
            "thresh": thresh,
            "left": self._build(X[left_mask], y[left_mask], depth + 1),
            "right": self._build(X[~left_mask], y[~left_mask], depth + 1),
        }

    def fit(self, X, y):
        self.root = self._build(X, y)

    def _predict_one(self, x, node):
        if "leaf" in node:
            return node["leaf"]
        branch = node["left"] if x[node["feat"]] <= node["thresh"] else node["right"]
        return self._predict_one(x, branch)

    def predict(self, X):
        return np.array([self._predict_one(x, self.root) for x in X])


class RandomForestScratch:
    def __init__(self, n_estimators=10, max_depth=5):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.trees = []

    def fit(self, X, y):
        X, y = np.array(X), np.array(y)
        n_samples, n_features = X.shape
        max_features = max(1, int(np.sqrt(n_features)))
        self.trees = []

        for _ in range(self.n_estimators):
            # Bước 1: Bootstrap Sampling (lấy mẫu ngẫu nhiên có hoàn lại)
            idxs = np.random.choice(n_samples, size=n_samples, replace=True)
            tree = SimpleDecisionTree(max_depth=self.max_depth, max_features=max_features)
            # Bước 2: Huấn luyện từng cây độc lập
            tree.fit(X[idxs], y[idxs])
            self.trees.append(tree)

    def predict(self, X):
        X = np.array(X)
        # Thu thập dự đoán từ tất cả các cây: shape (n_estimators, n_samples)
        all_preds = np.array([tree.predict(X) for tree in self.trees])
        # Bước 3: Majority Voting cho từng mẫu
        final_preds = []
        for col in all_preds.T:
            vals, counts = np.unique(col, return_counts=True)
            final_preds.append(vals[np.argmax(counts)])
        return np.array(final_preds)


if __name__ == "__main__":
    np.random.seed(42)
    X_train = np.array([[1, 2], [2, 3], [3, 1], [8, 7], [9, 8], [7, 9]])
    y_train = np.array([0, 0, 0, 1, 1, 1])

    rf = RandomForestScratch(n_estimators=15, max_depth=3)
    rf.fit(X_train, y_train)

    X_test = np.array([[2, 2], [8, 8]])
    print("Dự đoán Random Forest:", rf.predict(X_test))  # Kỳ vọng: [0, 1]
```
