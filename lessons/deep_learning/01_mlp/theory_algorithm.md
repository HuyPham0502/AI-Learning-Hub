# Thuật toán Mạng Nơ-ron MLP

Đây là nội dung giải thích thuật toán mẫu cho MLP.

## 1. Hàm kích hoạt Sigmoid
Công thức toán học dưới dạng LaTeX:

$$a = \sigma(z) = \frac{1}{1 + e^{-z}}$$

## 2. Công thức Forward Propagation
Giá trị đầu vào và đầu ra lớp ẩn:

$$z^{[1]} = W^{[1]} x + b^{[1]}$$
$$a^{[1]} = g(z^{[1]})$$
