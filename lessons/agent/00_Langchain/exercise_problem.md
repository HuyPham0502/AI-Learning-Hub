# Mini-Project: Xây dựng Chatbot Hỏi–Đáp PDF (RAG cơ bản) với LangChain, ChromaDB & Gradio

## 1. Mục tiêu bài tập

Áp dụng toàn bộ 7 thành phần lý thuyết vừa học trong bài **LangChain** để xây dựng một ứng dụng **RAG (Retrieval-Augmented Generation)** hoàn chỉnh có giao diện web tương tác bằng **Gradio**:

```text
[Upload PDF] ─► PyPDFLoader ─► RecursiveCharacterTextSplitter ─► HuggingFaceEmbeddings ─► ChromaDB
                                                                                              │
[Câu hỏi User] ──────────────────────► Retriever (top-k) ──► PromptTemplate ──► LLM ──► [Trả lời + Trích nguồn]
```

## 2. Yêu cầu chức năng

1. **Nạp & lập chỉ mục tài liệu PDF:**
   - Cho phép người dùng tải lên một file `.pdf` bất kỳ từ giao diện Gradio.
   - Đọc nội dung bằng `PyPDFLoader`, tách thành các đoạn nhỏ với `RecursiveCharacterTextSplitter` (`chunk_size=500`, `chunk_overlap=50`).
   - Mã hóa văn bản bằng `HuggingFaceEmbeddings` (`sentence-transformers/all-MiniLM-L6-v2`) và lưu vào **ChromaDB**.
2. **Xây dựng RAG Chain bằng LCEL (`|`):**
   - Dùng `chroma_db.as_retriever(search_kwargs={"k": 3})` để truy xuất top 3 đoạn liên quan nhất.
   - Thiết kế `PromptTemplate` hướng dẫn LLM **chỉ trả lời dựa trên ngữ cảnh được cung cấp**, tránh bịa thông tin.
   - Ghép `retriever` + `prompt` + `llm` + `StrOutputParser()` thành một Chain duy nhất bằng toán tử `|`.
3. **Giao diện người dùng bằng Gradio:**
   - Khu vực bên trái: Upload file PDF và nút **"Xử lý tài liệu"** kèm trạng thái thông báo số trang / số chunk đã lập chỉ mục.
   - Khu vực bên phải: Khung hội thoại hỏi–đáp, hiển thị câu trả lời kèm **số trang PDF tham chiếu** (lấy từ `metadata`).

## 3. Cài đặt thư viện & Cách chạy

Cài đặt các gói cần thiết (khuyến nghị cài trong môi trường ảo):

```bash
pip install langchain langchain-core langchain-community langchain-text-splitters \
            langchain-huggingface langchain-chroma chromadb pypdf \
            sentence-transformers transformers torch gradio
```

*(Tuỳ chọn: nếu máy không có GPU và muốn chạy nhanh qua OpenAI API thay vì model local, cài thêm `pip install langchain-openai` và đặt biến môi trường `OPENAI_API_KEY`.)*

Chạy ứng dụng từ thư mục gốc của dự án:

```bash
python lessons/agent/00_Langchain/exercise_code.py
```

Sau khi chạy, mở đường dẫn cục bộ (thường là `http://127.0.0.1:7860`) do Gradio hiển thị trên trình duyệt để trải nghiệm!
