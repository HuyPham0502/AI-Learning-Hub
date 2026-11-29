# Giới thiệu về Numpy

Numpy là thư viện toán học của Python, hỗ trợ tổ chức dữ liệu dưới dạng mảng (array) và thực hiện các phép toán trên mảng đó. Các mảng Numpy là các mảng đa chiều. 

Trong một mảng numpy hai chiều (matrix), các trục được tổ chức như sau:

$$
\begin{array}{ccc}
&
\text{axis}=1
& \\[-2mm]
&
\longrightarrow
& \\[2mm]
\begin{array}{c}
\downarrow\\[-1mm]
\text{axis}=0
\end{array}
&
\begin{bmatrix}
1 & 2 & 3 & 4\\
5 & 6 & 7 & 8\\
9 & 10 & 11 & 12
\end{bmatrix}
&
\end{array}
$$

Với trục axis = 0 nghĩa là chiều dọc - tức các cột, còn axis = 1 nghĩa là chiều ngang - tức các hàng. Vậy nên khi bạn thực hiện các toán tử trên mảng numpy, bạn có thể chỉ định cụ thể axis để thực hiện các toán tử theo chiều mong muốn.

Ví dụ, bạn chỉ muốn tính giá trị trung bình theo cột, bạn có thể dùng hàm `np.mean()` để tính trung bình, và truyền tham số axis=1 để tính trung bình trên từng cột. Kết quả từ ma trận trên như sau:

```
matrix = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
np.mean(matrix, axis=1)
>>> array([2.5, 6.5, 10.5])
```

Trực quan sẽ trông như sau:

$$
\begin{bmatrix}
2.5 & 6.5 & 10.5\\
\end{bmatrix}


$$