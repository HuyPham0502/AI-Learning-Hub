### 1. Git status

Sau mỗi khi bạn cập nhật chương trình, trước khi đẩy lên github để team kết nối thì việc tốt nhất bạn nên làm là kiểm tra lại tình trạng của toàn bộ dự án để đảm bảo tất cả các thay đổi đều đã được git theo dõi. Để làm điều đó, bạn sẽ dùng lệnh `git status` - lệnh git báo cáo những file nào đã được tracked và file nào untracked (chưa được theo dõi). Kết quả trả về thường như sau:

```powershell
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   ghichu.txt

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   README.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        anh.png
```

Giải thích cụ thể như sau:

- `On branch main` : git báo con trỏ hiện đang nằm trên nhánh `main` . Việc này rất cần thiết vì giả sử bạn đang phát triển trên nhánh khác nhưng lỡ cập nhật nhầm vào nhánh `main` thì sẽ làm ảnh hưởng mã nguồn của toàn bộ dự án.
- `Changes to be committed` : đây là những nội dung đã được stage, tức sau khi được `git add` . Các nội dung này hiện nằm trong vùng Staging Area.
- `Changes not staged for commit` : đây là các file/nội dung đã theo dõi nhưng thay đổi chưa được stage. Hiện vẫn còn đang nằm trong Working Directory.
- `Untracked files` : đây là những file hoàn toàn mới, các file này vẫn nằm ở Working directory, chỉ là không được git theo dõi.

### 2. Git add

Để đưa những thay đổi vào vùng Staging, ta sử dụng lệnh `git add` . Lệnh này sẽ đưa các thay đổi vào vùng chờ, sẵn sàng commit để đưa lên repository. 

Có những cú pháp với chức năng khác nhau.

| Lệnh | Phạm vi | Bao gồm file bị xoá? |
| --- | --- | --- |
| `git add ten-file` | chỉ thêm đúng mỗi file đó | Có (nếu chỉ định) |
| `git add .` | thêm tất cả nội dung có trong dự án | Có (git hiện đại) |
| git add -A | toàn bộ repo | Có |
| git add -u | chỉ các file đã theo dõi (không thêm file mới) | Có 
 |

Một mẹo quan trọng mà nhiều devloper khuyên là sau mỗi khi chạy `git add`, hãy chạy lại `git status` để xác nhận đúng những gì mình muốn đưa vào staging chưa. 

### 3. Git diff

Ngoài ra, bạn còn có thể review cụ thể những thay đổi mới so với bản cũ bằng cách sử dụng lệnh `git diff`. Tuy nhiên, bạn có thể thêm các tag để so sánh cụ thể giữa 2 vùng bất kỳ trong git.

| Lệnh | So sánh giữa | Trả lời câu hỏi |
| --- | --- | --- |
| git diff  | Working directory ↔ Staging | “Tôi vừa sửa gì mà chưa add?” |
| git diff —staged | Staging ↔ Commit cuối | “Cái tôi sắp commit trông thế nào?” |
| git diff HEAD | Working directory ↔ Commit cuối | “Tổng cộng đã thay đổi những gì kể từ commit cuối?” |

Khi đọc `git diff`, bạn cũng cần hiểu nó đang nói gì để tránh bị bối rối khi nhìn thấy nội dung từa lưa ký hiệu. Lấy ví dụ dưới đây để dễ giải thích:

```powershell
git diff --git a/README.md b/README.md
index 3b18e51..b2c8f4a 100644
--- a/README.md
+++ b/README.md
@@ -1,3 +1,4 @@
 # Du an cua toi
-Mo ta ngan.
+Mo ta ngan gon va ro rang hon.
+Them mot dong moi.
```

- `-` : dòng bắt đầu bằng dấu này nghĩa là nội dung cũ đã bị bỏ.
- `+` : dòng bắt đầu bằng dấu này nghĩa là nội dung mới được thêm vào.
- `@@ -1, 3 +1, 4 @@` : dòng này cho biết đoạn thay đổi nằm ở khoảng nào, dòng nào (bản cũ bắt đầu dòng 1 có 3 dòng, bản mới bắt đầu dòng 1 có 4 dòng).
- `a/` là phiên bản cũ, `/b` là phiên bản mới.
- `~` : ngoài ra còn có thêm ký hiệu này là dòng đó được thay đổi.

### 4. Unstage

Sẽ có lúc bạn lỡ `git add .` làm thêm cả những file không cần thiết. Không sao cả, git cho bạn “làm lại cuộc đời” mà không cần tìm mom mới.

Chỉ cần chạy lệnh dưới đây là có thể khôi phục lại được:

```powershell
git restore --staged README.md
```

Cách này sẽ đưa file từ staging về working directory, giữ nguyên nội dung bạn đã sửa. Đồng thời `git status` cũng sẽ chuyển file đó từ “Changes to be committed” xuống “Changes not staged”. 

### 5. Git commit

Sau khi đã đưa được file vào Staging Area, tiếp theo chúng ta sẽ cần đẩy các file này vào repository. Git giới thiệu `git commit` - lưu lại một snapshot của dự án tại thời điểm commit kèm thông tin tác giả, thời gian và một mã hash duy nhất như chữ ký hoặc dấu vân tay.

Cú pháp thực hiện cũng có nhiều lựa chọn tag đi kèm:

| Lệnh | Vai trò |
| --- | --- |
| `git commit -m "..."`  | Ghi mọi thứ trong staging thành 1 commit |
| `git commit -am "..."`  | Thêm file đã theo dõi + commit trong 1 bước |
| `git log --oneline`  | Xem danh sách commit gọn gàng |

Có 3 nguyên tắc vàng để viết tiêu đề:

- Dùng thể mệnh lệnh “fix”, “update’, “delete”,…
- Ngắn gọn, cụ thể, không quá ~50 ký tự.
- Không kết thúc bằng dấu chấm.

Theo quy ước commit chung, ta có một cấu trúc chuẩn để viết commit như sau:

```powershell
type(scope): short description

[body]

[footer]
```

Trong đó, `type` là loại thay đổi (bắt buộc), còn `scope` là phạm vi ảnh hưởng (tuỳ chọn). Có những loại thay đổi như sau:

| Type | Dùng khi |
| --- | --- |
| `feat` | Thêm tính năng mới  |
| `fix`  | Sửa một lỗi |
| `docs` | Chỉ thay đổi tài liệu |
| `style`  | Định dạng, khoảng trắng, dấu chấm phẩy (không đổi logic) |
| `refactor`  | Sửa cấu trúc code mà không đổi hành vi |
| `test`  | Thêm/ sửa test |
| `chore`  | Việc lặt vặt: sửa cấu hình, cập nhật thư viện |
| `perf`  | Cải thiện hiệu năng |

Giả sử sau khi commit mà phát hiện bạn gõ sai chính tả hoặc sai type trong message, đừng tạo commit mới mà dùng `--amend` để sửa ngay trong commit gần nhất:

```powershell
git commit --amend -m "feat(auth): them dang nhap bang Google"
```

Muốn thêm một file vào commit vừa rồi mà không đổi message thì có thể làm như sau:

```powershell
git add file-bi-quen.js
git commit --amend --no-edit
```

### 6. Tổng kết

Phần này thì khá nhiều lệnh con nhưng trường hợp dùng sẽ ít. Vậy nên mình sẽ chỉ tổng hợp lại luồng làm việc cơ bản nhất khi làm với git.

```powershell
Your project: git status -> git add . -> git status -> git commit -m "..." -> git push 
```