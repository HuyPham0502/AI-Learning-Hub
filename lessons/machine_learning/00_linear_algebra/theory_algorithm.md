# Kiến thức Toán học Cốt lõi & Nâng cao cho ML/DL

Bài tóm tắt này chia làm 2 phần: **Phần A (Đại số Tuyến tính)** để biểu diễn và tính toán dữ liệu, và **Phần B (Giải tích & Tối ưu hóa)** để huấn luyện mô hình.

---

## Phần A: Đại số Tuyến tính (Linear Algebra)

### 1. Các phép toán trên Vector

- **Tích vô hướng (Dot Product):** Với $\mathbf{u}, \mathbf{v} \in \mathbb{R}^n$:
  $$\mathbf{u} \cdot \mathbf{v} = \sum_{i=1}^{n} u_i v_i = \|\mathbf{u}\| \|\mathbf{v}\| \cos\theta$$
  > **Ý nghĩa:** Là phép tính cốt lõi trong mọi nơ-ron ($\mathbf{w}^T \mathbf{x} + b$). Ngoài ra, chuẩn hóa tích vô hướng ta thu được **Cosine Similarity** ($\cos\theta$) dùng để đo độ tương đồng giữa 2 vector (rất phổ biến trong NLP và Embedding).

- **Chuẩn Vector (Norm - Đo độ dài vector):**
  - **$L_1$ Norm (Manhattan):** $\|\mathbf{x}\|_1 = \sum_{i=1}^n |x_i|$ — dùng trong L1 Regularization (Lasso) để ép nhiều trọng số về 0.
  - **$L_2$ Norm (Euclidean):** $\|\mathbf{x}\|_2 = \sqrt{\sum_{i=1}^n x_i^2}$ — dùng để đo khoảng cách Euclid (KNN, KMeans) và L2 Regularization (Weight Decay) để giữ trọng số nhỏ, tránh Overfitting.

### 2. Các phép toán trên Ma trận

- **Chuyển vị (Transpose - $A^T$):** Đổi hàng thành cột và cột thành hàng. Nếu $A$ có kích thước $(m \times n)$ thì $A^T$ có kích thước $(n \times m)$.
- **Nhân ma trận (Matrix Multiplication):** Chỉ nhân được $A \cdot B$ khi số cột của $A$ bằng số hàng của $B$: $(m \times p) \cdot (p \times n) \rightarrow (m \times n)$.
- **Ma trận đơn vị ($I$):** Ma trận vuông có đường chéo chính bằng $1$, phần còn lại bằng $0$. Nhân với $I$ giữ nguyên ma trận ban đầu ($A \cdot I = A$).
- **Ma trận nghịch đảo ($A^{-1}$) & Định thức ($\det(A)$):** Nếu $A \cdot A^{-1} = I$ thì $A$ khả nghịch. Điều kiện để ma trận vuông khả nghịch là $\det(A) \neq 0$.

### 3. Eigenvalues, Eigenvectors & SVD

- **Eigenvector (Vector riêng) & Eigenvalue (Trị riêng):** Khi nhân ma trận vuông $A$ với vector riêng $\mathbf{v}$, vector không bị đổi hướng mà chỉ bị co giãn theo hệ số $\lambda$ (trị riêng):
  $$A\mathbf{v} = \lambda \mathbf{v}$$
  > **Ứng dụng:** Nền tảng của thuật toán giảm chiều **PCA** (tìm các hướng có phương sai lớn nhất của dữ liệu).
- **SVD (Singular Value Decomposition):** Phân tách một ma trận bất kỳ $A = U \Sigma V^T$. Dùng để nén dữ liệu, khử nhiễu và xây dựng hệ thống gợi ý (Recommendation Systems).

---

## Phần B: Giải tích & Tối ưu hóa Nâng cao cho ML/DL

### 1. Đạo hàm riêng & Vector Gradient ($\nabla f$)

Khi hàm mất mát $\mathcal{L}(w_1, w_2, \dots, w_n)$ phụ thuộc vào nhiều tham số, ta tính **đạo hàm riêng** theo từng biến $\frac{\partial \mathcal{L}}{\partial w_i}$ rồi gom lại thành một vector gọi là **Gradient**:

$$\nabla \mathcal{L} = \left[ \frac{\partial \mathcal{L}}{\partial w_1}, \frac{\partial \mathcal{L}}{\partial w_2}, \dots, \frac{\partial \mathcal{L}}{\partial w_n} \right]^T$$

> **Ý nghĩa:** Vector $\nabla \mathcal{L}$ luôn chỉ theo hướng hàm số **tăng nhanh nhất**. Do đó, thuật toán **Gradient Descent** đi theo hướng ngược lại ($-\nabla \mathcal{L}$) để giảm hàm mất mát nhanh nhất.

### 2. Chain Rule (Quy tắc dây chuyền)

Trong mạng Deep Learning, đầu ra của lớp trước là đầu vào của lớp sau (hàm hợp $y = f(g(x))$). Để biết $x$ ảnh hưởng thế nào đến $y$, ta nhân các đạo hàm từng chặng lại:

$$\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx} \quad (\text{với } u = g(x))$$

> **Ý nghĩa:** Chain Rule chính là trái tim của thuật toán **Backpropagation (Lan truyền ngược)**, giúp tính đạo hàm từ lớp cuối ngược về các lớp đầu để cập nhật toàn bộ trọng số trong mạng sâu.

### 3. Ma trận Jacobian & Hessian

- **Jacobian ($J$):** Ma trận chứa toàn bộ **đạo hàm bậc 1** của một hàm trả về nhiều đầu ra (vector-valued function). Rất hay gặp khi tính đạo hàm qua các lớp như Softmax.
- **Hessian ($H$):** Ma trận vuông chứa toàn bộ **đạo hàm bậc 2** ($\frac{\partial^2 \mathcal{L}}{\partial w_i \partial w_j}$), mô tả **độ cong (curvature)** của hàm mất mát:
  - Giúp phân biệt điểm cực tiểu (đáy thung lũng), cực đại (đỉnh núi) hay **điểm yên ngựa (Saddle Point)** trong không gian nhiều chiều.

### 4. Khai triển Taylor (Taylor Expansion)

Khai triển Taylor giúp **xấp xỉ một hàm số phức tạp** quanh điểm $x_0$ bằng một đa thức đơn giản dựa vào các đạo hàm tại $x_0$:

- **Bậc 1 (Xấp xỉ tuyến tính):** $f(x_0 + \Delta x) \approx f(x_0) + \nabla f(x_0)^T \Delta x$
  > **Tại sao Gradient Descent chọn $\Delta x = -\eta \nabla f(x_0)$?** Vì theo khai triển bậc 1, tích vô hướng $\nabla f^T \Delta x$ đạt giá trị âm lớn nhất (giảm hàm nhiều nhất) khi $\Delta x$ ngược hướng với $\nabla f$!
- **Bậc 2 (Xấp xỉ bậc hai):** $f(x_0 + \Delta x) \approx f(x_0) + \nabla f(x_0)^T \Delta x + \frac{1}{2} \Delta x^T H \Delta x$
  > **Ứng dụng:** Là cơ sở của **phương pháp tối ưu Newton (Newton's Method)** và các bộ tối ưu bậc 2 (L-BFGS), giúp hội tụ nhanh hơn nhờ biết cả độ cong $H$ của bề mặt hàm mất mát.

### 5. Tối ưu lồi (Convexity) & Nhân tử Lagrange

- **Hàm lồi (Convex Function):** Có hình dạng giống cái bát — mọi cực tiểu địa phương đều là **cực tiểu toàn cục** (ví dụ: MSE của Linear Regression, Log Loss của Logistic Regression). Ngược lại, hàm mất mát của Deep Learning thường là **không lồi (Non-convex)**.
- **Nhân tử Lagrange (Lagrange Multipliers):** Kỹ thuật biến bài toán **tối ưu có ràng buộc** (ví dụ: tìm $w$ nhỏ nhất *sao cho* dữ liệu phân tách đúng lề trong **SVM**) thành bài toán không ràng buộc bằng cách đưa ràng buộc vào hàm mục tiêu qua hệ số $\lambda \ge 0$.
