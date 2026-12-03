# Đại số Tuyến tính & Toán học cho ML/DL

Trong Machine Learning và Deep Learning, máy tính không hiểu chữ viết, hình ảnh hay bảng biểu theo cách con người nhìn thấy — mọi thứ đều được chuyển thành **con số** và xử lý thông qua **Đại số Tuyến tính (Linear Algebra)** cùng **Giải tích & Tối ưu hóa (Calculus & Optimization)**.

- **Đại số Tuyến tính** giúp biểu diễn dữ liệu và thực hiện tính toán hàng loạt cực nhanh (nhờ phép nhân ma trận trên CPU/GPU).
- **Giải tích & Tối ưu hóa** giúp mô hình "học" bằng cách đo độ dốc sai số và cập nhật trọng số.

![Cấu trúc Dữ liệu Toán học trong ML & DL](./assets/Linear_Algebra.png)

### 1. Các đối tượng dữ liệu cơ bản

| Đối tượng | Số chiều (Rank) | Ví dụ trong ML / DL |
|---|---|---|
| **Scalar (Vô hướng)** | 0D (1 số thực đơn lẻ) | Learning rate $\eta = 0.01$, giá trị hàm mất mát $\mathcal{L} = 0.25$ |
| **Vector** | 1D (mảng 1 chiều) | Đặc trưng của 1 ngôi nhà: $\mathbf{x} = [120, 3, 2]^T$ (diện tích, phòng ngủ, tầng) |
| **Matrix (Ma trận)** | 2D (bảng số $m \times n$) | Tập dữ liệu $N$ mẫu $\times$ $M$ đặc trưng, hoặc ma trận trọng số $W$ của 1 lớp Neural Net |
| **Tensor** | 3D trở lên | 1 bức ảnh màu RGB $(H \times W \times 3)$, hoặc 1 batch ảnh $(B \times H \times W \times 3)$ |

### 2. Trực quan hình học ngắn gọn

- **Vector** giống như một mũi tên xuất phát từ gốc tọa độ, có **hướng** và **độ dài**. Hai vector chỉ cùng hướng nghĩa là hai điểm dữ liệu có đặc trưng tương đồng nhau.
- **Ma trận (Matrix)** có thể hiểu là một **phép biến đổi tuyến tính (Linear Transformation)**: khi nhân ma trận $W$ với vector $\mathbf{x}$, ta đang xoay, co giãn hoặc chiếu vector $\mathbf{x}$ sang một không gian mới (đây chính là điều mỗi lớp trong mạng Neural Network thực hiện!).
