# Lời giải bài tập Hồi quy Tuyến tính mẫu

import numpy as np
from sklearn.linear_model import LinearRegression

# Khai báo dữ liệu quảng cáo (X) và doanh thu (y)
X = np.array([[10], [20], [30], [40], [50]])
y = np.array([15, 25, 35, 45, 55])

# Khởi tạo và huấn luyện mô hình
model = LinearRegression()
model.fit(X, y)

# Dự đoán doanh thu khi quảng cáo là 60
print(f"Dự đoán doanh thu ở chi phí 60: {model.predict([[60]])[0]}")
