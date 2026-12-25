# Giới thiệu về LangChain

Khi xây dựng một ứng dụng AI sử dụng Mô hình Ngôn ngữ Lớn (LLM) như Chatbot, hệ thống hỏi đáp tài liệu (RAG) hay AI Agent, việc chỉ gọi API của mô hình là chưa đủ — ta còn phải quản lý Prompt, phân tích đầu ra (Output), kết nối dữ liệu ngoài, bộ nhớ hội thoại và nhiều công cụ khác.

**LangChain** là một framework mã nguồn mở giúp chuẩn hoá và lắp ghép các thành phần đó thành một quy trình hoàn chỉnh. Nhờ LangChain, bạn có thể dễ dàng xây dựng ứng dụng LLM có cấu trúc và **chuyển đổi linh hoạt giữa các nhà cung cấp mô hình** (OpenAI, HuggingFace, Gemini,...) mà không phải viết lại toàn bộ mã nguồn.

### Hệ sinh thái LangChain

LangChain không chỉ là một thư viện đơn lẻ mà được tổ chức thành một hệ sinh thái gồm nhiều tầng rõ ràng:

![Hệ sinh thái LangChain](./assets/langchain-ecosystem.png)

| Tầng / Thành phần | Vai trò ngắn gọn |
|---|---|
| **LangChain-Core** | Lớp lõi chứa các giao diện trừu tượng cơ bản (`Prompt`, `OutputParser`, `Model`) và **LCEL** (*LangChain Expression Language*) để ghép nối các bước xử lý. |
| **LangChain-Community** *(và các gói đối tác như `langchain-openai`, `langchain-huggingface`)* | Kho tích hợp với bên thứ ba, gồm 3 nhóm chính: **Model I/O** (mô hình, prompt, parser), **Retrieval** (đọc tài liệu, vector store), và **Agent Tooling** (công cụ cho Agent). |
| **LangChain** | Chứa các kiến trúc cấp cao như **Chains**, **Agents**, và **Agent Executors** để điều phối luồng suy luận. |
| **Templates & LangServe** | Cung cấp mẫu ứng dụng tham khảo (**Templates**) và hỗ trợ đóng gói Chain thành **REST API** (**LangServe**) để triển khai ra môi trường thực tế. |
| **LangSmith** | Nền tảng quan sát và kiểm thử (**Observability**): theo dõi log chạy thực tế (Tracing/Monitoring), đánh giá chất lượng (Evaluation) và gỡ lỗi (Debugging) cho ứng dụng LLM. |
