# Lời giải bài tập cổng XOR bằng mạng MLP mẫu

import numpy as np

# Đầu vào và nhãn của cổng XOR
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

# Chương trình huấn luyện ngắn gọn
print("Dữ liệu XOR mẫu:")
for i in range(len(X)):
    print(f"X: {X[i]} -> y: {y[i]}")
