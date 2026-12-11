# Metrics đánh giá Bài toán Phân loại

Trong phân loại có rất nhiều dạng task gồm binary classification (phân loại chó - mèo), multi-class classification (phân loại hoa iris), multi-label classification (phân loại một bài báo chứa những lĩnh vực nào). Tuy nhiên, chúng ta cũng cần những chỉ số - metrics - để đo lường được hiệu quả của mô hình sau khi huấn luyện để đánh giá được sai số hoặc độ chính xác của mô hình. Vậy nên bài hôm nay chúng ta sẽ đi qua những metrics phổ biến được sử dụng trong các dự án Data Science - Machine Learning cho bài toán phân loại. 

Trước khi bắt đầu, chúng ta sẽ cần định nghĩa một số bài toán để dễ hình dung khi đi sâu vào từng metric. 

Bài toán 1: Phân loại bệnh nhân có mắc bệnh ung thư hay không. Với nhãn Y = {0, 1}

### Accuracy

