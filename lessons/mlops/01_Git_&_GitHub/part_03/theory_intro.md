# Làm việc nhóm trên GitHub

### 1. Branch

GitHub branch là một phiên bản phát triển riêng của repository, cho phép bạn làm việc trên tính năng hoặc thay đổi mà không ảnh hưởng trực tiếp đến nhánh chính. Tuy nhiên, bạn đừng hiểu lầm là nó sẽ copy toàn bộ dự án ở nhánh `main` để mang sang nhánh mới, mà thực tế github chỉ tạo một mã hash cho một commit và trỏ nhánh đến commit đó, vậy nên việc tạo nhánh sẽ diễn ra tức thì và chỉ tốn vài bytes.

Trước khi đi vào các thao tác tương tác với nhánh, chúng ta cần xem dự án đang có những nhánh nào. Bạn có thể dùng `git branch` để liệt kê. Kết quả có thể như sau:

```powershell
* main
feature-login
```

Tuy nhiên, `git branch` chỉ liệt kê các nhánh ở local, để liệt kê được các nhánh ở cả remote repository, bạn có thể thêm các tag như sau:

```powershell
git branch -a        # tất cả nhánh (local + remote-tracking)
git branch -v        # kèm hash + tiêu đề commit cuối của mỗi nhánh
git branch -r        # chỉ nhánh remote-tracking
```

Dấu `*` trước nhánh nào thì nghĩa là con trỏ của bạn đang nằm ở nhánh đó. Việc này giúp bạn có thể tránh được việc đang phát triển nhầm nhánh làm ảnh hưởng tới dự án.

Nếu bạn muốn tạo nhánh mới có tên là `new-feat` , bạn có thể dùng lệnh `git branch new-feat` .

```powershell
git branch new-feat
git branch   # Kiểm tra lại
```

Tuy nhiên, lệnh này chỉ mới tạo nhánh chứ chưa chuyển con trỏ sang nhánh đó, lúc này con trỏ vẫn còn đang nằm ở nhánh `* main` . 

### 2. Đồng bộ với Remote

Chúng ta đã biết Remote repository là một kho lưu trữ dự án của bạn ở trên cloud, nơi mà mọi người đều có thể truy cập tuỳ vào phân quyền. Tuy nhiên, mỗi khi muốn gọi đến remote repo đó, bạn sẽ không muốn nhớ một địa chỉ dài loằng ngoằng như `https://github.com/ban/du-an.git` , nên Git hỗ trợ cho một tên gọi tắt. Cái tên mặc định khi bạn clone repo về local là `origin` . 

Một repo có thể có nhiều remote một lúc, ví dụ `origin` là nơi lưu trữ gốc, `upstream` là nơi bạn đã fork ra. Để liệt kê repo hiện đang có những remote nào, có thể dùng lệnh `git remote` .

```powershell
# Xem các remote đang có (chỉ tên)
git remote

# Xem kèm URL và hướng (fetch/push)
git remote -v
# origin  https://github.com/ban/du-an.git (fetch)
# origin  https://github.com/ban/du-an.git (push)
```

Trong trường hợp bạn có một dự án ở local nhưng chưa kết nối remote, bạn có thể dùng `git remote add [remote-name] [github link]` , hoặc nếu bạn muốn đổi remote của một repo có sẵn thì dùng `git remote set-url [remote-name] [github link]` .  Ngược lại, nếu bạn muốn gỡ một remote thì có thể dùng `git remote remove [remote name]` .

Một điều thú vị khi làm việc với remote là bạn chỉ cần gọi một lần, những thao tác sau sẽ không cần gọi nữa. Ví dụ khi bạn lần đầu đẩy dự án lên remote, bạn sẽ gọi `git push -u origin main` , trong đó `-u` là “ghi nhớ”, nó sẽ tự động ghi nhớ tên remote là `origin` và lần sau nếu bạn đẩy cập nhật mới lên thì chỉ cần gọi `git push` là git sẽ tự động đẩy lên đúng remote `origin`. 

Ngoài ra, vì đây remote là một môi trường làm việc nhóm nơi mà vẫn có những thành viên khác commit vào repo, nếu bạn đẩy lên sau khi đã có một commit trước đó thì bạn sẽ bị báo `! [rejected] ... (fetch first)` , đây là một tính năng an toàn giúp đảm bảo dự án của bạn đã đồng bộ danh sách commit với remote. 

Để kéo các commit về đồng bộ với remote, bạn sẽ dùng lệnh `git fetch` , nhưng vẫn bảo toàn nhánh làm việc của bạn. 

```powershell
# Tải mọi cập nhật từ origin về (không đụng vào nhánh của bạn)
git fetch origin

# Sau khi fetch, xem điều gì mới ở remote so với mình
git log main..origin/main --oneline

# Xem sự khác biệt nội dung
git diff main origin/main
```

Dưới đây là sơ đồ giúp bạn dễ hình dung việc đồng bộ commit với remote nhưng vẫn bảo toàn nhánh làm việc của bạn.

```powershell
Trước fetch:  main -> C          origin/main -> C
Sau  fetch:   main -> C          origin/main -> D  (D mới về, main chưa động)
```

Một lệnh khác cũng được các developer thường xuyên sử dụng, đó là `git pull`. Tuy nhiên, `git pull` không chỉ kéo các commit mới nhất về, mà còn gộp cả code mới nhất vào nhánh hiện tại của bạn. Hãy nhớ công thức như sau: git pull = git fetch + git merge. Vì nó có thể tạo ra hẳn một merge commit mới hay thậm chí tạo ra conflict rõ ràng. 

```powershell
# Kéo cập nhật từ origin về nhánh hiện tại và hòa luôn
git pull

# Nói rõ remote và nhánh
git pull origin main

# Kéo về theo kiểu rebase thay vì merge (lịch sử thẳng, đẹp hơn)
git pull --rebase
```

### 3. Đóng góp dự án

Xem như chúng ta đã biết cách làm việc nhóm cơ bản trên một remote repository. Nhưng mà giả sử trong một ngày có tận 10 commit và push lên cùng một địa chỉ thì sao? - Nó sẽ dẫn đến tỉ lệ conflict cao hơn, và commit hiện tại trên local của bạn đã bị tụt lùi đến 10 commit. Lúc này chúng ta sẽ tận dụng lại branch đã học trước đó, mỗi người phát triển trên một nhánh, không ai ảnh hưởng đến tính năng mà người kia đang làm, sau đó thì sao nữa? - Đó là lúc Pull Request xuất hiện. 

Pull Request giống như một lệnh xin gộp nhánh của bạn vào nhánh `main` , tại đây lệnh của bạn đang ở trạng thái chờ, các thành viên có thể vào xem để thảo luận, kiểm tra, nhận xét và sửa chửa nhiều lần, đến khi có được một phiên bản hoàn chỉnh rồi thì sẽ cho phép gộp. 

Cách để thực hiện rất đơn giản, mỗi khi bạn push lên nhánh đang phát triển, ví dụ `feat/login`  thì trên giao diện github sẽ tự tạo một đường link cho phép bạn tạo lệnh PR. Bạn có thể bấm thẳng link đó, hoặc lên trang repo và bấm nút “Compare & Pull request” màu vàng vừa hiện ra. Lúc này sẽ xuất hiện bảng thông tin để bạn bổ sung:

- Title: đặt tên ngắn gọn, mô tả PR này làm gì. Ví dụ: “feat: them tinh nang dang nhap”
- Description: một mô tả PR tốt thường trả lời 3 câu hỏi “PR này làm gì?”, “Tại sao cần nó?”, “Người review nên kiểm tra gì?”
- Chọn đúng base (thường là `main`) và compare (nhánh của bạn)

Ngoài ra, bạn còn có thể review và comment vào PR của thành viên khác nếu người tạo PR không phải bạn. Vào tab “Files changed” của PR, bạn có thể thực hiện những thao tác sau:

- Rê chuột lên số dòng, bấm “+” để thêm comment.
- Bấm “Start a review” để gom nhiều comment lại thành một lượt view.
- Kết thúc bằng 1 trong 3 lựa chọn: Comment, Approve, Request changes (PR bị chặn đến lúc tác giả xử lý)

Bên cạnh đó, bạn cũng cần nắm 3 kiểu merge PR để biết khi nào dùng giúp làm gọn lịch sử commit. 

| Kiểu merge | Lịch sử | Khi nào dùng |
| --- | --- | --- |
| merge commit | Giữ mọi commit + 1 commit gộp | Muốn thấy rõ nhánh phát triển ra sao |
| Squash & merge | Gộp tất cả thành 1 commit | Nhánh feature có nhiều commit lặt vặt, muốn `main` gọn |
| Rebase & merge | Đặt commit nối tiếp, không commit gộp | Muốn lịch sử thẳng, sạch, không rẽ nhánh |

Một cách đóng góp thứ hai đó là thay vì làm việc trên nhánh trong cùng địa chỉ repo, bạn có thể tạo một bản sao đó ngay chính ở tài khoản github của bạn và đặt tên theo bạn, đây gọi là Fork. Dưới đây là sơ đồ để bạn dễ hình dung luồng hoạt động của Fork. 

```powershell
   Repo GỐC (upstream)                Fork của BẠN (origin)
   github.com/facebook/react   ──fork──►  github.com/ban/react
          ▲                                      │
          │                                      │ clone
          │ pull request                         ▼
          │                              Máy tính của bạn (local)
          └──────────────────────────────  git commit + push
```

Dựa trên luồng hoạt động này, mình cũng sẽ hướng dẫn từng bước thao tác của mỗi mốc nhé. 

1. Fork dự án
- Bạn mở dự án gốc trên trình duyệt, ví dụ `https://github.com/octocat/awesome-project`
- Bấm nút Fork ở góc trên bên phải trang.
- Github tạo cho bạn một bản sao tại `https://github.com/<username-cua-ban>/awesome-project` .
2. Clone fork về local
- Thực hiện lệnh `git clone https://github.com/<username-cua-ban>/awesome-project` . Tuy nhiên, bạn chỉ mới có remote `origin` trỏ về bản fork, bạn cần thêm một remote trỏ về bản gốc để sau này kéo cập nhật mới từ bản gốc về.
- Thực hiện lệnh `git remote add upstream https://github.com/octocat/awesome-project.git`
3. Thực hiện phát triển
- Đảm bảo ở nhánh `main` để phát triển, `git switch main`
- Đảm bảo cập nhật mới nhất từ bản gốc đồng bộ với bản fork, `git pull upstream main`
- Có thể tạo nhánh khác để tránh ảnh hưởng đến nhánh main, git branch -b feat/login
4. Push nhánh lên fork và mở Pull request
- Sau khi commit xong, bạn đẩy nhánh lên `origin` bằng `git push -u origin feat/login`
- Sau khi push, github sẽ in ra một link gợi ý tạo PR hoặc bạn có thể lên giao diện repo của bản fork để làm trực tiếp.