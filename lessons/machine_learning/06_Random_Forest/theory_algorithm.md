# Thuật toán Random Forest

Random Forest tạo ra sự đa dạng giữa các cây nhờ **hai nguồn ngẫu nhiên**: ngẫu nhiên theo dòng (dữ liệu) và ngẫu nhiên theo cột (đặc trưng).

### 1. Quy trình huấn luyện (Training)

Giả sử tập dữ liệu gốc $D$ có $N$ mẫu và $M$ đặc trưng. Để xây dựng một khu rừng gồm $B$ cây quyết định:

1. **Bước 1 - Tạo tập dữ liệu con (Bootstrap Sampling):**
   Với mỗi cây thứ $b \in \{1, \dots, B\}$, rút ngẫu nhiên **có hoàn lại** $N$ mẫu từ tập $D$ để tạo thành tập huấn luyện riêng $D_b$.
2. **Bước 2 - Xây dựng từng cây với Feature Randomness:**
   Khi phát triển cây trên $D_b$, tại mỗi nút cần phân tách, thay vì xét toàn bộ $M$ đặc trưng, thuật toán chỉ chọn ngẫu nhiên $m$ đặc trưng ($m < M$) để tìm điểm chia tốt nhất (dựa trên Gini Impurity hoặc Entropy).
   - Với bài toán **Phân loại**: thường chọn $m \approx \sqrt{M}$.
   - Với bài toán **Hồi quy**: thường chọn $m \approx \frac{M}{3}$.
3. **Bước 3 - Lặp lại:**
   Thực hiện song song để thu được $B$ cây quyết định độc lập nhau. Các cây trong Random Forest thường được để phát triển sâu hết mức (ít cắt tỉa) vì phương sai cao của từng cây sẽ được triệt tiêu khi gộp lại.

> **Tại sao cần Feature Randomness?**
> Nếu có một đặc trưng quá mạnh, mọi cây dù lấy mẫu Bootstrap khác nhau vẫn sẽ chọn đặc trưng đó làm Root Node, khiến các cây giống hệt nhau. Việc giới hạn số đặc trưng ở mỗi bước chia giúp các cây **khác biệt thực sự (decorrelated)**, từ đó giảm Overfitting hiệu quả hơn.

---

### 2. Quy trình dự đoán (Inference)

Khi có một điểm dữ liệu mới $x$ đi vào khu rừng gồm $B$ cây, cả $B$ cây đều đưa ra dự đoán $h_b(x)$ rồi tổng hợp:

- **Bài toán Phân loại (Classification):** Dùng **Majority Voting** (Bỏ phiếu đa số — lớp nào được nhiều cây chọn nhất sẽ thắng):
  $$\hat{y} = \operatorname{mode}\{h_1(x), h_2(x), \dots, h_B(x)\}$$

- **Bài toán Hồi quy (Regression):** Lấy **trung bình cộng** kết quả của tất cả các cây:
  $$\hat{y} = \frac{1}{B} \sum_{b=1}^{B} h_b(x)$$

---

### 3. Ưu và nhược điểm tóm tắt

| Ưu điểm | Nhược điểm |
|---|---|
| Giảm mạnh Overfitting so với Decision Tree đơn lẻ. | Tốn nhiều bộ nhớ và thời gian dự đoán hơn khi số lượng cây $B$ lớn. |
| Hoạt động tốt trên dữ liệu nhiều chiều, ít cần chuẩn hóa (scaling). | Khó giải thích trực quan hơn so với nhìn 1 cây Decision Tree duy nhất. |
| Đo lường được mức độ quan trọng của từng đặc trưng (Feature Importance). | Không thể ngoại suy (extrapolate) ngoài dải giá trị của tập huấn luyện trong bài toán hồi quy. |
