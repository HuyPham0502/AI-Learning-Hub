### 1. Version control là gì?

Version Control System (VCS) là một hệ thống quản lý phiên bản. Mỗi khi bạn cập nhật và lưu một cột mốc, VSC sẽ lưu lại ai đã đổi gì, khi nào và vì sao. Việc quản lý phiên bản giúp dễ dàng khắc phục những lỗi gây ra trong quá trình phát triển phiên bản mới bằng cách khôi phục lại tình trạng cũ một cách nhanh chóng.

Có 2 kiểu VCS gồm tập trung (centralized) và phân tán (distributed). 

- Tập trung: có đúng một máy chủ trung tâm giữ toàn bộ lịch sử, mọi người đều cần phải truy cập vào đó để lấy code và lưu code.
- Phân tán: mỗi máy của lập trình viên đều lưu giữ một bản sao đầy đủ lịch sử của dự án. Git quản lý dự án theo phương pháp này.

### 2. Git là gì?

Git được ra đời vào năm 2005 bởi Linus Torvalds (chính người tạo ra Linux). Bởi vì được nhiều người đóng góp và thiết kế để nhanh, an toàn và chịu tải tốt nên Git dần trở nên phổ biến và được sử dụng rộng rãi đến ngày nay.

**Vậy git khác github ở chỗ nào?**

Git là một chương trình chạy trên máy bạn, có thể hoạt động hoàn toàn offline. Trong khi Github là một kho lưu trữ trực tuyến, bạn có thể chia sẻ cho người khác và cùng nhau làm việc. 

#### 3 khu vực cốt lõi của Git

Để hiểu được Git làm việc thế nào và dễ hiểu những quy trình làm việc với git sau này, bạn cần hiểu rõ một mô hình đơn giản như cực kỳ quan trọng của Git. Git gồm có 3 khu vực cốt lõi như sau:

- Working Directory (thư mục làm việc): Nơi bạn thực hiện lập trình trên máy tính, hoàn toàn offline. Bạn có thể thực hiện bất kỳ chỉnh sửa trên khu vực này mà không ảnh hưởng đến bản sao của những người khác.
- Staging Area (khu vực chờ): Nơi mà bạn chọn lọc những thứ sẽ gửi đi, được đưa vào trạng thái sẵn sàng, chỉ chờ để được gửi đi. Khu vực này xuất hiện sau khi thực hiện `git add` và trước `git commit`.
- Repository (kho lưu trữ): nơi lưu trữ chính thức, lưu giữ vĩnh viễn các chương trình đã được gắn tem (commit) kèm nhãn ghi rõ ngày giờ.

Một luồng hoạt động đúng của git sẽ là:

```markdown
Your computer: Your updated code --> git add --> git commit -m "" --> git push
Git:           Working directory --> Staging --> local repository --> remote repository
```

### 3. Cài đặt và cấu hình Git

#### Cài đặt

Để cài đặt git thì bạn thực hiện theo đúng hệ điều hành dưới đây:

| Hệ điều hành | Cách cài đặt | Ghi chú |
| --- | --- | --- |
| Windows | Tải bộ cài đặt từ https://git-scm.com/download/win | Kèm sẵn “Git Bash”, một terminal giống Linux rất tiện |
| MacOS | `brew install git` (qua Homebrew) hoặc cài Xcode Command Line Tools | macOS có sẵn Git cũ, nên cài bản mới cho chắc |
| Linux (Debian/Ubuntu) | `sudo apt update && sudo apt install git` | Dùng trình quản lý gói của distro |

Sau khi cài đặt xong, để kiểm tra git đã có trên máy chưa, bạn có thể chạy lệnh kiểm tra phiên bản của git:

```powershell
git --version
```

Nếu máy hiện ra `git version …` thì chúc mừng bạn đã cài đặt git thành công. 

#### Cấu hình

Trước khi cài đặt cấu hình, bạn cần hiểu có 3 cấp độ hoạt động:

- Cấp system: hoạt động trên toàn hệ thống. Ví dụ toàn nhà trường.
- Cấp global: hoạt động cho những nơi mà bạn làm việc. Ví dụ tất cả lớp mà bạn học.
- Cấp local: áp dụng cụ thể cho một nơi bạn làm việc. Ví dụ nội quy riêng của tổ bạn trong lớp cụ thể.

Khi có xung đột xảy ra, quy định càng gần bạn nhất thì càng thắng: local đè global, global đè system. Nó giống với câu “Luật vua thua  lệ làng”. 

Mỗi khi bạn tạo một commit, git sẽ lưu lại danh tính người tạo commit đó. Giống như bạn nộp file báo cáo thì cần ký tên xác nhận vậy. Để đặt danh tính, bạn sẽ dùng lệnh `git config --[level] user.[name/email] "YOUR INFO"`

```powershell
git config --global user.name "Pham Anh Huy"
git config --global user.email "huy.occur@gmail.com"
```

Để kiểm tra lại thông tin trong config thì bạn chỉ cần dùng lại lệnh tương tự mà không gán giá trị cho nó.

```powershell
git config --global user.name
git config --global user.email
```

Nếu muốn xem tất cả thì dùng `git config --list`. 

#### SSH Key

Khi bạn đẩy code lên github, github cần chắc chắn đó có phải là bạn không. Có 2 cách để bạn xác thực: HTTPS (gõ token/mật khẩu mỗi lần) hoặc SSH key (thiết lập một lần, các lần sau đều tự động).

SSH key hoạt động như một cặp ổ khoá - chìa khoá:

- Private key: chìa khoá riêng của bạn, không được cung cấp cho ai.
- Public key: ổ khoá công khai, bạn dùng để gắn lên github. Chỉ mở được ổ khoá này khi dùng đúng chìa khoá riêng của bạn.

**Bước 1: Tạo cặp key** (dùng thuật toán ed25519 hiện đại, an toàn và nhanh):

```powershell
ssh-keygen -t ed25519 -C "huy.occur@gmail.com"
```

Nhấn Enter để chấp nhận vị trí lưu mặc định, và bạn có thể đặt thêm passphrase (mật khẩu bảo vệ key) cho chắc. Kết quả tạo ra 2 file trong thư mục `~/.ssh/` :

```powershell
~/.ssh/id_ed25519       ← private key (GIỮ BÍ MẬT)
~/.ssh/id_ed25519.pub   ← public key (dán lên GitHub)
```

**Bước 2: Copy nội dung public key**:

```powershell
cat ~/.ssh/id_ed25519.pub
```

Output sẽ là một dòng dài bắt đầu bằng `ssh-ed25519 ...` kết thúc bằng email của bạn. Bôi đen và copy toàn bộ.

**Bước 3: Dán lên github**

Vào Github → Settings → SSH and GPG keys → New SSH key → dán public key vào, đặt tên gợi nhớ (ví dụ “My computer”) → Add SSH key.

Bước 4: Kiểm tra kết nối

```powershell
ssh -T git@github.com
```

Lần đầu nó hỏi xác nhận fingerprint, gõ `yes` . Nếu thành công bạn sẽ thấy:

```powershell
Hi huy.occur! You've successfully authenticated, but GitHub does not provide shell access.
```

### 4. Khởi tạo Repository

Sau khi đã cài đặt git và kết nối lên github rồi, bạn sẽ cần khởi tạo git trong dự án của mình để có thể đẩy lên github nhanh chóng. Giả sử bạn có một thư mục dự dán `my_project/` , bạn sẽ đưa trỏ vào trong thư mục đó và khởi tạo git bằng lệnh `git init`. 

```powershell
cd my_project
git init
```

Chỉ bằng một lệnh, git tạo ra một thư mục ẩn `.git/` ngay trong thư mục dự án của bạn. Đó là nơi chứa toàn bộ lịch sử của dự án.

Ngoài ra, nếu bạn vừa bắt đầu dự án và chưa có sẵn thư mục, bạn cũng có thể dùng lệnh `git init [folder-name]` . 

Lưu ý, khi bạn khởi tạo git thì dự án của bạn thường mặc định nằm ở nhánh `master`, trong khi quy ước chung của hầu hết developer đều làm trên nhánh main (kể cả github). Vậy nên bạn có thể thiết lập mặc định toàn cục `git config --global init.defaultBranch main` để không bao giờ phải lo về nhánh `master` cũ nữa. Chi tiết về nhánh sẽ được trình bày ở các chương sau. 

Bên cạnh đó, giả sử bạn vừa tham gia vào một dự án đã có sẵn tài nguyên code trên github, bạn muốn sao chép một bản về máy cá nhân của mình để có thể tiếp tục phát triển. Lúc này bạn có thể sử dụng `git clone [repo-link]` .

```powershell
# Clone qua HTTPS
git clone https://github.com/tenban/du-an.git

# Clone qua SSH
git clone git@github.com:tenban/du-an.git

# Clone vào một thư mục có tên khác
git clone https://github.com/tenban/du-an.git ten-thu-muc-moi
```

Nếu như output hiện ra như dưới đây thì nghĩa là bạn đã clone thành công:

```powershell
Cloning into 'du-an'...
remote: Enumerating objects: 128, done.
remote: Counting objects: 100% (128/128), done.
remote: Compressing objects: 100% (90/90), done.
Receiving objects: 100% (128/128), 1.2 MiB | 3.4 MiB/s, done.
Resolving deltas: 100% (40/40), done.

```

Vậy làm sao để gỡ git khỏi thư mục? - Đơn giản là chỉ cần xoá thư mục `.git`. 

### 5. Tổng kết

| Lệnh | Vai trò | Ví dụ |
| --- | --- | --- |
| git —version | Kiểm tra phiên bản git |  |
| git config —[level] user.[name/email] “YOUR INFO” | Cấu hình tên và email của bạn theo cấp độ local - global - system | `git config —global user.name "ChirsPham0502"` 
`git config —global user.email “huy.occur@gmail.com”` |
| ssh-keygen -t ed25519 -C “Your email” | Tạo cặp khoá SSH key | `ssh-keygen -t ed25519 -C "huy.occur@gmail.com"` |
| git init  | Khởi tạo thư mục quản lý `.git` |  |
| git clone [repo-link] | Sao chép một repository về máy |  |
