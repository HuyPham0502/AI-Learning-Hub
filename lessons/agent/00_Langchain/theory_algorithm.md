# Hướng dẫn sử dụng LangChain (Model I/O cơ bản)

LangChain hỗ trợ tương tác với rất nhiều **Providers** (nhà cung cấp mô hình ngôn ngữ lớn), trong đó 2 provider phổ biến nhất là **OpenAI** (gọi qua API) và **HuggingFace** (chạy mô hình mã nguồn mở). Trong bài này, chúng ta sẽ sử dụng **HuggingFace** làm provider chính để thao tác với LangChain.

### Khởi tạo mô hình từ HuggingFace và kết nối với LangChain

Để đưa một mô hình từ thư viện `transformers` của HuggingFace vào LangChain, ta cần 3 bước: tải **Model + Tokenizer**, gom vào `pipeline` sinh văn bản, rồi bọc lại bằng **`HuggingFacePipeline`** của LangChain:

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, pipeline
from langchain_huggingface import HuggingFacePipeline

model_name = "microsoft/phi-2"

# Cấu hình lượng tử hóa 4-bit (NF4) để giảm dung lượng VRAM (yêu cầu có GPU/CUDA)
nf4_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.bfloat16,
)

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    quantization_config=nf4_config,
    low_cpu_mem_usage=True,
)

# Tạo pipeline sinh văn bản từ HuggingFace
hf_pipe = pipeline(
    task="text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=256,
    temperature=0.2,   # Giảm temperature để câu trả lời ít ngẫu nhiên và ổn định hơn
    do_sample=True,
)

# Bọc vào wrapper của LangChain để dùng chung với PromptTemplate, OutputParser,...
llm = HuggingFacePipeline(pipeline=hf_pipe)
```

> **Giải thích nhanh:**
> - **Lượng tử hóa 4-bit (NF4 - NormalFloat 4-bit):** Nén trọng số của mô hình `microsoft/phi-2` xuống 4-bit giúp mô hình nhẹ hơn đáng kể, có thể chạy được trên máy có GPU cấu hình vừa và nhỏ.
> - **Lưu ý về tính ngẫu nhiên:** Khi gọi LLM trực tiếp, câu trả lời có thể thay đổi ở mỗi lần chạy do cơ chế lấy mẫu ngẫu nhiên (kiểm soát bằng `temperature`, `do_sample`). Bên cạnh việc hạ `temperature`, ta cần định dạng câu hỏi rõ ràng và nhất quán — đó là lúc **Prompt Template** phát huy tác dụng.

---

### 1. LangChain Prompt Template

**Template** được hiểu đơn giản là một khung tin nhắn có sẵn chỗ trống (biến) để chèn dữ liệu của người dùng vào. Một template tốt thường chứa: **Instructions** (chỉ dẫn vai trò/nhiệm vụ), **few-shot examples** (ví dụ mẫu), **ngữ cảnh (context)** và **câu hỏi cụ thể**. Nhờ đó, prompt được chuẩn hóa, tái sử dụng dễ dàng và giúp mô hình trả lời đúng trọng tâm, nhất quán hơn.

LangChain hỗ trợ nhiều loại template, trong đó 2 loại phổ biến nhất là:
- **`PromptTemplate`:** Dùng để tạo một chuỗi prompt văn bản đơn (phù hợp với bài toán hỏi–đáp độc lập hoặc mô hình Completion).
- **`ChatPromptTemplate`:** Dùng để tạo danh sách tin nhắn hội thoại theo vai trò gồm `system` (thiết lập hành vi), `user` / `human` (người dùng) và `assistant` / `ai` (mô hình). Rất phù hợp cho các ứng dụng **Chatbot**.

**Ví dụ sử dụng `PromptTemplate`:**

```python
from langchain_core.prompts import PromptTemplate

prompt_template = PromptTemplate.from_template(
    """Instruct: {prompt}
Output:"""
)

user_prompt = "Who is the first president of the USA?"
formatted_prompt = prompt_template.format(prompt=user_prompt)
print(formatted_prompt)
```

*(Lưu ý: Mỗi dòng mô hình mã nguồn mở có quy ước thẻ prompt riêng — ví dụ họ Mistral/Llama-2 dùng `<s>[INST]{prompt}[/INST]</s>`, còn `Phi-2` dùng cặp `Instruct: ... / Output:`. Dùng `PromptTemplate` giúp ta cố định chuẩn khung này mà chỉ cần thay phần `{prompt}`.)*

**Ví dụ sử dụng `ChatPromptTemplate`:**

```python
from langchain_core.prompts import ChatPromptTemplate

messages = [
    ("system", "You are a helpful assistant. Your name is {bot_name}."),
    ("user", "Hi!!!"),
    ("assistant", "Hello, how can I help you today?"),
    ("user", "{user_input}"),
]

chat_template = ChatPromptTemplate.from_messages(messages)

formatted_messages = chat_template.format_messages(
    bot_name="AI Buddy",
    user_input="Do you know a beefsteak recipe?",
)
print(formatted_messages)
```

> **Mẹo nhỏ:** `.format(...)` trả về một chuỗi `str` thuần túy, còn `.format_messages(...)` (hoặc `.invoke(...)`) trả về danh sách các đối tượng Message (`SystemMessage`, `HumanMessage`, `AIMessage`) để truyền thẳng vào các Chat Model.

---

### 2. OutputParser

Mặc định LLM luôn trả về văn bản tự do (plain text), rất khó để code phía sau trích xuất dữ liệu (như lưu vào database hay trả về API). **`OutputParser`** giúp ép và chuyển đổi đầu ra của LLM thành một cấu trúc dữ liệu chuẩn (như `JSON`, `List`, hoặc đối tượng Python).

Một OutputParser thường hoạt động qua **2 phương thức cốt lõi**:
- **`get_format_instructions()`:** Trả về một đoạn chỉ dẫn bằng chữ (ví dụ: *"Hãy trả về đúng định dạng JSON gồm các trường sau..."*) để chèn vào Prompt nhắc LLM tuân theo.
- **`parse(text)`:** Nhận chuỗi văn bản phản hồi từ LLM và phân tích (parse) thành cấu trúc dữ liệu đích (như `dict` / JSON).

**Ví dụ định dạng phản hồi của mô hình thành JSON với Pydantic và `JsonOutputParser`:**

```python
from pydantic import BaseModel, Field
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate

# 1. Định nghĩa cấu trúc JSON mong muốn bằng Pydantic
class Joke(BaseModel):
    setup: str = Field(description="Question to set up a joke")
    punchline: str = Field(description="Answer to resolve the joke")

# 2. Khởi tạo JsonOutputParser dựa trên schema Joke
parser = JsonOutputParser(pydantic_object=Joke)

# 3. Xem chuỗi chỉ dẫn định dạng tự động sinh ra để nhúng vào Prompt
format_instructions = parser.get_format_instructions()
print(format_instructions)

prompt = PromptTemplate(
    template="Answer the user query.\n{format_instructions}\n{query}\n",
    input_variables=["query"],
    partial_variables={"format_instructions": format_instructions},
)

# 4. Giả sử LLM trả về chuỗi JSON hợp lệ -> dùng parser.parse() để chuyển thành dict Python
raw_llm_output = '{"setup": "Why do programmers prefer dark mode?", "punchline": "Because light attracts bugs!"}'
parsed_result = parser.parse(raw_llm_output)
print(parsed_result["punchline"])
```

> **Lưu ý về phiên bản Pydantic:** Ở các tài liệu LangChain cũ (v0.1–v0.2), bạn sẽ hay thấy cú pháp `from langchain_core.pydantic_v1 import BaseModel, Field` để đảm bảo tương thích ngược trong giai đoạn chuyển giao từ Pydantic v1 sang v2. Từ **LangChain v0.3 trở đi**, `langchain_core.pydantic_v1` đã bị loại bỏ/deprecated — bạn nên import trực tiếp từ `pydantic` (`from pydantic import BaseModel, Field`) như ví dụ trên để chạy ổn định trên các phiên bản mới.

---

### 3. Chain với LCEL (Nối các bước bằng toán tử `|`)

Thay vì phải gọi rời rạc từng bước (`prompt.format(...)` $\rightarrow$ `llm.invoke(...)` $\rightarrow$ `parser.parse(...)`), LangChain giới thiệu **LCEL (LangChain Expression Language)** cho phép ghép các thành phần lại thành một chuỗi xử lý liền mạch (**Chain**) bằng toán tử pipe **`|`**.

Cơ chế hoạt động rất trực quan: **đầu ra của thành phần bên trái sẽ tự động trở thành đầu vào của thành phần bên phải** (tương tự đường ống `|` trong Linux).

```text
Input (dict)  ──►  prompt  ──►  llm  ──►  parser  ──►  Output (JSON / dict)
```

**Ví dụ ghép `prompt`, `llm` và `parser` từ các phần trên thành một Chain:**

```python
# Nối 3 thành phần thành 1 Chain duy nhất bằng toán tử |
chain = prompt | llm | parser

# Chạy toàn bộ quy trình chỉ với 1 lệnh .invoke()
result = chain.invoke({"query": "Tell me a short programming joke."})
print(result)
```

> **Mẹo nhớ nhanh:** Mọi thành phần nối được bằng `|` đều là một **`Runnable`**, nên bất kỳ `chain` nào tạo ra cũng tự động hỗ trợ sẵn 3 cách gọi chuẩn:
> - `chain.invoke(input)`: Chạy 1 đầu vào và trả về kết quả cuối cùng.
> - `chain.batch([input_1, input_2])`: Chạy song song nhiều đầu vào cùng lúc.
> - `chain.stream(input)`: Trả kết quả dần dần theo từng token (dùng cho hiệu ứng gõ chữ trên Chatbot).

### 4. Document Loader (Đọc dữ liệu từ nhiều định dạng)

Trong thực tế, dữ liệu thường tồn tại dưới nhiều định dạng khác nhau (PDF, CSV, TXT, HTML/Web, JSON, SQL,...). Mỗi định dạng có cách trích xuất riêng, vì vậy LangChain cung cấp hệ thống **Document Loader** giúp chuẩn hóa tất cả về cùng một định dạng đối tượng **`Document`**.

![Đa dạng dữ liệu](./assets/various_data_format.png)

Một số Document Loader thường gặp trong `langchain_community.document_loaders`:
- `PyPDFLoader`: Đọc file PDF (tách mặc định mỗi trang thành 1 `Document`).
- `TextLoader` / `CSVLoader`: Đọc file văn bản `.txt` hoặc bảng `.csv`.
- `WebBaseLoader`: Tải và trích xuất nội dung chữ từ đường dẫn website (URL).

Trong bài học này, chúng ta làm quen với dạng PDF bằng `PyPDFLoader`:

```python
from langchain_community.document_loaders import PyPDFLoader

file_path = "path/to/your_file.pdf"   # Có thể là đường dẫn file cục bộ hoặc URL
pdf_loader = PyPDFLoader(file_path)
docs = pdf_loader.load()

print("Số trang PDF:", len(docs))
print("Nội dung trang đầu:", docs[0].page_content[:200])
print("Metadata trang đầu:", docs[0].metadata)  # Chứa 'source' và số trang 'page'
```

> **Cấu trúc của mỗi đối tượng `Document`:** Luôn gồm 2 phần — **`page_content`** (chuỗi văn bản đã trích xuất) và **`metadata`** (thông tin phụ như tên file, số trang, rất hữu ích khi cần trích dẫn nguồn câu trả lời).

**Vấn đề đặt ra sau khi load dữ liệu:**
Nhiều tài liệu (như sách PDF, báo cáo dài) chứa lượng nội dung rất lớn. Ta không thể đưa thẳng toàn bộ vào LLM vì mỗi mô hình đều có giới hạn **Context Window** (số lượng input tokens tối đa, thường quy định qua các tham số như `max_length`, `max_token_len`,...). Nếu đầu vào vượt quá giới hạn này, mô hình sẽ báo lỗi hoặc tự động cắt bỏ phần dư `[0:max_token_len]`, làm mất hoàn toàn ngữ cảnh phía sau. Đó là lý do ta cần **Text Splitter**.

---

### 5. Text Splitter (Chia nhỏ văn bản)

**Text Splitter** là kỹ thuật chia các `Document` dài thành nhiều đoạn nhỏ gọi là **chunk** theo kích thước hoặc cấu trúc logic nhất định, giúp vừa vặn với giới hạn token của mô hình và tăng độ chính xác khi tìm kiếm ngữ cảnh (trong RAG).

#### 2 tham số quan trọng nhất của Splitter
- **`chunk_size`:** Kích thước tối đa của mỗi đoạn (tính theo số ký tự hoặc số token).
- **`chunk_overlap`:** Số ký tự/token **gối đầu (trùng lặp)** giữa 2 chunk liền kề. Phần gối đầu này giúp giữ liền mạch ngữ cảnh, tránh trường hợp một câu quan trọng bị cắt đôi ngay ranh giới làm mất nghĩa.

#### Các loại Splitter phổ biến trong LangChain (`langchain_text_splitters`)

| Loại Splitter | Cách hoạt động | Khi nào nên dùng |
|---|---|---|
| **`RecursiveCharacterTextSplitter`** *(Khuyên dùng nhất)* | Cắt đệ quy theo thứ tự ưu tiên dấu ngắt: đoạn (`\n\n`) $\rightarrow$ dòng (`\n`) $\rightarrow$ dấu cách (` `) $\rightarrow$ ký tự (`""`). | Hầu hết các văn bản thông thường (PDF, báo cáo, bài viết) vì giữ được sự trọn vẹn của đoạn và câu tốt nhất. |
| **`CharacterTextSplitter`** | Chỉ cắt theo đúng 1 ký tự phân tách cố định (mặc định `\n\n`). | Văn bản có cấu trúc đơn giản, đều nhau. |
| **`TokenTextSplitter`** | Đếm và cắt chính xác theo số **token** (thay vì ký tự). | Khi cần kiểm soát sát giới hạn token của LLM hoặc Embedding model. |
| **`MarkdownHeaderTextSplitter`** | Cắt theo cấp độ tiêu đề (`#`, `##`, `###`) và tự gắn tên tiêu đề vào `metadata`. | Tài liệu kỹ thuật, sổ tay viết bằng Markdown. |

#### Ví dụ sử dụng `RecursiveCharacterTextSplitter` (nối tiếp từ `docs` ở mục 4)

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,      # Mỗi chunk tối đa 500 ký tự
    chunk_overlap=50,    # 2 chunk liên tiếp gối đầu nhau 50 ký tự để giữ ngữ cảnh
)

# Dùng split_documents() cho danh sách Document (tự động giữ nguyên metadata gốc)
chunks = text_splitter.split_documents(docs)

print(f"Từ {len(docs)} trang ban đầu -> tách thành {len(chunks)} chunks")
print(chunks[0].page_content)
```

> **Phân biệt nhanh:** Dùng **`split_documents(docs)`** khi đầu vào là danh sách `Document` từ Loader (vì nó tự sao chép lại `metadata` như số trang cho từng chunk con), còn **`split_text(text)`** chỉ dùng khi bạn đang có một chuỗi `str` thuần túy.


### 6. Text Embedding

Máy tính không thể so sánh ý nghĩa giữa hai câu chữ bằng cách so khớp từng ký tự. **Text Embedding** chuyển đổi mỗi đoạn văn bản (`string`) thành một **vector số thực** nhiều chiều (ví dụ 384 hoặc 768 chiều) sao cho **những đoạn văn bản có ý nghĩa giống nhau sẽ nằm gần nhau trong không gian vector** (thường đo độ gần bằng *Cosine Similarity*).

Tương tự LLM, LangChain hỗ trợ tương tác với nhiều Embedding Providers khác nhau như **OpenAI** (`OpenAIEmbeddings`) hoặc các mô hình mã nguồn mở trên **HuggingFace** (`HuggingFaceEmbeddings` — miễn phí, chạy được ngay trên máy cá nhân).

**Ví dụ tạo Embedding từ HuggingFace trong LangChain:**

```python
from langchain_huggingface import HuggingFaceEmbeddings

# Chọn model embedding nhẹ, phổ biến (trả về vector 384 chiều)
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 1. Nhúng một câu hỏi đơn lẻ (dùng khi truy vấn)
query_vector = embeddings.embed_query("LangChain dùng để làm gì?")
print("Số chiều vector:", len(query_vector))

# 2. Nhúng danh sách nhiều đoạn văn bản (dùng khi lưu tài liệu)
doc_vectors = embeddings.embed_documents([chunk.page_content for chunk in chunks[:3]])
print("Số lượng vector đã tạo:", len(doc_vectors))
```

> **Ghi nhớ 2 phương thức chuẩn:** `embed_documents(list_str)` dùng để mã hóa hàng loạt các đoạn tài liệu, còn `embed_query(str)` dùng để mã hóa câu hỏi tìm kiếm của người dùng.

---

### 7. Vector Database

**Vector Database (VectorDB)** là cơ sở dữ liệu chuyên dụng để lưu trữ các vector embedding (kèm theo `page_content` và `metadata` gốc) và hỗ trợ **tìm kiếm theo độ tương đồng ngữ nghĩa (Similarity Search)** với tốc độ cực nhanh — thay vì tìm khớp từ khóa chính xác như SQL truyền thống.

Trên thị trường có rất nhiều hệ sinh thái VectorDB, chia thành 4 nhóm chính như hình dưới đây (*Pure Vector DBs*, *NoSQL/SQL hỗ trợ Vector*, và *Vector Library* như FAISS):

![VectorDB](./assets/vectordb.jpg)

Trong thực tế học tập và làm dự án, 2 Pure VectorDB mã nguồn mở phổ biến nhất là **ChromaDB** và **Qdrant**:

| VectorDB | Đặc điểm nổi bật | Phù hợp khi nào? |
|---|---|---|
| **ChromaDB** | Siêu nhẹ, cài là chạy ngay trong Python (hỗ trợ lưu trực tiếp xuống thư mục cục bộ), không cần dựng server riêng. | Học tập, làm prototype nhanh, dự án RAG quy mô nhỏ–vừa. |
| **Qdrant** | Viết bằng Rust nên tốc độ rất cao, lọc theo `metadata` mạnh, có chế độ chạy RAM (`:memory:`) để test và dễ scale bằng Docker/Cloud. | Dự án thực tế cần hiệu năng cao và sẵn sàng đưa lên Production. |

#### Cách 1: Lưu trữ & tìm kiếm với ChromaDB (`langchain_chroma`)

```python
from langchain_chroma import Chroma

# Tạo ChromaDB từ danh sách chunks & model embeddings (tự lưu xuống thư mục ./chroma_db)
chroma_db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db",
)

# Tìm 3 đoạn văn bản gần nghĩa nhất với câu hỏi
results = chroma_db.similarity_search("Nội dung chính của tài liệu là gì?", k=3)
for doc in results:
    print(doc.metadata, "->", doc.page_content[:120])
```

#### Cách 2: Lưu trữ & tìm kiếm với Qdrant (`langchain_qdrant`)

```python
from langchain_qdrant import QdrantVectorStore

# Khởi tạo Qdrant chạy trực tiếp trên RAM (location=":memory:") để thử nghiệm nhanh
# (Khi chạy thật với server Docker, thay bằng url="http://localhost:6333")
qdrant_db = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embeddings,
    location=":memory:",
    collection_name="my_documents",
)

results = qdrant_db.similarity_search("Nội dung chính của tài liệu là gì?", k=3)
for doc in results:
    print(doc.metadata, "->", doc.page_content[:120])
```

#### Kết nối VectorDB vào Chain với `Retriever` (Mảnh ghép cuối cho RAG)

Để cắm trực tiếp ChromaDB hoặc Qdrant vào chuỗi LCEL (`|`) đã học ở mục 3, ta chuyển VectorDB thành một **`Retriever`**:

```python
retriever = chroma_db.as_retriever(search_kwargs={"k": 3})

# Lúc này retriever là một Runnable: truyền câu hỏi -> trả về top 3 Document liên quan nhất
relevant_docs = retriever.invoke("Tóm tắt nội dung chương 1")
```

> **Tổng kết luồng RAG hoàn chỉnh:** `Document Loader` $\rightarrow$ `Text Splitter` $\rightarrow$ `Text Embedding` $\rightarrow$ `VectorDB (Retriever)` $\rightarrow$ `PromptTemplate` $\rightarrow$ `LLM` $\rightarrow$ `OutputParser`!


