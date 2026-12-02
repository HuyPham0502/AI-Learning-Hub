# Bối cảnh bài toán

Trước đó chúng ta đều biết các thuật toán về Bagging như Decision Tree, Random Forest có thể giải quyết các bài toán phân loại và nhị phân rất tốt. Tuy nhiên thuật toán này có một nhược điểm rất lớn, đó là tiếng nói của các cây đều bằng nhau trong weighted voting. Điều này dẫn đến việc không cây nào có đóng góp nhiều hay ít hơn cây nào cả. **Vậy làm sao để mỗi cây có tiếng nói khác nhau?**

### Ý tưởng của Boosting

Boosting đề xuất xây dựng các cây, mỗi cây sẽ có những dự đoán đúng và dự đoán sai. Những cây sau sẽ được dùng để học và khắc phục lỗi sai của cây trước. 

![Cơ chế tuần tự của AdaBoost](./assets/AdaBoost.png)

**Một số thuật cơ bản ngữ cần nắm trước khi bắt đầu:**

| Thuật ngữ | Ý nghĩa |
|---|---|
| Root node | node gốc của cây |
| Leaf node | node lá của cây |
| Stump | một cây gồm 1 root node và 2 leaf node |
| Weak learners | Những cây học yếu, có dự đoán sai nhiều |
| Strong learner | Cây dự đoán tốt, thường là kết hợp của các stump (weak learners) |


