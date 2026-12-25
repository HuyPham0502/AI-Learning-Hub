"""Mini-Project: Chatbot Hỏi-Đáp PDF (RAG cơ bản) với LangChain, ChromaDB và Gradio.

Chạy ứng dụng:
    python lessons/agent/00_Langchain/exercise_code.py
"""

import os
import tempfile

import gradio as gr
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_huggingface import HuggingFaceEmbeddings, HuggingFacePipeline
from langchain_text_splitters import RecursiveCharacterTextSplitter


# ---------------------------------------------------------------------------
# 1. Khởi tạo Embedding Model & LLM (dùng chung trong suốt phiên chạy)
# ---------------------------------------------------------------------------
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


def load_llm():
    """Khởi tạo LLM cho RAG Chain.

    - Nếu có biến môi trường OPENAI_API_KEY (và đã cài langchain-openai): dùng ChatOpenAI.
    - Mặc định: dùng mô hình mã nguồn mở nhẹ trên HuggingFace qua HuggingFacePipeline
      (có thể đổi sang 'microsoft/phi-2' qua biến môi trường LLM_MODEL_NAME nếu có GPU).
    """
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

    from transformers import AutoModelForCausalLM, AutoModelForSeq2SeqLM, AutoTokenizer, pipeline

    # Mặc định dùng flan-t5-base (~250M tham số, chạy ổn ngay trên CPU để thực hành RAG)
    # Có thể đặt LLM_MODEL_NAME="microsoft/phi-2" nếu máy có GPU
    model_name = os.getenv("LLM_MODEL_NAME", "google/flan-t5-base")
    tokenizer = AutoTokenizer.from_pretrained(model_name)

    if "t5" in model_name.lower():
        model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        task = "text2text-generation"
    else:
        model = AutoModelForCausalLM.from_pretrained(model_name, low_cpu_mem_usage=True)
        task = "text-generation"

    hf_pipe = pipeline(
        task=task,
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=256,
    )
    return HuggingFacePipeline(pipeline=hf_pipe)


llm = load_llm()

# Trạng thái lưu retriever hiện tại sau khi người dùng upload & xử lý PDF
app_state = {
    "retriever": None,
    "rag_chain": None,
    "chroma_dir": None,
}


# ---------------------------------------------------------------------------
# 2. Prompt Template & Hàm ghép ngữ cảnh cho RAG
# ---------------------------------------------------------------------------
RAG_PROMPT = ChatPromptTemplate.from_template(
    """Bạn là trợ lý AI hỗ trợ đọc hiểu tài liệu.
Chỉ sử dụng các thông tin trong phần Ngữ cảnh dưới đây để trả lời câu hỏi một cách ngắn gọn, chính xác.
Nếu Ngữ cảnh không chứa thông tin cần thiết, hãy trả lời: "Tài liệu không đề cập đến thông tin này."

Ngữ cảnh:
{context}

Câu hỏi: {question}
Trả lời:"""
)


def format_docs(docs):
    """Ghép nội dung các Document truy xuất được thành một chuỗi ngữ cảnh."""
    return "\n\n".join(doc.page_content for doc in docs)


# ---------------------------------------------------------------------------
# 3. Pipeline Indexing: PDF -> Splitter -> Embedding -> ChromaDB -> RAG Chain
# ---------------------------------------------------------------------------
def process_pdf(pdf_file):
    if pdf_file is None:
        return "⚠️ Vui lòng chọn một file PDF trước khi xử lý."

    # Bước 1: Document Loader (hỗ trợ cả đường dẫn str ở Gradio 4+/5+ lẫn object .name)
    pdf_path = pdf_file if isinstance(pdf_file, str) else pdf_file.name
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    # Bước 2: Text Splitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    chunks = splitter.split_documents(docs)

    # Bước 3: Lưu Embedding vào ChromaDB (tạo thư mục tạm riêng cho mỗi file mới)
    persist_dir = tempfile.mkdtemp(prefix="chroma_rag_")
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_dir,
    )

    # Bước 4: Tạo Retriever & ghép LCEL RAG Chain bằng toán tử |
    retriever = vector_db.as_retriever(search_kwargs={"k": 3})
    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )

    app_state["retriever"] = retriever
    app_state["rag_chain"] = rag_chain
    app_state["chroma_dir"] = persist_dir

    return (
        f"✅ Đã xử lý thành công!\n"
        f"- Số trang PDF: {len(docs)}\n"
        f"- Số đoạn (chunks) đã lưu vào ChromaDB: {len(chunks)}"
    )


# ---------------------------------------------------------------------------
# 4. Hàm xử lý hỏi-đáp & trích dẫn trang nguồn
# ---------------------------------------------------------------------------
def answer_question(message, history):
    history = list(history or [])
    if not message.strip():
        return history, ""

    if app_state["rag_chain"] is None:
        reply = "⚠️ Bạn cần tải lên file PDF và nhấn **Xử lý tài liệu** trước khi đặt câu hỏi."
        history.append({"role": "user", "content": message})
        history.append({"role": "assistant", "content": reply})
        return history, ""

    # Truy xuất nguồn để hiển thị trích dẫn trang
    source_docs = app_state["retriever"].invoke(message)
    pages = sorted({doc.metadata.get("page", 0) + 1 for doc in source_docs})
    citations = ", ".join(f"Trang {p}" for p in pages)

    # Chạy RAG Chain
    answer = app_state["rag_chain"].invoke(message)
    full_reply = f"{answer}\n\n---\n📄 *Nguồn tham chiếu: {citations}*"

    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": full_reply})
    return history, ""


# ---------------------------------------------------------------------------
# 5. Giao diện Web tương tác bằng Gradio
# ---------------------------------------------------------------------------
with gr.Blocks(title="RAG Chatbot — LangChain & ChromaDB") as demo:
    gr.Markdown(
        "# 📚 Chatbot Hỏi–Đáp Tài Liệu PDF (RAG Cơ Bản)\n"
        "Sử dụng **LangChain (LCEL)** + **ChromaDB** + **Gradio**."
    )

    with gr.Row():
        with gr.Column(scale=1):
            pdf_input = gr.File(label="1. Tải lên file PDF", file_types=[".pdf"])
            process_btn = gr.Button("⚙️ Xử lý tài liệu", variant="primary")
            status_box = gr.Textbox(
                label="Trạng thái lập chỉ mục (ChromaDB)",
                interactive=False,
                lines=4,
            )

        with gr.Column(scale=2):
            chatbot = gr.Chatbot(
                label="2. Hỏi–Đáp với tài liệu",
                height=420,
                type="messages",
            )
            msg_input = gr.Textbox(
                label="Nhập câu hỏi của bạn",
                placeholder="Ví dụ: Tài liệu này nói về chủ đề gì?",
            )
            with gr.Row():
                send_btn = gr.Button("🚀 Gửi câu hỏi", variant="primary")
                clear_btn = gr.Button("🗑️ Xóa lịch sử")

    process_btn.click(fn=process_pdf, inputs=[pdf_input], outputs=[status_box])
    send_btn.click(
        fn=answer_question,
        inputs=[msg_input, chatbot],
        outputs=[chatbot, msg_input],
    )
    msg_input.submit(
        fn=answer_question,
        inputs=[msg_input, chatbot],
        outputs=[chatbot, msg_input],
    )
    clear_btn.click(fn=lambda: [], outputs=[chatbot])


if __name__ == "__main__":
    demo.launch()
