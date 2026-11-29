# Chương trình Mạng MLP mẫu

Dưới đây là phần mã nguồn ví dụ minh họa cách khởi tạo các tham số trong mạng nơ-ron lan truyền xuôi Multi-Layer Perceptron (MLP) sử dụng NumPy.

## Khởi tạo tham số MLP

```python
import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Khởi tạo ma trận ngẫu nhiên làm ví dụ
W = np.random.randn(2, 3)
print("Ma trận trọng số ngẫu nhiên W:")
print(W)
```
