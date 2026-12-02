# Logistic Regression là gì?

Nghe tên có chữ **Regression (Hồi quy)** nhưng thực chất **Logistic Regression** lại là thuật toán dùng cho bài toán **Phân loại (Classification)**, phổ biến nhất là phân loại nhị phân (0 hoặc 1, Đậu hoặc Rớt, Spam hoặc Không Spam).

### Tại sao không dùng Linear Regression để phân loại?

Giả sử ta muốn dự đoán một email có phải Spam ($1$) hay Không ($0$). Nếu dùng Linear Regression:
- Đầu ra $\hat{y}$ có thể chạy từ $-\infty$ đến $+\infty$ (ví dụ ra $2.7$ hay $-1.5$), rất khó diễn giải thành xác suất.
- Rất nhạy cảm với **Outlier (điểm nhiễu)**: chỉ cần một vài điểm dữ liệu nằm quá xa sẽ kéo lệch toàn bộ đường thẳng, làm sai lệch ngưỡng phân loại.

Để giải quyết, **Logistic Regression** lấy kết quả tuyến tính $z = \mathbf{w}^T\mathbf{x} + b$ cho đi qua một hàm nén gọi là **hàm Sigmoid**, ép đầu ra luôn nằm trong khoảng $(0, 1)$ để biểu diễn **xác suất**.

![Kiến trúc và hàm Sigmoid trong Logistic Regression](./assets/Logistic_Regression.png)

### Góc nhìn từ Deep Learning

Logistic Regression tương đương với **một nơ-ron đơn lẻ có hàm kích hoạt Sigmoid** ở lớp đầu ra. Đây cũng chính là khối xây dựng cơ bản nhất cho các bài toán phân loại nhị phân trong mạng nơ-ron sâu.

### Một số thuật ngữ cần nhớ

| Thuật ngữ | Ý nghĩa ngắn gọn |
|---|---|
| **Sigmoid Function** | Hàm chữ S giúp nén mọi số thực vào khoảng $(0, 1)$. |
| **Decision Boundary** | Ranh giới quyết định (mặc định là $\hat{y} = 0.5$, tương ứng $z = 0$) để chia dữ liệu thành 2 lớp. |
| **Binary Cross-Entropy** | Hàm mất mát chuyên dùng cho bài toán phân loại nhị phân. |
| **Logit ($z$)** | Giá trị tuyến tính thô $z = \mathbf{w}^T\mathbf{x} + b$ trước khi đi qua hàm Sigmoid. |
