# Triển khai Decision Tree với Scikit-Learn

Trong bài thực hành này, chúng ta sẽ dùng tập dữ liệu Iris để huấn luyện thuật toán. 

### Import neccessary packages

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Dataset
from sklearn import datasets
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandartScaler, MinMaxScaler, LabelEncoder

# Training and Evaluating
from sklearn.metrics import accuracy_score, mean_squared_error, classification_report, confusion_matrix, r2_score
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor, plot_tree
```

### 1. Read data

Tiếp theo, chúng ta đọc dữ liệu và hiểu sơ về dữ liệu thế nào.
```python
iris = datasets.load_iris()
iris_X, iris_y = iris.data, iris.target
feature_names = iris.feature_names
target_names = iris.target_names

print(f"Kích thước dữ liệu: {iris_X.shape}")
print(f"Số lượng đặc trưng: {len(feature_names)}")
print(f"Tên các đặc trưng: {features_name}")
print(f"Tên các nhãn: {target_names}")
```

Sau đó mình chuyển đổi kiểu dữ liệu về dạng DataFrame để dễ dàng tương tác và xử lý.
```python
iris_df = pd.Datarame(iris_X, columns=feature_names)
iris_df['target'] = iris_y
iris_df['species'] = [target_names[i] for i in iris_y]
iris_df.head()
```

### 2. EDA

Sau khi đã có dữ liệu rồi, chúng ta bắt đầu phân tích dữ liệu để hiểu sâu về cấu trúc, phân phối từ đó làm sạch và chuẩn bị dữ liệu phù hợp nhất cho mô hình có thể học được tốt nhất.

```python
# Visualization
fig, axes = plt.subplots(3, 2, figsize=(15, 18))

# 1. Phân phối đặc trưng theo giống
for i, feature in enumerate(feature_names):
    ax = axes[i//2, i%2]
    iris_df.boxplot(column=feature, by="species", ax=ax)
    