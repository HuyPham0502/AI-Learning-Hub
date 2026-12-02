# Thuật toán AdaBoost

### Giới thiệu AdaBoost

AdaBoost (Adaptive Boosting) là thuật toán Ensemble Learning thuộc nhóm Boosting, kết hợp nhiều weak learners theo phương pháp tuần tự để xây dựng một strong learner.

Trong quá trình huấn luyện, AdaBoost thực hiện hai cơ chế chính:

- **Learner Weight:** Gán trọng số cho từng weak learner dựa trên khả năng phân loại của nó. Weak learner có weighted error càng thấp thì đóng góp vào quyết định cuối cùng càng lớn.
- **Sample Weight:** Điều chỉnh trọng số của các samples sau mỗi vòng lặp, tăng mức độ ưu tiên đối với những samples bị phân loại sai để các weak learners tiếp theo tập trung xử lý chúng.

### Thuật toán

Để hiểu cơ chế hoạt động của AdaBoost, chúng ta cần làm quen với một số công thức quan trọng.

**1. Gini Impurity**

Nếu sử dụng Decision Tree làm weak learner, Gini Impurity có thể được sử dụng làm tiêu chí đánh giá độ hỗn tạp tại mỗi node:

$$
Gini(D) = 1 - \sum_{i=1}^{n}p_i^2
$$

Trong đó, $p_i$ là tỷ lệ samples thuộc class thứ $i$ trong tập dữ liệu tại node đang xét.

**2. Amount of Say (Learner Weight)**

Sau khi huấn luyện một weak learner, AdaBoost tính toán trọng số đóng góp của learner đó vào quyết định cuối cùng dựa trên weighted error:

$$
\alpha_t = \frac{1}{2}\ln\left(\frac{1-\epsilon_t}{\epsilon_t}\right)
$$

Trong đó:
- $\alpha_t$: Trọng số đóng góp của weak learner thứ $t$.
- $\epsilon_t$: Weighted error rate của weak learner thứ $t$.

Weighted error càng thấp thì $\alpha_t$ càng lớn, đồng nghĩa với việc weak learner có tiếng nói lớn hơn trong quyết định cuối cùng.

**3. Sample Weight Update**

$$
w_i^{(t+1)}
=
\frac{w_i^{(t)}\exp(-\alpha_t y_i h_t(x_i))}
{Z_t}
$$

Công thức này thể hiện cơ chế điều chỉnh trọng số samples sau mỗi vòng lặp. Samples bị phân loại sai sẽ được tăng trọng số tương đối, trong khi samples được phân loại đúng sẽ giảm trọng số tương đối. $Z_t$ là hệ số chuẩn hóa.

**4. Final Prediction**

$$
H(x) = \operatorname{sign}
\left(\sum_{t=1}^{T}\alpha_t h_t(x)\right)
$$

Đây là cơ chế weighted voting, trong đó mỗi weak learner đóng góp vào kết quả cuối cùng theo trọng số $\alpha_t$.

**5. Thuật toán**

Bây giờ chúng ta đã có đủ công thức rồi, chúng ta sẽ ghép lại để thành một thuật toán AdaBoost như sau:

1. Khởi tạo trọng số ban đầu $w_i = \frac{1}{n}$, với n là số sample trong tập dữ liệu.

2. Cho m=1 dến M, ta lặp lại các bước sau:

    - Đưa một classifier $C_m(x)$ vào dữ liệu huấn luyện, dùng trọng số $w_i$.
    - Tính weighted error của cây mới: $$err_m = \frac{\sum^n_{i=1}w_iI(c_i \neq C_m(x_i))}{\sum^n_{i=1}w_i}$$, trong đó c_i là nhãn, còn $C_m(x_i)$ là giá trị dự đoán. Hàm $I$ sẽ trả về 1 nếu dự đoán sai, 0 nếu dự đoán đúng.

    - Tính Amount of say: $\alpha_m = \frac{1}{2} \ln \frac{1 - err_m}{err_m}$
    - Cập nhật trọng số với i = 1, ..., N: $w_i \leftarrow w_i * exp(\alpha_m * I(c_i \neq C_m(x_i)))$
    - Chuẩn hóa lại $w_i$ bằng cách chia cho tổng của các trọng số sau cập nhật. 
3. Trả về kết quả: $$C(x) = \argmax_k \sum_{m=1}^M \alpha_m * I(C_m(x))$$