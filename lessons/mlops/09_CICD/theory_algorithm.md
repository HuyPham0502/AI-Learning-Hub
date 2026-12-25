# Quy trình CI/CD

Các file cấu hình CI/CD trên GitHub Actions thường được viết bằng định dạng **YAML** và đặt trong thư mục `.github/workflows/`. Khi có sự kiện phù hợp xảy ra, GitHub Actions sẽ tự động đọc các file `.yml`/`.yaml` trong thư mục này để chạy quy trình **CI**; chỉ khi các bước kiểm tra (lint, unit test,...) đều báo `Passed` thì mới tiếp tục sang bước **CD**.

---

## 1. CI — Continuous Integration

![Luồng hoạt động của CI với GitHub Actions](./assets/CI_Workflow.png)

### 1.1. Kiến trúc cốt lõi của một file CI (GitHub Actions)

Một file **Workflow** (`.yml`) luôn xoay quanh các thành phần chính sau:

1. **Event (`on`) — Khi nào thì chạy?**
   Là sự kiện kích hoạt workflow (ví dụ `push` hoặc mở `pull_request`). Dùng `branches` để giới hạn nhánh cần lắng nghe, tránh chạy thừa trên các nhánh nháp:
   ```yaml
   on:
     pull_request:
       branches: [main]
     push:
       branches: [main]
     workflow_dispatch: # (Tuỳ chọn) Cho phép bấm nút chạy thủ công trên GitHub
   ```
   *(Ngoài ra còn có `schedule` dùng cú pháp cron để chạy tự động theo lịch định kỳ.)*

2. **Job (`jobs`) & Runner (`runs-on`) — Chạy ở đâu và làm những việc gì?**
   - `jobs` khai báo danh sách các công việc cần thực thi khi Event xảy ra (ví dụ: `lint`, `test`).
   - `runs-on` chỉ định **Runner** — tức máy ảo sạch mà GitHub cấp riêng cho job đó (phổ biến nhất là `ubuntu-latest`).
   - **Mặc định các job chạy song song** để tiết kiệm thời gian. Nếu muốn job B chỉ chạy sau khi job A thành công, dùng từ khoá `needs: [job_A]`.

3. **Step (`steps`) — Trình tự từng bước trong một Job**
   Các bước bên trong một job sẽ chạy **tuần tự từ trên xuống dưới** trên cùng một máy ảo Runner. Mỗi step thường có:
   - `name`: Tên hiển thị dễ đọc trên giao diện GitHub Actions.
   - `uses`: Gọi lại một **Action** có sẵn từ cộng đồng (ví dụ lấy code, cài Python).
   - `run`: Thực thi trực tiếp câu lệnh terminal/shell.

   ```yaml
   jobs:
     test:
       runs-on: ubuntu-latest

       steps:
         - name: Checkout code
           uses: actions/checkout@v4

         - name: Set up Python
           uses: actions/setup-python@v5
           with:
             python-version: '3.11'

         - name: Install dependencies
           run: |
             python -m pip install --upgrade pip
             pip install pytest
   ```

4. **Permission (`permissions`) — Giới hạn quyền truy cập**
   Áp dụng nguyên tắc **quyền tối thiểu (Least Privilege)**: job kiểm thử chỉ cần quyền đọc mã nguồn để test chứ không được phép tự sửa code hay ghi đè tài nguyên của dự án.
   ```yaml
   permissions:
     contents: read
   ```

---

### 1.2. Một số tính năng thực chiến hay dùng trong CI

| Tính năng | Cú pháp | Ý nghĩa |
|---|---|---|
| **Biến môi trường & Bí mật** | `env:` và `${{ secrets.KEY }}` | Truyền cấu hình hoặc API key/token bảo mật mà **không viết cứng (hardcode)** trong file YAML. |
| **Chạy đa phiên bản (Matrix)** | `strategy: matrix:` | Tự động chạy cùng một job trên nhiều phiên bản Python (ví dụ `3.10`, `3.11`, `3.12`) hoặc nhiều OS mà không cần lặp lại code. |
| **Bộ nhớ đệm (Caching)** | `cache: 'pip'` (trong `setup-python`) hoặc `actions/cache` | Lưu lại các gói thư viện đã tải để những lần chạy CI sau cài đặt nhanh hơn nhiều. |
| **Điều kiện chạy** | `if: always()` / `if: failure()` | Kiểm soát việc có chạy một step hay không dựa trên kết quả bước trước (ví dụ luôn xuất báo cáo log kể cả khi test fail). |

---

### 1.3. Những bước kiểm tra chuẩn trong một CI Pipeline

Khi đẩy code lên dự án, một quy trình CI chuẩn thường kiểm tra lần lượt từ nhẹ đến nặng:

1. **Linting & Formatting (`ruff`, `flake8`, `black`):** Kiểm tra lỗi cú pháp, biến thừa, chuẩn định dạng code (PEP8). Chạy cực nhanh nên thường đặt đầu tiên để bắt lỗi sớm.
2. **Unit Test & Integration Test (`pytest`, `unittest`):** Chạy bộ kiểm thử tự động để chắc chắn code mới hoạt động đúng và không làm hỏng tính năng cũ (Regression).
3. **Kiểm tra cấu trúc / Dữ liệu (Đặc trưng MLOps):**
   Khác với phần mềm truyền thống chỉ test code, **CI cho Machine Learning / MLOps** thường bổ sung thêm:
   - **Data Validation:** Kiểm tra dữ liệu mẫu có đúng schema, thiếu cột hoặc sai kiểu dữ liệu không.
   - **Smoke Test mô hình:** Chạy thử pipeline huấn luyện hoặc suy luận trên một tập dữ liệu siêu nhỏ (vài dòng) để đảm bảo không lỗi shape/tensor trước khi tốn tài nguyên train thật.

---

### 1.4. Ví dụ một file CI hoàn chỉnh (`.github/workflows/ci.yml`)

Ghép toàn bộ các thành phần ở trên lại, ta có một file CI tiêu chuẩn cho dự án Python/ML:

```yaml
name: Python CI Pipeline

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

permissions:
  contents: read

jobs:
  lint-and-test:
    name: Lint & Unit Tests
    runs-on: ubuntu-latest

    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'
          cache: 'pip'

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install ruff pytest

      - name: Check code style (Lint)
        run: ruff check .

      - name: Run unit tests
        run: pytest -v
```

> **Mẹo thực tế (Branch Protection):** Để CI thực sự phát huy tác dụng trong làm việc nhóm, hãy bật **Branch Protection Rule** trên nhánh `main` của GitHub và yêu cầu *Require status checks to pass before merging* — khi đó mọi Pull Request bị `Failed ❌` ở CI sẽ tự động bị chặn không cho merge!

---

## 2. CD — Continuous Delivery / Continuous Deployment

Nếu **CI** trả lời câu hỏi *"Code mới có chạy đúng và an toàn không?"*, thì **CD** trả lời câu hỏi tiếp theo: **"Làm sao đưa sản phẩm vừa kiểm tra xong ra cho người dùng thật sử dụng một cách tự động và ít rủi ro nhất?"**

> **Ví dụ dễ hình dung (Quán trà sữa):**
> - **CI** giống như kiểm tra nguyên liệu và pha thử xem ly nước có đúng công thức, không bị hỏng hay không.
> - **CD** giống như đóng nắp, dán tem và mang ly nước đó ra giao tận tay khách hàng.

![Luồng hoạt động của CD: Delivery vs Deployment](./assets/CD_Workflow.png)

---

### 2.1. Phân biệt 2 chữ "D" hay gây nhầm lẫn nhất

Nhiều người hay rối vì CD có tận 2 nghĩa. Thực ra chúng chỉ khác nhau **đúng 1 nút bấm**:

| Khái niệm | Cách hoạt động | Khi nào dùng? |
|---|---|---|
| **Continuous Delivery** *(Phân phối liên tục)* | Code pass CI $\rightarrow$ Tự động đóng gói & đẩy lên môi trường nháp (**Staging**) $\rightarrow$ **Con người bấm nút duyệt thủ công** rồi mới lên bản thật (**Production**). | Hệ thống quan trọng (ngân hàng, y tế, mô hình AI lớn) cần người kiểm tra lần cuối hoặc chờ đúng giờ phát hành. |
| **Continuous Deployment** *(Triển khai liên tục)* | Code pass CI $\rightarrow$ **Tự động 100%** đẩy thẳng lên bản thật (**Production**) mà không cần ai bấm nút. | Web app cập nhật nhanh, startup, hoặc các trang cá nhân/demo (như đẩy lên Streamlit Cloud, Hugging Face Spaces). |

---

### 2.2. Quy trình CD hoạt động qua 4 bước cốt lõi

Một pipeline CD thực tế gần như luôn đi theo đúng 4 bước nối tiếp sau CI:

1. **Chờ CI báo xanh (`needs: test`) & đúng nhánh chính:**
   CD không bao giờ chạy nếu CI còn đỏ, và thường chỉ kích hoạt khi code đã được gộp vào nhánh `main` (không deploy các nhánh nháp/PR đang sửa dở).
2. **Đóng gói sản phẩm (Build / Package):**
   Gom code + thư viện + file model AI (`.pkl`, `.pt`, `.onnx`) thành một gói thống nhất (thường gọi là **Artifact** hoặc **Docker Image**) để đảm bảo *"chạy được trên máy mình thì lên server cũng chạy y hệt"*.
3. **Đẩy lên môi trường chạy (Deploy):**
   GitHub Actions dùng chìa khóa bảo mật lưu trong **GitHub Secrets** (ví dụ `HF_TOKEN`, `AWS_ACCESS_KEY`) để tự đăng nhập vào server/cloud thay cho lập trình viên và cập nhật phiên bản mới.
4. **Kiểm tra sau triển khai (Health Check) & Quay lui (Rollback):**
   Hệ thống tự gọi thử một yêu cầu kiểm tra xem ứng dụng có khởi động thành công không (ví dụ trả về `200 OK`). Nếu phát hiện lỗi bất ngờ, chuyển ngược lại phiên bản cũ đang chạy ổn định (**Rollback**).

---

### 2.3. Giải nghĩa nhanh các thuật ngữ CD hay gặp

| Thuật ngữ | Giải thích đơn giản 1 dòng |
|---|---|
| **Artifact / Docker Image** | "Hộp thành phẩm" chứa sẵn code, môi trường và model để đem đi chạy ở bất kỳ server nào. |
| **Staging** | Môi trường thử nghiệm có cấu hình giống hệt bản thật để chạy kiểm tra lần cuối trước khi mở cho người dùng. |
| **Production (Prod)** | Môi trường chạy thật — nơi người dùng cuối đang truy cập hằng ngày. |
| **Secrets** | Két sắt lưu mật khẩu/API token trên GitHub, giúp script CD đăng nhập vào server mà không lộ key trong code. |
| **Health Check** | Bài kiểm tra nhanh ngay sau khi deploy xem app/API có "sống" và phản hồi bình thường không. |
| **Rollback** | Nút "Ctrl+Z" đưa hệ thống quay về phiên bản cũ ngay lập tức khi bản mới bị lỗi. |

*(Lưu ý: Để quá trình cập nhật trên **Production** không làm gián đoạn người dùng, đội ngũ kỹ thuật sẽ áp dụng các chiến lược triển khai như **Canary**, **Blue/Green**, hoặc **Shadow Deployment** đã giới thiệu ở phần mở đầu.)*

---

### 2.4. Viết CD chung file hay tách riêng file với CI?

Trong thực tế **cả 2 cách đều hợp lệ**, tùy vào độ lớn của dự án:

| Cách tổ chức | Cách nối CI $\rightarrow$ CD | Ưu điểm & Khi nào nên dùng |
|---|---|---|
| **Viết chung 1 file** *(vd: `ci-cd.yml`)* | Dùng `needs: test` trên job `deploy` | Gọn nhẹ, nhìn phát thấy ngay toàn bộ luồng. Phù hợp với dự án vừa/nhỏ hoặc repo cá nhân. |
| **Tách 2 file riêng** *(`ci.yml` và `cd.yml`)* | Dùng `on: workflow_run` (nghe `ci.yml` chạy xong), hoặc `on: push: tags: ['v*']`, hoặc `workflow_dispatch` | Phân tách rõ quyền hạn (`ci.yml` chỉ đọc, `cd.yml` mới đụng vào `secrets`/server). Phù hợp với dự án lớn có nhiều môi trường (`staging`, `prod`). |

Ví dụ khi tách riêng file `.github/workflows/cd.yml` để chỉ chạy sau khi `Python CI Pipeline` thành công:

```yaml
on:
  workflow_run:
    workflows: ["Python CI Pipeline"]
    types: [completed]
    branches: [main]

jobs:
  deploy:
    if: ${{ github.event.workflow_run.conclusion == 'success' }}
    runs-on: ubuntu-latest
    # ... các bước deploy ...
```

---

### 2.5. Một số cú pháp hay dùng trong CD

| Tính năng | Cú pháp | Ý nghĩa |
|---|---|---|
| **Chờ CI pass mới chạy** | `needs: [test]` *(chung file)* hoặc `on: workflow_run:` *(tách file)* | Đảm bảo tuyệt đối không deploy code lỗi. |
| **Khóa nhánh triển khai** | `if: github.ref == 'refs/heads/main'` | Chỉ deploy từ nhánh chính `main`, bỏ qua nhánh phụ/PR. |
| **Môi trường & Duyệt tay** | `environment: production` | Gắn job vào môi trường trên GitHub; có thể cài **Required Reviewers** để buộc có người bấm duyệt trước khi deploy (*Continuous Delivery*). |
| **Chống deploy đè nhau** | `concurrency: { group: deploy-prod, cancel-in-progress: false }` | Nếu 2 người push sát giờ nhau, bản sau phải xếp hàng đợi bản trước deploy xong (không hủy ngang làm hỏng server). |
| **Truyền gói build giữa các job** | `actions/upload-artifact` & `actions/download-artifact` | Vì mỗi job chạy trên một máy ảo riêng, cần upload file build/model từ job `build` rồi tải lại ở job `deploy`. |
| **Deploy theo bản phát hành** | `on: push: tags: ['v*']` hoặc `workflow_dispatch:` | Chỉ deploy khi lập trình viên gắn tag phiên bản (vd `v1.0.0`) hoặc chủ động bấm nút chạy tay. |
| **Xác thực Server / Cloud** | `${{ secrets.KEY }}` hoặc `permissions: { id-token: write }` | Dùng token/SSH key trong Secrets (hoặc OIDC không cần mật khẩu cứng) để đăng nhập lên Hugging Face, AWS, GCP. |

---

### 2.6. Đọc hiểu 1 đoạn YAML CD thực tế (GitHub Actions)

Dưới đây là ví dụ viết chung file (ghép job **CD** chạy nối tiếp ngay sau job **CI** `test`) để đẩy ứng dụng lên Hugging Face Spaces:

```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      # ... Các bước kiểm tra CI (checkout, setup Python, pytest) ...

  deploy:
    needs: test                                    # (1) Chỉ chạy khi job 'test' ở trên Passed
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'            # (2) Chỉ deploy khi push/merge vào nhánh main
    environment: production                        # (3) Gắn môi trường (có thể bật duyệt tay trên GitHub)

    steps:
      - name: Checkout code
        uses: actions/checkout@v4
        with:
          fetch-depth: 0                           # Lấy đầy đủ lịch sử git để push sang server đích

      - name: Deploy to Hugging Face Spaces
        env:
          HF_TOKEN: ${{ secrets.HF_TOKEN }}        # (4) Lấy token bảo mật từ GitHub Secrets
          HF_SPACE: ${{ secrets.HF_SPACE_NAME }}
        run: |
          git push --force https://user:$HF_TOKEN@huggingface.co/spaces/$HF_SPACE HEAD:main
```

Nhìn lại 4 điểm mấu chốt trong đoạn YAML trên là bạn đã nắm được bản chất CD:
- `needs: test` $\rightarrow$ Cửa chặn an toàn nối từ CI sang CD.
- `if: github.ref == 'refs/heads/main'` $\rightarrow$ Chặn không cho các nhánh phụ/PR vô tình đẩy lên bản thật.
- `environment: production` $\rightarrow$ Đánh dấu đích triển khai (nếu bật *Required Reviewers* trên GitHub thì đây chính là nơi chuyển từ Continuous Deployment sang Continuous Delivery).
- `${{ secrets.HF_TOKEN }}` $\rightarrow$ Cấp quyền tự động cho máy ảo Runner đẩy sản phẩm lên nền tảng hosting.

---

### 2.7. Điểm khác biệt của CD trong MLOps

Trong phần mềm web thông thường, CD chỉ triển khai **Code**. Trong **MLOps**, một sản phẩm AI gồm **Code + Model + Data**, nên CD thường đi kèm thêm:
- **Model Registry (ví dụ MLflow):** Thay vì nhét file model nặng hàng GB vào Git, bước CD sẽ tự tải phiên bản model mới nhất đã được gắn nhãn `Production` từ Model Registry rồi đóng gói vào API (FastAPI/Docker).
- **Kết nối với CT (Continuous Training):** Khi dữ liệu thực tế thay đổi làm mô hình cũ giảm độ chính xác (Data Drift), hệ thống (như Airflow/Jenkins) sẽ tự động huấn luyện lại mô hình mới (**CT**), lưu vào MLflow, rồi kích hoạt lại vòng **CD** để cập nhật mô hình mới lên phục vụ người dùng.

