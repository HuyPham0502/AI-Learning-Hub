# Thuật toán Linear Regression

### 1. Phương trình dự đoán (Forward Pass)

Với dữ liệu đầu vào có $n$ đặc trưng $x_1, x_2, \dots, x_n$, mô hình tính tổng có trọng số cộng thêm bias:

$$\hat{y} = w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b$$

Viết gọn dưới dạng vector (để tính toán nhanh trên ma trận bằng NumPy/PyTorch):

$$\hat{y} = \mathbf{w}^T \mathbf{x} + b$$

Trong đó $\mathbf{w}$ là vector trọng số và $b$ là bias.

---

### 2. Hàm mất mát (Loss Function) - MSE

Làm sao biết đường thẳng hiện tại đang dự đoán **tốt hay tệ**? Ta cần đo tổng sai số giữa $\hat{y}$ (dự đoán) và $y$ (thực tế).

Phổ biến nhất là **MSE (Mean Squared Error - Sai số bình phương trung bình)**:

$$\mathcal{L}(\mathbf{w}, b) = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2$$

> **Tại sao lại bình phương sai số?**
> 1. Để sai số âm và dương không triệt tiêu lẫn nhau.
> 2. Phạt nặng hơn những điểm có sai số lớn (outlier).
> 3. Hàm bình phương trơn và khả vi (lấy đạo hàm dễ dàng).

*(Lưu ý: Khi viết công thức tính đạo hàm, người ta hay nhân thêm $\frac{1}{2}$ ở phía trước để khi đạo hàm số $2$ rơi xuống sẽ triệt tiêu cho gọn.)*

---

### 3. Tối ưu hóa bằng Gradient Descent

Mục tiêu của quá trình huấn luyện là tìm $\mathbf{w}$ và $b$ sao cho hàm mất mát $\mathcal{L}$ đạt giá trị nhỏ nhất.

**Gradient Descent (Hạ dốc theo đạo hàm)** hoạt động giống như việc bạn bịt mắt đi xuống thung lũng: cứ bước ngược chiều dốc lên của hàm mất mát:

1. Khởi tạo $\mathbf{w}, b$ ngẫu nhiên.
2. Tính giá trị dự đoán $\hat{y}$ và hàm mất mát $\mathcal{L}$.
3. Tính đạo hàm (Gradient) của $\mathcal{L}$ theo $\mathbf{w}$ và $b$:
   $$\frac{\partial \mathcal{L}}{\partial \mathbf{w}} = -\frac{2}{N} \sum_{i=1}^{N} x_i (y_i - \hat{y}_i), \quad \frac{\partial \mathcal{L}}{\partial b} = -\frac{2}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)$$
4. Cập nhật tham số với **tốc độ học (Learning Rate $\eta$)**:
   $$\mathbf{w} \leftarrow \mathbf{w} - \eta \frac{\partial \mathcal{L}}{\partial \mathbf{w}}$$
   $$b \leftarrow b - \eta \frac{\partial \mathcal{L}}{\partial b}$$
5. Lặp lại bước 2–4 cho đến khi $\mathcal{L}$ hội tụ hoặc hết số vòng lặp (epochs).

> **Lưu ý về Learning Rate ($\eta$):** Nếu $\eta$ quá nhỏ, mô hình học rất chậm. Nếu $\eta$ quá lớn, bước nhảy có thể vọt qua đáy thung lũng khiến hàm mất mát không hội tụ.
