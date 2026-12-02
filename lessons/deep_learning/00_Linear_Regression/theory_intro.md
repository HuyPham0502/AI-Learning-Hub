# Linear Regression là gì?

Hãy bắt đầu bằng một bài toán quen thuộc: **Dự đoán giá nhà** dựa vào diện tích, số phòng ngủ, khoảng cách đến trung tâm,... Giá nhà là một con số liên tục (ví dụ: 2.5 tỷ, 3.1 tỷ), không phải nhãn phân loại. Đây chính là bài toán **Hồi quy (Regression)**.

**Linear Regression (Hồi quy tuyến tính)** là mô hình đơn giản và nền tảng nhất trong Machine Learning lẫn Deep Learning. Ý tưởng cốt lõi của nó là tìm ra một **đường thẳng** (hoặc siêu phẳng nếu có nhiều đặc trưng) khớp nhất với tập dữ liệu để dự đoán giá trị đầu ra.

![Kiến trúc và trực quan Linear Regression](./assets/Linear_Regression.png)

### Góc nhìn từ Deep Learning

Trong Deep Learning, Linear Regression thực chất chính là **một nơ-ron đơn lẻ (Single Neuron)** không có hàm kích hoạt phi tuyến (hoặc dùng hàm kích hoạt đồng nhất $f(z) = z$). Việc nắm vững Linear Regression giúp bạn hiểu rõ cách một mạng nơ-ron học trọng số thông qua hàm mất mát (Loss Function) và Gradient Descent.

### Một số thuật ngữ cần nhớ

| Thuật ngữ | Ý nghĩa ngắn gọn |
|---|---|
| **Feature ($x$)** | Đặc trưng đầu vào (ví dụ: diện tích nhà). |
| **Weight ($w$)** | Trọng số thể hiện mức độ ảnh hưởng của mỗi đặc trưng lên kết quả. |
| **Bias ($b$)** | Hệ số tự do (độ lệch), giúp đường thẳng dịch chuyển linh hoạt không bị ép đi qua gốc tọa độ. |
| **Target ($y$)** | Giá trị thực tế cần dự đoán. |
| **Prediction ($\hat{y}$)** | Giá trị do mô hình dự đoán ra. |
| **Residual (Sai số)** | Độ chênh lệch giữa giá trị thực tế và giá trị dự đoán ($y - \hat{y}$). |
