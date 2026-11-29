# Thuật toán KMeans

Cụ thể KMeans hoạt động theo các bước sau:

- Bước 1: Khởi tạo k centroids.
- Bước 2: Tính khoảng cách từ các điểm dữ liệu đến k tâm sử dụng Euclidean distance: $d(x, c) = \sqrt{||x - c||^2}$, Trong đó $d$ là hàm tính khoảng cách, $c$ là centroid và $x$ là điểm dữ liệu.
- Bước 3: Gán nhãn của tâm cho các điểm gần với tâm nhất.
- Bước 4: Tái tính toán lại centroids bằng cách tính trung bình cộng các điểm trong 1 nhãn.
- Bước 5: Lặp lại bước 2 đến khi hội tụ hoặc hết vòng lặp.

Để minh hoạ cách thuật toán hoạt động cụ thể dưới dạng toán học, chúng ta lấy ví dụ sau:

Có một tập dữ liệu $X = \{x_1, ..., x_n\}$ . Ta muốn chia tập dữ liệu này thành k nhóm, sao cho các điểm dữ liệu gần nhau nhất được gom lại thành một cụm. Ta áp dụng thuật toán KMeans như sau:

- Bước 1: Khởi tạo số centroids k = 3, nghĩa là ta mong muốn sẽ có 3 nhóm dữ liệu có đặc trưng giống nhau nhất được gom lại. Như vậy, ta có các centroids $C = \{c_1, c_2, c_3\}$
- Bước 2: Tính khoảng cách từ các điểm dữ liệu đến điểm centroid sử dụng Euclidean distance như sau: $d(x_i, c_j) = \sqrt{||x_i - c_j||^2}$. Trong đó, $x_i$ là các điểm dữ liệu, $c_j$ là các điểm centroid.
- Bước 3: Gán nhãn của tâm cho các điểm gần với tâm nhất. Nghĩa là, nếu $$d(x_i, c_j) = \min_{k=1}^{K} d(x_i, c_k)$$, thì $x_i$ thuộc nhóm $j$.
- Bước 4: Tái tính toán lại centroids bằng cách tính trung bình cộng các điểm trong 1 nhãn. Nghĩa là, $c_j = \frac{1}{|C_j|} \sum_{x_i \in C_j} x_i$, trong đó $C_j$ là tập các điểm thuộc nhóm $j$.
- Bước 5: Lặp lại bước 2 đến khi hội tụ hoặc hết vòng lặp. Ta có thể dừng lại khi khoảng cách giữa các điểm dữ liệu và tâm không còn thay đổi, hoặc số vòng lặp đạt đến số vòng lặp tối đa.