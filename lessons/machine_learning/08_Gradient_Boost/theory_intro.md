# Gradient Boosting là gì?

Ở bài trước, ta đã biết **AdaBoost** sửa lỗi của các cây trước bằng cách **tăng trọng số (Sample Weight)** cho những mẫu bị đoán sai.

**Gradient Boosting** cũng thuộc nhóm **Boosting** (huấn luyện tuần tự để cây sau sửa lỗi cho cây trước), nhưng tiếp cận theo một cách thông minh và tổng quát hơn: thay vì thay đổi trọng số mẫu, mỗi cây mới sẽ **học trực tiếp phần sai số còn sót lại (Residual)** của các cây trước đó!

![Cơ chế hoạt động của Gradient Boosting](./assets/Gradient_Boost.png)

### So sánh nhanh AdaBoost vs Gradient Boosting

| Tiêu chí | AdaBoost | Gradient Boosting |
|---|---|---|
| **Cách sửa lỗi** | Tăng trọng số cho mẫu bị đoán sai | Huấn luyện cây mới để dự đoán phần dư (Residual / Negative Gradient) |
| **Cây cơ sở (Weak Learner)** | Thường là **Stump** (độ sâu = 1) | Cây nông hơn cây thường (thường `max_depth` từ 3 đến 8) |
| **Trọng số đóng góp** | Mỗi cây có trọng số $\alpha_t$ riêng | Dùng chung hệ số **Learning Rate ($\eta$)** để kiểm soát bước học |
| **Hàm mất mát** | Cố định theo cơ chế mũ | Linh hoạt: dùng được mọi hàm mất mát khả vi (MSE, Log Loss, MAE,...) |

### Một số thuật ngữ cần nhớ

| Thuật ngữ | Ý nghĩa ngắn gọn |
|---|---|
| **Residual (Phần dư)** | Độ lệch giữa giá trị thực tế và giá trị dự đoán hiện tại ($y - \hat{y}$). |
| **Pseudo-residual** | Đạo hàm âm của hàm mất mát ($-\frac{\partial \mathcal{L}}{\partial \hat{y}}$) — tổng quát hóa của phần dư cho mọi hàm loss. |
| **Learning Rate ($\eta$)** | Tốc độ học (thường nhỏ, ví dụ `0.1`), giúp mô hình học từng bước chậm mà chắc, tránh Overfitting. |
| **Shrinkage** | Kỹ thuật nhân thêm Learning Rate $\eta$ vào đóng góp của mỗi cây mới. |
