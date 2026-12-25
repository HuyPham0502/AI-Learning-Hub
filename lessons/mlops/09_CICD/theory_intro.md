# Giới thiệu CI/CD

Giả sử trong một dự án phát triển sản phẩm, chúng ta sẽ thường có nhiều lần cập nhật code và đẩy lên github để triển khai ra thị trường. Nhưng mỗi lần đẩy code thì chúng ta phải kiểm tra các trường hợp sau:
- Code có lỗi không?
- Code có vi phạm các tiêu chuẩn coding không?
- Code có ảnh hưởng đến sản phẩm không?

Sau khi các điều kiện trên thoả mãn, chúng ta lại phải đi setup thủ công từng cấu hình để triển khai. Cả 2 công việc trên đều làm tốn thời gian của cả team và vòng đời sản phẩm. Vậy nên CI/CD ra đời nhằm mục đích giải quyết các vấn đề trên.

CI là viết tắt của Continuous Integration, đây là một quy trình tự động kiểm tra code của lập trình viên mỗi khi đẩy code lên github. Còn CD là viết tắt của Continuous Delivery/Continuous Deployment, đây là quá trình tự động triển khai sản phẩm sau khi đã vượt qua được vòng CI. 

Trên thị trường sẽ có rất nhiều kiểu triển khai khác nhau. Dưới đây là một số kiểu phổ biến nhất thường được áp dụng:

1. Shadow Deployment: Thay vì để mô hình gốc quyết định 100%, nhà phát triển sẽ cho mô hình mới quyết định một phần (ví dụ 5%), đồng thời cho mô hình mới vừa làm học theo thời gian và tăng dần trọng số quyết định lên đến khi đạt 100% thì sẽ thay thế hoàn toàn mô hình cũ.

2. Canary Deployment: Nhà phát triển sẽ triển khai trước phiên bản mới cho một lượng người dùng nhỏ, sau một thời gian ngắn nếu nhóm nhỏ này cảm thấy hài lòng thì sẽ triển khai phiên bản mới cho toàn bộ người dùng.

3. Blue/Green Deployment: Nhà phát triển sẽ vẫn giữ bản cũ cho người dùng sử dụng, Đồng thời triển khai một phiên bản mới song song. Nếu sau khi triển khai xong và mọi người đều hài lòng thì sẽ tắt phiên bản cũ và chuyển sang phiên bản mới. Ngược lại nếu phát hiện lỗi thì sẽ nhanh chóng chuyển sang phiên bản cũ.