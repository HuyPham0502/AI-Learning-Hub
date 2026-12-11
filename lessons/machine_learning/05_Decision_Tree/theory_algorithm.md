# Thuật toán Decision Tree

### 1. Cấu tạo của Decision Tree

Tương tự với cấu trúc dữ liệu Tree, Decision Tree được cấu tạo gồm 3 thành phần:

- **Root node** (node gốc): Node trên cùng của cây, thường là node bắt đầu của cây.
- **Internal node** (node nội bộ): Node nằm giữa root node và leaf node. Node nội bộ chứa một thuộc tính và một giá trị để kiểm tra điều kiện.
- **Leaf node** (node lá): Node cuối cùng của cây, thường là node chứa kết quả dự đoán.

Cùng là 3 thành phần đó, nhưng Decision Tree chỉ bổ sung thêm vai trò cho mỗi loại node khác nhau:
- **Decision node (node quyết định)**: Node đại diện cho một thuộc tính hoặc một phép so sánh. Node quyết định có hai hoặc nhiều nhánh, mỗi nhánh đại diện cho một giá trị có thể của thuộc tính được so sánh. Ví dụ: node quyết định "Nhiệt độ" có thể có hai nhánh "Dưới 30 độ" và "Từ 30 độ trở lên".

- **Leaf node (node lá)**: Node đại diện cho một kết quả dự đoán. Node lá không có nhánh và là điểm kết thúc của cây. Ví dụ: node lá "Đi xem phim" hoặc "Ở nhà" là kết quả dự đoán của cây.

- **Root node (node gốc)**: Node đại diện cho thuộc tính được sử dụng để phân chia dữ liệu đầu tiên. Node gốc là điểm bắt đầu của cây và là node trên cùng của cây. Ví dụ: node gốc "Nhiệt độ" là node đầu tiên được sử dụng để phân chia dữ liệu.

Bên cạnh đó, Decision Tree vẫn sử dụng max_depth để biểu diễn độ sâu của cây. 

![Cấu tạo của Decision Tree](./assets/Decision_Tree.png)

### 2. Thuật toán phân tách trong cây

Trong nội dung này, chúng ta sẽ tìm hiểu về 2 thuật toán phân tách: GINI và Entropy.

#### 2.1 GINI (Gini Impurity)

Lấy lại ví dụ "Tối nay có nên đi xem phim không?" ở trên, giả sử bạn xét trên tập 10 người, sau khi tách node "Rảnh" và thu được cả 10 người đều "Đi xem phim", 0 người "Không đi" thì node này được gọi là **pure node (node thuần khiết)**. Ngược lại, nếu sau khi tách nhưng thu được 4 người "đi xem phim' và 6 người "không đi" thì node này được xem là **Impurity (không thuần khiết)**. => Nếu node càng không thuần khiết thì càng khó đưa ra quyết định.

Nhưng làm sao để định lượng được Impurity? - Đó là lúc Gini Impurity được giới thiệu. Công thức tính như sau:

$$Gini(D_i) = 1 - \sum_{i=1}^n (p_i)^2$$

Trong đó: 
- $D_i$ là tập dữ liệu sau khi tách theo nhánh $i$.  
- $n$ là số lượng class trong tập dữ liệu. 
- $p_i$ là xác suất xuất hiện của class thứ $i$.

Sau khi có được Gini của 2 nhánh, ta tính Gini của Node cha theo công thức:

$$Gini(D) = \frac{n_1}{n}Gini(D_1) + \frac{n_2}{n}Gini(D_2)$$

Với $D_1$, $D_2$ lần lượt là tập dữ liệu được tách theo 2 nhánh True và False của node cha.


#### 2.2 Entropy

Một hướng nghiên cứu khác đề xuất sử dụng **độ ngạc nhiên** để biểu diễn cho sự mong muốn xuất hiện của một event (biến cố). Giả sử, bạn có một rổ chứa 10 quả bóng, trong đó có 7 quả bóng vàng và chỉ có 3 quả bóng xanh. Vậy, xác xuất để xuất hiện mỗi màu là P(vàng) = 0.7 và P(xanh) = 0.3. Vì quả bóng xanh càng hiếm, nên ta càng mong muốn bóc trúng quả bóng xanh hơn, và nếu quả bóng xanh xuất hiện thì ta sẽ bất ngờ hơn. Cách tính độ ngạc nhiên ban đầu như sau:

Đặt S(x) là hàm tính độ ngạc nhiên của một biến cố. Ta có: $$S(x) = \frac{1}{P(x)}$$. Vậy ta tính được độ ngạc nhiên lần lượt của quả bóng vàng và quả bóng xanh là S(vàng) = 1/0.7 ≈ 1.43 và S(xanh) = 1/0.3 ≈ 3.33.

=> Từ đó ta kết luận được rằng, một biến cố có xác suất xuất hiện càng cao, thì độ ngạc nhiên càng thấp và ngược lại.

Tuy nhiên, lấy một ví dụ khác rằng nếu trong rổ có cả 10 quả bóng đều là vàng. Vậy độ ngạc nhiên của vàng sẽ là bao nhiêu? - Theo cảm tính thì có phải S(vàng) sẽ bằng 0 đúng chứ? Vì P(vàng) = 1 rồi, nhưng nếu áp dụng công thức sẽ nhận ra một vấn đề: $$S(vàng) = \frac{1}{P(vàng)} = \frac{1}{1} = 1$$. Như vậy không hợp lý!!!

Theo tiên đề lý thuyết thông tin của Shannon (1948), 

### 3. Quy trình thuật toán

#### 3.1 Phân loại

Thuật toán Decision Tree hoạt động theo các bước sau:

1. Tính chỉ số (Gini hoặc Information Gain) của từng feature (tính luôn chỉ số của nhãn đầu tiên nếu dùng **Information Gain**). 
2. Lấy thuộc tính có chỉ số thấp nhất làm điều kiện tách cây đầu tiên.
3. Lọc dữ liệu theo thuộc tính đó, sau khi lọc kiểm tra xem còn Impurity Node không.
4. Nếu không còn Impurity Node thì việc tách cây của nhánh đó đã hoàn tất.
5. Lặp lại bước 1 - 3 đến khi thỏa điều kiện bước 4.

Vì quy trình của cả 2 cách đều tương tự nhau nên chúng ta sẽ sử dụng Gini để áp dụng cho bài ví dụ. Giả sử chúng ta có một tập dữ liệu như sau:

| Age | Like English | Like AI | Raise Salary |
|---|---|---|---|
| 23 | 0 | 0 | 0 |
| 25 | 1 | 1 | 0 |
| 27 | 1 | 0 | 1 |
| 29 | 0 | 1 | 1 |
| 29 | 0 | 0 | 0 |

Trong đó ta cần phân loại xem một người có được tăng lương hay không. Để tìm điều kiện tách cây, ta tính Gini của từng thuộc tính như sau:

**Like English:**

1. Ở nhánh True, ta thu được 1 tăng lương và 1 không tăng, tương ứng {1-; 1+}. Ta tính $Gini(D_1) = 1 - \sum_{j=1}^c p^2_j = 1 - (\frac{1}{1 + 1})^2 - (\frac{1}{1 + 1})^2 = 0.5$.
2. Ở nhánh False, ta thu được 1 tăng lương và 2 không tăng lương, tương ứng {2-; 1+}. Ta tính $Gini(D_2) = 1 - (\frac{2}{3})^2 - (\frac{1}{3})^2 = \frac{4}{9}$.
3.  Tính Gini(Like English) theo công thức: $Gini(D) = \frac{n_1}{n}Gini(D_1) + \frac{n_2}{n}Gini(D_2) = \frac{2}{5}*0.5 + \frac{3}{5}*\frac{4}{9} = 0.47$.

**Like AI:**
1. Ở nhánh True, ta thu được $Gini(D_1) = 0.5$.
2. Ở nhánh False, ta cũng thu được $Gini(D_2) = \frac{4}{9}$.
3. Tổng hợp Gini từ 2 nhánh, ta tính được Gini(Like AI) $Gini(D) = 0.47$.

**Age:**

Với thuộc tính Age sẽ khác hơn một chút vì là kiểu giá trị liên tục, khác với các thuộc tính trước đó là giá trị phân loại (categorical features). Trước tiên chúng ta cần sắp xếp lại theo thứ tự tăng dần, rồi tính ngưỡng trung bình giữa 2 giá trị:

| Candidate threshold | Age | Like English | Like AI | Raise Salary |
|---|---|---|---|---|
| | 23 | 0 | 0 | 0 |
| 24 | 25 | 1 | 1 | 0 |
| 26 | 27 | 1 | 0 | 1 |
| 28 | 29 | 0 | 1 | 1 |
| 29 | 29 | 0 | 0 | 0 |

Với mỗi ngưỡng, ta cũng tính Gini tương tự cho mỗi ngưỡng. Thu được:
- $Gini(Age \leq 24) = 0.40$.
- $Gini(Age \leq 26) = 0.27$.
- $Gini(Age \leq 28) = 0.47$.
- $Gini(Age \leq 29) = 0.48$.

Tổng hợp hết Gini của các thuộc tính lại, ta có:

| Thuộc tính | Gini |
|---|---|
| Like English | 0.47 |
| Like AI | 0.47 | 
| Age $\leq 24$ | 0.4 |
| **Age $\leq$ 26** | **0.27** |
| Age $\leq$ 28 | 0.47 |
| Age $\leq$ 29 | 0.48 |

Vì Gini(Age $\leq$ 26) nhỏ nhất nên ta sẽ chọn làm điều kiện tách cây. 

Tiếp theo, ta lọc lại bộ dữ liệu theo điều kiện vừa xác định được để tìm điều kiện tách cây tiếp theo. Sau khi lọc với Age $\leq$ 26, ta thu được:
| Age | Like English | Like AI | Raise Salary |
|---|---|---|---|
| 25 | 1 | 1 | 0 |
| 27 | 1 | 0 | 1 |
| 29 | 0 | 1 | 1 |
| 29 | 0 | 0 | 0 |

Ta tính tương tự với các bước đã làm trước đó để xác định điều kiện, đến khi nào không thể tách nữa hoặc sau khi áp dụng điều kiện node trở thành purity (ví dụ {0; 2+}) thì hoàn thành xây dựng cây quyết định.