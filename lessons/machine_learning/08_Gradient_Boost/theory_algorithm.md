# Thuật toán Gradient Boosting

Để dễ hình dung, ta xét bài toán **Hồi quy (Regression)** với hàm mất mát **MSE**: $\mathcal{L}(y, \hat{y}) = \frac{1}{2}(y - \hat{y})^2$.

*(Lý do đặt tên "Gradient" Boosting: khi lấy đạo hàm âm của hàm mất mát này theo $\hat{y}$, ta thu được $-\frac{\partial \mathcal{L}}{\partial \hat{y}} = y - \hat{y}$, chính xác là **phần dư (Residual)**!)*

---

### 1. Các bước thuật toán (Hồi quy)

Giả sử có tập dữ liệu $\{(x_i, y_i)\}_{i=1}^N$ và muốn xây dựng tuần tự $M$ cây quyết định:

1. **Bước 1 — Khởi tạo dự đoán ban đầu $F_0(x)$:**
   Với MSE, giá trị hằng số tốt nhất ban đầu chính là trung bình cộng của toàn bộ nhãn $y$:
   $$F_0(x) = \bar{y} = \frac{1}{N}\sum_{i=1}^N y_i$$

2. **Bước 2 — Lặp qua $m = 1, 2, \dots, M$ cây:**
   - **Tính phần dư (Pseudo-residual)** cho từng mẫu $i$:
     $$r_{im} = y_i - F_{m-1}(x_i)$$
     *(Phần dư cho biết mô hình hiện tại đang đoán thiếu hay thừa bao nhiêu so với thực tế.)*
   - **Huấn luyện cây quyết định $h_m(x)$:**
     Thay vì học nhãn gốc $y_i$, cây thứ $m$ học cách dự đoán **phần dư $r_{im}$** từ đầu vào $x_i$.
   - **Cập nhật mô hình tổng hợp** với **Learning Rate $\eta \in (0, 1]$**:
     $$F_m(x) = F_{m-1}(x) + \eta \cdot h_m(x)$$

3. **Bước 3 — Kết quả cuối cùng:**
   $$F_M(x) = F_0(x) + \eta \sum_{m=1}^{M} h_m(x)$$

---

### 2. Ví dụ trực giác nhanh

Giả sử giá nhà thực tế là **10 tỷ**:
- $F_0(x)$ đoán trung bình là **6 tỷ** $\rightarrow$ Phần dư còn thiếu $r_1 = 10 - 6 = \mathbf{4}$ tỷ.
- Cây 1 học phần dư và đoán được $h_1(x) = 3.5$. Với $\eta = 0.1$, ta cộng thêm $0.1 \times 3.5 = 0.35$ $\rightarrow$ Dự đoán mới $F_1(x) = \mathbf{6.35}$ tỷ.
- Phần dư lúc này giảm xuống còn $10 - 6.35 = 3.65$ tỷ, và Cây 2 tiếp tục học phần dư mới này!

> **Tại sao phải nhân với Learning Rate $\eta$ nhỏ (ví dụ 0.1)?**
> Nếu cộng thẳng $100\%$ phần dư ở mỗi bước ($\eta = 1$), mô hình rất dễ **Overfitting (học vẹt)** vào nhiễu của tập huấn luyện. Nhân thêm $\eta$ nhỏ (Shrinkage) giúp mô hình tiến từng bước nhỏ đến kết quả tối ưu và tổng quát hóa tốt hơn.

---

### 3. Mở rộng cho bài toán Phân loại & Các biến thể nổi tiếng

- **Với Phân loại (Classification):** Thuật toán vẫn giữ nguyên 3 bước trên, chỉ khác ở chỗ mô hình dự đoán giá trị **Log-odds** (trước hàm Sigmoid/Softmax) và dùng hàm mất mát **Log Loss (Cross-Entropy)** để tính Pseudo-residual.
- **Các biến thể nâng cấp phổ biến:** Từ nền tảng Gradient Boosting, cộng đồng ML đã phát triển các thư viện tối ưu hóa tốc độ và độ chính xác rất mạnh như **XGBoost**, **LightGBM**, và **CatBoost**.

### 4. Ưu và nhược điểm

| Ưu điểm | Nhược điểm |
|---|---|
| Độ chính xác rất cao trên dữ liệu dạng bảng (Tabular Data). | Huấn luyện **tuần tự** nên khó song song hóa giữa các cây như Random Forest. |
| Linh hoạt với nhiều hàm mất mát khác nhau. | Dễ bị Overfitting nếu không tinh chỉnh kỹ `learning_rate`, `n_estimators` và `max_depth`. |
