# 📚 AI Study Hub - Ghi Chú Học Tập Machine Learning & Deep Learning

Chào mừng bạn đến với **AI Study Hub**, ứng dụng web tương tác được xây dựng bằng Streamlit nhằm trực quan hóa các ghi chú, công thức toán học và mã nguồn thuật toán trong quá trình tự học **Machine Learning (ML)** và **Deep Learning (DL)**.

Dự án này sử dụng công cụ **`uv`** hiện đại của Astral để quản lý môi trường ảo, cài đặt các thư viện phụ thuộc và chạy ứng dụng cực kỳ nhanh chóng.

---

## 📂 Cấu trúc Thư mục Dự án

```
Self-Learn/
├── .github/
│   └── workflows/
│       └── deploy.yml          # GitHub Actions CI/CD (Chạy test & tự động deploy)
├── css/
│   └── style.css               # Tùy biến giao diện (Glassmorphism, tông màu Xanh - Trắng)
├── lessons/                    # THƯ MỤC CHỨA BÀI HỌC (Đọc động)
│   ├── machine_learning/       # Topic: Machine Learning
│   │   └── 01_linear_regression/
│   │       ├── theory_intro.md
│   │       ├── theory_algorithm.md
│   │       ├── theory_program.py
│   │       ├── theory_practice.md
│   │       ├── exercise_problem.md
│   │       └── exercise_code.py
│   └── deep_learning/          # Topic: Deep Learning
│       └── 01_mlp/
│           ├── ...
├── tests/                      # Thư mục kiểm thử tự động
│   ├── __init__.py
│   └── test_utils.py           # Unittest cho các hàm xử lý logic
├── app.py                      # Mã nguồn chạy ứng dụng Streamlit chính
├── utils.py                    # Các hàm helper quét thư mục, parse ảnh, format tên
├── requirements.txt            # Danh sách thư viện phụ thuộc
└── .gitignore                  # Cấu hình bỏ qua các tệp không cần thiết
```

---

## 🛠️ Hướng dẫn Thử nghiệm Local bằng `uv`

Để chạy ứng dụng cục bộ trên máy tính của bạn thông qua `uv`, hãy thực hiện các bước sau:

### 1. Cài đặt `uv` (nếu chưa có)
Nếu máy bạn chưa có `uv`, bạn có thể cài đặt nhanh qua lệnh:
- **Windows:**
  ```
   pip install uv
  ```
- **macOS/Linux:**
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

### 2. Khởi tạo môi trường ảo và cài đặt thư viện
Mở Terminal/PowerShell tại thư mục dự án và chạy các lệnh:
```bash
# Tạo môi trường ảo (.venv)
uv venv

# Cài đặt các thư viện từ requirements.txt và lưu vào cấu hình dự án
uv add -r requirements.txt
```

### 3. Khởi chạy ứng dụng Streamlit
Sử dụng `uv run` để chạy ứng dụng trong môi trường ảo:
```bash
uv run streamlit run app.py
```
Trình duyệt sẽ tự động mở trang web tại địa chỉ mặc định `http://localhost:8501`.

### 4. Chạy Unittest kiểm thử
Để chạy kiểm thử tự động xem hệ thống tải tệp có hoạt động tốt không:
```bash
uv run python -m unittest discover -s tests -p "test_*.py"
```

---

## ✍️ Hướng dẫn Thêm Bài học Mới

Giao diện sẽ tự động cập nhật bài học mới, mục lục (Table of Contents) và các tab tương ứng nếu bạn làm đúng theo quy trình sau:

1. **Tạo thư mục bài học:**
   Tạo một thư mục mới trong `lessons/machine_learning/` hoặc `lessons/deep_learning/` theo định dạng `[số_thứ_tự]_[tên_bài_viết]` (ví dụ: `03_decision_tree`).
   
2. **Cấu trúc Bài học Đơn phần (Single-part Lesson):**
   - **Tab Lý thuyết (📖 Theory):** Đặt trực tiếp các file trong thư mục bài học.
     - `theory_intro.md`: Giới thiệu tổng quan. Chèn ảnh cục bộ dễ dàng (ví dụ: `![Đồ thị](decision_tree.png)`).
     - `theory_algorithm.md`: Thuật toán chi tiết. Viết công thức LaTeX (Ví dụ: `$$y = wx + b$$`).
     - `theory_program.py` (hoặc `.md`): Chương trình mẫu thực hiện thuật toán.
   - **Tab Bài tập (📝 Exercises):**
     - Có thể cung cấp Notebook `exercise.ipynb` hoặc cặp file `exercise_problem.md` và `exercise_code.py`.
   - **Tab Kiểm tra (✅ Quiz):** Thêm file `quiz.json` chứa các câu hỏi trắc nghiệm.

3. **Cấu trúc Bài học Nhiều phần (Multi-part Lesson):**
   Nếu bài học quá dài, bạn có thể chia nhỏ thành nhiều phần. Giao diện sẽ tự động hiển thị dưới dạng **Pill Tabs** chuyên nghiệp:
   - Thêm file **`parts.json`** vào thư mục bài học (vd: `01_Git_GitHub/parts.json`):
     ```json
     [
       {"folder": "part_01", "title": "Nền tảng Git và cách cài đặt"},
       {"folder": "part_02", "title": "Các lệnh làm việc hằng ngày với Git"}
     ]
     ```
   - Tạo các thư mục con `part_01/`, `part_02/`...
   - Bên trong mỗi thư mục con, bạn đặt các file lý thuyết (như `theory_intro.md`, `theory_algorithm.md`...) giống hệt như bài học đơn phần. Các phần bài tập và kiểm tra vẫn đặt chung ở ngoài thư mục gốc của bài học.
   - **Mục lục (TOC)** ở cột bên phải sẽ tự động hiển thị số La Mã (I, II, III...) cho các đề mục lớn.

---

## 🚀 Hướng dẫn Triển khai (Deployment)

### Cách 1: Triển khai trên Streamlit Community Cloud
1. Đẩy dự án của bạn lên kho lưu trữ **GitHub**.
2. Truy cập [share.streamlit.io](https://share.streamlit.io/) và đăng nhập bằng tài khoản GitHub.
3. Nhấp vào **New app**, chọn Repository, Branch (`main`/`master`) và chọn đường dẫn đến file chạy chính là `app.py`.
4. Nhấn **Deploy**. Mỗi khi bạn push bài học mới lên GitHub, Streamlit Cloud sẽ tự động cập nhật.

### Cách 2: Triển khai trên Hugging Face Spaces (CI/CD Tự động)
Dự án đã tích hợp sẵn GitHub Actions giúp bạn tự động đồng bộ sang Hugging Face Space khi có commit mới:
1. Tạo một Space mới trên [Hugging Face](https://huggingface.co/) với SDK là **Streamlit**.
2. Trên kho lưu trữ GitHub của bạn, truy cập vào **Settings** -> **Secrets and variables** -> **Actions** -> **New repository secret**.
3. Thêm 2 Secrets sau:
   - `HF_TOKEN`: Access Token từ Hugging Face của bạn (yêu cầu quyền **Write**).
   - `HF_SPACE_NAME`: Tên Space của bạn (định dạng `username/space-name`).
4. Khi bạn thực hiện lệnh `git push` lên GitHub, GitHub Actions sẽ tự động kiểm tra lỗi (chạy unittest) và đẩy phiên bản mới nhất sang Hugging Face Space nếu bài test thành công.
