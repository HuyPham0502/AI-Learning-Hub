# Random Forest là gì?

Ở bài trước, chúng ta đã biết **Decision Tree** rất dễ hiểu và trực quan. Tuy nhiên, một cây quyết định đơn lẻ có nhược điểm lớn là **rất dễ bị Overfitting (học vẹt)** — chỉ cần thay đổi một chút dữ liệu huấn luyện là cấu trúc cây có thể thay đổi hoàn toàn.

Để khắc phục, **Random Forest (Rừng ngẫu nhiên)** ra đời với triết lý: *"Một cây thì dễ đoán sai, nhưng hỏi ý kiến của cả một khu rừng gồm nhiều cây độc lập rồi lấy số đông thì kết quả sẽ ổn định hơn rất nhiều."*

![Cơ chế hoạt động của Random Forest](./assets/Random_Forest.png)

### Bản chất của Random Forest

Random Forest thuộc nhóm **Ensemble Learning (Học kết hợp)** theo phương pháp **Bagging (Bootstrap Aggregating)**. Thay vì huấn luyện một mô hình duy nhất, nó tạo ra hàng trăm cây quyết định khác nhau, chạy **song song và độc lập**, rồi tổng hợp kết quả lại.

### Một số thuật ngữ cần nhớ

| Thuật ngữ | Ý nghĩa ngắn gọn |
|---|---|
| **Ensemble Learning** | Kỹ thuật kết hợp nhiều mô hình yếu/độc lập để tạo thành một mô hình mạnh hơn. |
| **Bagging** | Huấn luyện nhiều mô hình song song trên các tập dữ liệu con được lấy mẫu ngẫu nhiên. |
| **Bootstrap Sampling** | Lấy mẫu ngẫu nhiên **có hoàn lại** (một điểm dữ liệu có thể xuất hiện nhiều lần trong cùng một tập con). |
| **Feature Randomness** | Tại mỗi bước chia nhánh, cây chỉ được xét một tập con ngẫu nhiên các đặc trưng thay vì tất cả. |
| **Out-of-Bag (OOB)** | Khoảng ~36.8% dữ liệu không được chọn vào mẫu Bootstrap của một cây, có thể tận dụng làm tập kiểm thử luôn. |
