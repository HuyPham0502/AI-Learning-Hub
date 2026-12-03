# Chương trình Gradient Boosting từ đầu bằng NumPy

Dưới đây là mã nguồn tự triển khai thuật toán **Gradient Boosting Regressor (với hàm mất mát MSE)** từ đầu sử dụng NumPy.

## Triển khai Gradient Boosting Scratch

```python
import numpy as np


class DecisionStumpRegressor:
    """Cây hồi quy nông (độ sâu = 1) dùng để học phần dư."""

    def __init__(self):
        self.feature = None
        self.threshold = None
        self.left_val = 0.0
        self.right_val = 0.0

    def fit(self, X, residuals):
        n_samples, n_features = X.shape
        best_mse = float("inf")

        for feat_idx in range(n_features):
            for thresh in np.unique(X[:, feat_idx]):
                left_mask = X[:, feat_idx] <= thresh
                right_mask = ~left_mask
                if np.sum(left_mask) == 0 or np.sum(right_mask) == 0:
                    continue

                left_val = np.mean(residuals[left_mask])
                right_val = np.mean(residuals[right_mask])

                preds = np.where(left_mask, left_val, right_val)
                mse = np.mean((residuals - preds) ** 2)

                if mse < best_mse:
                    best_mse = mse
                    self.feature = feat_idx
                    self.threshold = thresh
                    self.left_val = left_val
                    self.right_val = right_val

    def predict(self, X):
        mask = X[:, self.feature] <= self.threshold
        return np.where(mask, self.left_val, self.right_val)


class GradientBoostingRegressorScratch:
    def __init__(self, n_estimators=50, learning_rate=0.1):
        self.n_estimators = n_estimators
        self.learning_rate = learning_rate
        self.init_pred = 0.0
        self.trees = []

    def fit(self, X, y):
        X, y = np.array(X), np.array(y, dtype=float)
        # Bước 1: Khởi tạo dự đoán ban đầu F_0(x) = trung bình y
        self.init_pred = np.mean(y)
        current_pred = np.full(len(y), self.init_pred)
        self.trees = []

        # Bước 2: Lặp tuần tự qua M cây
        for _ in range(self.n_estimators):
            # Tính phần dư (Negative Gradient của MSE)
            residuals = y - current_pred

            # Huấn luyện cây mới để dự đoán phần dư
            tree = DecisionStumpRegressor()
            tree.fit(X, residuals)
            self.trees.append(tree)

            # Cập nhật dự đoán tổng hợp với Learning Rate
            current_pred += self.learning_rate * tree.predict(X)

    def predict(self, X):
        X = np.array(X)
        pred = np.full(len(X), self.init_pred)
        for tree in self.trees:
            pred += self.learning_rate * tree.predict(X)
        return pred


if __name__ == "__main__":
    # Dữ liệu mẫu: Diện tích (m2) -> Giá nhà (tỷ)
    X_train = np.array([[30], [50], [70], [90], [110]])
    y_train = np.array([1.5, 2.5, 3.6, 4.5, 5.5])

    gb = GradientBoostingRegressorScratch(n_estimators=50, learning_rate=0.1)
    gb.fit(X_train, y_train)

    X_test = np.array([[40], [100]])
    print("Dự đoán Gradient Boosting:", np.round(gb.predict(X_test), 2))
```
