# Thuật toán KNN

Thuật toán KNN được ứng dụng cho cả 2 loại tác vụ là **Phân loại (Classification)** và **Hồi quy (Regression)**.

Cụ thể quy trình hoạt động của KNN như sau:

- Bước 1: Tính khoảng cách Euclid từ điểm dữ liệu đến tất cả các điểm dữ liệu đã biết.
- Bước 2: Chọn k điểm gần điểm dữ liệu nhất.
- Bước 3: Gắn nhãn tương ứng cho điểm dữ liệu theo phần lớn các điểm gần nhất.

Bởi vì thuật toán này chỉ hoạt động một luồng nên còn được gọi là phương pháp lazy-learning, không cần bất kỳ bước nào để tối ưu trọng số.