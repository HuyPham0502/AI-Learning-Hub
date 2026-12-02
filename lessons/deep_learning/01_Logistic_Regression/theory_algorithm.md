# Thuật toán Logistic Regression

### 1. Hàm kích hoạt Sigmoid

Mô hình gồm 2 bước tính toán xuôi (Forward Pass):

- **Bước 1 (Tuyến tính):** $z = \mathbf{w}^T \mathbf{x} + b$
- **Bước 2 (Phi tuyến - Sigmoid):**

$$\hat{y} = \sigma(z) = \frac{1}{1 + e^{-z}}$$

**Tính chất của hàm Sigmoid:**
- Khi $z \to +\infty$, $\sigma(z) \to 1$.
- Khi $z \to -\infty$, $\sigma(z) \to 0$.
- Tại $z = 0$, $\sigma(0) = 0.5$.

Nhờ đó, $\hat{y}$ được hiểu là **xác suất để mẫu dữ liệu thuộc lớp 1**: $\hat{y} = P(y = 1 \mid \mathbf{x})$. Khi dự đoán nhãn cuối cùng, ta thường chọn ngưỡng $0.5$: nếu $\hat{y} \ge 0.5$ thì gán lớp $1$, ngược lại gán lớp $0$.

---

### 2. Hàm mất mát Binary Cross-Entropy (Log Loss)

Trong Logistic Regression, ta **không dùng MSE** vì hàm Sigmoid kết hợp với MSE sẽ tạo ra hàm mất mát không lồi (non-convex), có nhiều cực tiểu địa phương khiến Gradient Descent dễ bị kẹt.

Thay vào đó, ta dùng **Binary Cross-Entropy (BCE)**:

$$\mathcal{L}(\mathbf{w}, b) = -\frac{1}{N} \sum_{i=1}^{N} \Big[ y_i \log(\hat{y}_i) + (1 - y_i) \log(1 - \hat{y}_i) \Big]$$

**Ý nghĩa trực giác:**
- Khi nhãn thật $y_i = 1$: công thức chỉ còn $-\log(\hat{y}_i)$. Nếu mô hình đoán $\hat{y}_i \approx 1$, loss $\approx 0$. Nếu đoán sai $\hat{y}_i \approx 0$, $-\log(0) \to +\infty$ (phạt cực nặng).
- Khi nhãn thật $y_i = 0$: công thức chỉ còn $-\log(1 - \hat{y}_i)$. Đoán càng gần $0$ thì loss càng nhỏ, đoán gần $1$ bị phạt cực nặng.

---

### 3. Cập nhật tham số với Gradient Descent

Dù hàm Sigmoid và Binary Cross-Entropy trông phức tạp, khi lấy đạo hàm kết hợp lại chúng triệt tiêu nhau rất đẹp:

$$\frac{\partial \mathcal{L}}{\partial \mathbf{w}} = \frac{1}{N} \sum_{i=1}^{N} (\hat{y}_i - y_i) \mathbf{x}_i$$

$$\frac{\partial \mathcal{L}}{\partial b} = \frac{1}{N} \sum_{i=1}^{N} (\hat{y}_i - y_i)$$

Quy tắc cập nhật tham số tương tự Linear Regression:

$$\mathbf{w} \leftarrow \mathbf{w} - \eta \frac{\partial \mathcal{L}}{\partial \mathbf{w}}, \quad b \leftarrow b - \eta \frac{\partial \mathcal{L}}{\partial b}$$

> **Tóm lại:** Logistic Regression chỉ khác Linear Regression ở 2 điểm: thêm hàm **Sigmoid** ở đầu ra và thay **MSE** bằng **Binary Cross-Entropy**.
