# Nội dung bài học

# Events

Trong xác suất, events được xem là các tập hợp con trong không gian mẫu. Nghe có vẻ trừu tượng, nhưng bạn có thể hiểu đơn giản event là một sự kiện hoặc một biến cố diễn ra trong tất cả các sự kiện. 

Hãy lấy ví dụ sau để dễ hình dung. Chúng ta tung một con xúc xắc và mỗi lượt tung sẽ thu được các kết quả sau: {1, 2, 3, 4, 5, 6}. Các kết quả này được gọi là không gian mẫu - nơi mà tất cả các biến cố đều xuất hiện. Ta lấy A là biến cố tung được các mặt số lẻ, từ đó ta thu được A = {1, 3, 5}. Ta cũng có thể lấy B là biến cố tung được mặt số chẵn, từ đó ta thu được B = {2, 4, 6}. 

Một số ký hiệu cần làm quen như sau: 

- **Không gian mẫu**: $\Omega$
- **Event**: các chữ cái in hoa như A, B, C.
- **Tập hợp**: các trường hợp thường được đặt trong dấu {}

Cho biến cố A là tập hợp các lần tung xúc xắc ra mặt lẻ, A = {1, 3, 5}. Cho biến cố B là tập hợp các lần tung xúc xắc ra mặt lớn hơn hoặc bằng 3, B = {3, 4, 5, 6}. Hai biến cố này sẽ được dùng làm minh hoạ cho các phép tính trong suốt bài học.

### A. Intersection (Phép giao)

Trong xác suất, phép giao sẽ lấy ra các element chung giữa 2 tập hợp biến cố.

Từ đó, A giao B là các lần tung xúc xắc vừa ra mặt lẻ và lớn hơn hoặc bằng 3. Ta có:

$$A \cap B = \{3, 5\}$$

### B. Union (Phép hợp)

Phép hợp giữa hai tập hợp sẽ lấy hết các biến cố có trong A hoặc B hoặc cả hai, các biến cố trùng lặp sẽ được gộp lại thành một.

Hãy lấy lại A và B, nếu hợp với nhau thì ta thu được:

$$A \cup B = \{1, 2, 3, 4, 5, 6\} = \Omega$$

### C. Complement (Phần bù)

Phần bù của một biến cố sẽ là những biến cố còn lại trong không gian mẫu mà chưa xuất hiện trong biến cố đó. 

Lấy biến cố A làm ví dụ, ta biết A là tập hợp của các lần tung xúc xắc ra mặt lẻ, vậy phần bù của A sẽ là các lần tung xúc xắc ra mặt chẵn. Ký hiệu là $A^c$ hoặc $\overline{A}$ 

Cách biểu diễn toán học: $$ \overline{A} = \Omega - A $$

Nếu áp dụng vào ví dụ trên, phần bù của A là: 

$$ \overline{A} = \{2, 4, 6\} $$

# Probability

Xác suất là tỉ lệ xảy ra của một biến cố so với tổng tất cả các biến cố trong không gian mẫu. Đặt P(A) là xác suất theo biến cố A, ta có:

$ P(A) = \frac{|A|}{||\Omega||} $

Lúc này ta có thể xác định được miền giá trị của P(A) sẽ nằm trong khoảng [0,1]. 

Lấy ví dụ tung xúc xắc ở phần trước, chúng ta có A = {1, 3, 5} chứa 3 trường hợp, và $\Omega = \{1,2,3,4,5,6\}$ chứa 6 trường hợp. Từ đó, $P(A) = \frac{3}{6} = 0.5$.

### A. Additive Rule (Quy tắc cộng)

Mutual exclusive events (các biến cố xung khắc) là khi xảy ra biến cố này thì sẽ không thể xảy ra biến cố còn lại. Ví dụ A và B là hai biến cố xung khắc khi $A \cap B = \emptyset$. Có thể trình bày toán học như sau:

$$P(A \cup B) = P(A) + P(B)$$

Tuy nhiên, trong trường hợp hai biến cố không xung khắc thì công thức sẽ là:

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

### B. Probability for complements (Xác suất của phần bù)

Tương tự như cách tính phần bù, xác suất cho phần bù sẽ bằng hiệu của 1 và xác suất của biến cố đó.

$$P(A^c) = 1 - P(A)$$

Trong trường hợp A = {1, 3, 5}, P(A) = 0.5, từ đó: 

$$P(A^c) = 1 - 0.5 = 0.5$$

### C. Conditional Probability (Xác suất có điều kiện)

Xác suất có điều kiện là xác suất của biến cố A xảy ra khi biết biến cố B đã xảy ra, ký hiệu là **P(A|B)**. Công thức để tính xác suất có điều kiện như sau:

$$P(A|B) = \frac{P(A \cap B)}{P(B)}$$

