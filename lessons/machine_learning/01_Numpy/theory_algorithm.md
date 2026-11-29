# Các hàm phổ biến của Numpy

#### Nhóm các hàm khởi tạo mảng 

| Hàm | Mô tả | Tham số | Ví dụ |
|---|---|---|---| 
| `zeros()` | Tạo một mảng toàn số 0 | shape: hình dạng của mảng, dtype: kiểu dữ liệu |`np.zeros(5)`| 
| `ones()` | Tạo một mảng toàn số 1 |shape: hình dạng của mảng, dtype: kiểu dữ liệu |`np.ones(5)`| 
| `arange()` | Tạo một mảng với các số liên tiếp |start: số bắt đầu, stop: số kết thúc, step: bước nhảy |`np.arange(5)`| 
| `linspace()` | Tạo một mảng với các số cách đều nhau |start: số bắt đầu, stop: số kết thúc, num: số lượng phần tử |`np.linspac (0, 5, 5)`|  
| `eye()` | Tạo một ma trận đơn vị |shape: hình dạng của ma trận |`np.eye(5)`| 
| `diag()` | Tạo một ma trận đường chéo |shape: hình dạng của ma trận, diag: các phần tử trên đường chéo |`np.diag(5)`| 
| `random` | Tạo mảng với số ngẫu nhiên. Hỗ trợ các kiểu khởi tạo như `randn()`, `randint()` | shape: hình dạng của mảng |`np.random.randn(3, 5)`|  

#### Nhóm các hàm điều chỉnh

| Hàm | Mô tả | Tham số | Ví dụ |
|---|---|---|---|
| `reshape()` | Thay đổi hình dạng của mảng | shape: hình dạng mới của mảng |`arr.reshape(2, 2)`| 
|`repeat()`|Lặp lại mảng theo số lần lặp lại theo trục| array,repeats: số lần lặp lại, axis: trục lặp lại | `arr.repeat(2, axis = 0)`|
|`flatten()`| Làm phẳng mảng | array |`arr.flatten()`| 

#### Nhóm các hàm tính toán

| Hàm | Mô tả | Tham số | Ví dụ |
|---|---|---|---|
| `sum()` | Tính tổng các phần tử trong mảng | array, axis: trục thực hiện (0 là cột, 1 là hàng) |`np.sum(arr, axis = 0)`| 
| `mean()` | Tính trung bình các phần tử trong mảng | array, axis: trục thực hiện (0 là cột, 1 là hàng) |`np.mean(arr, axis = 0)`| 
| `max()` | Tìm phần tử lớn nhất trong mảng | array, axis: trục thực hiện (0 là cột, 1 là hàng) |`np.max(arr, axis = 0)`| 
| `min()` | Tìm phần tử nhỏ nhất trong mảng | array, axis: trục thực hiện (0 là cột, 1 là hàng) |`np.min(arr, axis = 0)`| 

#### Nhóm các toán tử đại số tuyến tính

| Hàm | Mô tả | Tham số | Ví dụ | Kích thước trả về | 
|---|---|---|---|---|
| `dot()` | Nhân hai ma trận | matrix1, matrix2: hai ma trận cần nhân | `np.dot(matrix1, matrix2)`| (m, p)x(p, n) -> (m, n) | 
| `matmul()` | Nhân hai ma trận theo quy tắc ma trận | matrix1, matrix2: hai ma trận cần nhân | `np.matmul(matrix1, matrix2)`| (m, p)x(p, n) -> (m, n) | 
| `transpose()` | Chuyển vị ma trận | matrix: ma trận cần chuyển vị | `np.transpose(matrix)`| (m, n) -> (n, m) | 
| `inv()` | Tính ma trận nghịch đảo | matrix: ma trận cần tính nghịch đảo | `np.linalg.inv(matrix)`| (n, n) -> (n, n) | 
| `det()` | Tính định thức của ma trận | matrix: ma trận cần tính định thức | `np.linalg.det(matrix)`| (n, n) -> scalar | 
