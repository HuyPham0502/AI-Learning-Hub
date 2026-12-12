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

Sau khi đã có dữ liệu rồi, chúng ta bắt đầu phân tích dữ liệu để hiểu sâu về cấu trúc, phân phối từ đó làm sạch và chuẩn bị dữ liệu phù hợp nhất cho mô hình có thể học được tốt nhất. Phần phân tích dữ liệu này mình chỉ nói sơ qua để bạn dễ hình dung cần làm gì trong bước phân tích này.

### 3. Data Preparation

Bước này thì sẽ tách dữ liệu và chuẩn hóa lại, là bước xử lý dữ liệu cuối giúp dữ liệu sẵn sàng để đưa vào huấn luyện. Mình sử dụng hàm `train_test_split()` từ sklearn để tách dữ liệu thành tập train và test.  

```python
X_train_iris, X_test_iris, y_train_iris, y_test_iris = train_test_split(
    iris_X, iris_y, test_size=0.2, random_state=42, stratify=iris_y
)
```

Sau khi tách, mình sử dụng **StandardScaler** để chuẩn hóa dữ liệu về khoảng [0, 1]. 

```python
scaler_iris = StandardScaler()
X_train_iris_scaled = scaler_iris.fit_transform(X_train_iris)
X_test_iris_scaled = scaler_iris.transform(X_test_iris)
```

Hàm `fit_transform()` sẽ học tham số và biến đổi dữ liệu, tức với trường hợp của Scaler thì sẽ tính toán mean và std trên dữ liệu train sau đó áp dụng để chuẩn hóa cho cả tập train. Nhưng với tập test mình sẽ không tính toán lại mean và std vì giá trị sẽ khác với giá trị tập train - tập tri thức mà mô hình đã học - mà sẽ sử dụng luôn mean và std của tập train để chuẩn hóa `transform()`, từ đó đảm bảo khớp với miền giá trị mà mô hình đã học.

### 4. Modelling

Sau khi đã chuẩn bị xong mô hình, chúng ta mới bắt đầu xây dựng mô hình và cấu hình các tham số phù hợp trước khi đưa dữ liệu vào.

```python
dt_classifier = DecisionTreeClassifier(max_depth=5, min_samples_split=10, random_state=42)
```

Dòng code trên sử dụng tham số `max_depth` để quy định độ sâu tối đa mà cây có thể tách, từ đó tránh Overfitting. Tham số `min_samples_split` chỉ định mỗi node phải có ít nhất 10 samples mới được phép tiếp tục phân chia các node con. 

Sau khi khởi tạo mô hình, chúng ta tiến hành huấn luyện mô hình với hàm `fit()`, hàm này giúp một estimator học quy luật phân loại trên tập dữ liệu, đồng thời estimator cũng không phải dùng để biến đổi dữ liệu nên ta không sử dụng `fit_transform()`.

```python
dt_classifier.fit(X_train_iris_scaled, y_train_iris)
```

Sau khi đã xây dựng cây xong, ta tiến hành dự đoán và đánh giá trên tập test:

```python
y_pred_iris = dt_classifier.predict(X_test_iris_scaled)

accuracy = accuracy_score(y_test_iris, y_pred_iris)
print(f"Độ chính xác: {accuracy:.4f}")
```

Ta cũng có thể trực quan cây đã được phân tách như thế nào bằng cách sử dụng hàm `plot_tree()` trong sklearn:

```python
from sklearn.tree import plot_tree

# visualization
plot_tree(dt_classifier, feature_names=["Sepal_Length", "Sepal_Width", "Petal_Length", "Petal_Width"])
```

Trên đây là bài thực hành xây dựng Decision Tree cho bài toán phân loại. Bạn hãy dựa trên đó và luyện tập xây dựng cây quyết định cho bài toán dự đoán giá nhà thử nhé.