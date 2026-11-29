# Thuật toán Hồi quy Tuyến tính

Đây là nội dung giải thích thuật toán mẫu cho hồi quy tuyến tính.

## 1. Phương trình mô hình
Mô hình toán học dưới dạng LaTeX:

$$\hat{y} = w x + b$$

## 2. Hàm mất mát MSE (Mean Squared Error)
Được tính bằng công thức:

$$\mathcal{L}(w, b) = \frac{1}{2m} \sum_{i=1}^{m} (\hat{y}^{(i)} - y^{(i)})^2$$
