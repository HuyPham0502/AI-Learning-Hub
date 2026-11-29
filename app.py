import os
import json
import random
from pathlib import Path
import streamlit as st

# Import các hàm từ module utils
from utils import format_display_name, scan_lessons, parse_markdown_images, parse_markdown_to_sections, scan_lesson_parts, extract_toc_headings

# Thiết lập cấu hình trang Streamlit
st.set_page_config(
    page_title="AI Study Hub - Take Notes",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Hàm tải file CSS để tùy biến giao diện
def load_css(css_file_path):
    if os.path.exists(css_file_path):
        with open(css_file_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Gọi hàm load CSS
load_css("css/style.css")

# Đường dẫn đến thư mục chứa bài học
LESSONS_DIR = Path("lessons")

# Hàm đọc và hiển thị file Markdown/Python trực tiếp (Trình bày trần ở ngoài, không bọc block)
def render_content_file(file_path: Path, lesson_path: Path):
    if not file_path.exists():
        st.markdown(
            f"<div class='warning-box'>📝 Mục này chưa có nội dung. Hãy bổ sung file <code>{file_path.name}</code> để hiển thị.</div>", 
            unsafe_allow_html=True
        )
        return
    
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        if file_path.suffix == ".py":
            st.code(content, language="python")
        elif file_path.suffix == ".md":
            # Xử lý ảnh cục bộ trước khi render
            processed_content = parse_markdown_images(content, lesson_path)
            st.markdown(processed_content, unsafe_allow_html=True)
        else:
            st.text(content)
    except Exception as e:
        st.error(f"Lỗi khi đọc file {file_path.name}: {str(e)}")

# Hàm đọc và hiển thị file Jupyter Notebook (.ipynb)
def render_notebook(file_path: Path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            nb = json.load(f)
        
        for cell in nb.get("cells", []):
            if cell["cell_type"] == "markdown":
                source = "".join(cell.get("source", []))
                if source.strip():
                    st.markdown(source, unsafe_allow_html=True)
            elif cell["cell_type"] == "code":
                source = "".join(cell.get("source", []))
                if source.strip():
                    st.code(source, language="python")
                    
                # Hỗ trợ in text output cơ bản từ Jupyter (nếu có lưu output)
                if "outputs" in cell:
                    for output in cell["outputs"]:
                        if output.get("output_type") == "stream":
                            text = "".join(output.get("text", []))
                            if text.strip():
                                st.info(f"**Output:**\n\n```text\n{text}\n```")
    except Exception as e:
        st.error(f"Lỗi khi đọc file notebook {file_path.name}: {str(e)}")

# Hàm render nội dung lý thuyết từ một thư mục nguồn (tái sử dụng cho cả bài đơn và multi-part)
def render_theory_content(source_path: Path, lesson_path: Path):
    """Render toàn bộ file lý thuyết từ source_path, trả về danh sách theory_files đã xử lý."""
    predefined_files = ["theory_intro.md", "theory_algorithm.md", "theory_program.md"]
    theory_files = []
    
    # Lấy các file theo thứ tự định sẵn
    for fname in predefined_files:
        fpath = source_path / fname
        if fpath.exists():
            theory_files.append(fpath)
            
    # Thêm các file theory_*.md khác nếu có (ngoại trừ file theory_practice.md)
    for fpath in sorted(source_path.glob("theory_*.md")):
        if fpath.name != "theory_practice.md" and fpath not in theory_files:
            theory_files.append(fpath)
            
    if not theory_files:
        st.markdown(
            "<div class='warning-box'>📝 Phần lý thuyết chưa có nội dung. Hãy bổ sung các file lý thuyết (ví dụ: <code>theory_intro.md</code>) để hiển thị.</div>", 
            unsafe_allow_html=True
        )
        return []
    else:
        ROMAN_NUMERALS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
        icons_map = {
            "theory_intro": "📌",
            "theory_algorithm": "⚙️",
            "theory_program": "💻"
        }
        
        theory_files_info = []
        for idx, fpath in enumerate(theory_files):
            roman = ROMAN_NUMERALS[idx] if idx < len(ROMAN_NUMERALS) else str(idx + 1)
            icon = icons_map.get(fpath.stem, "📝")
            theory_files_info.append((fpath, roman))
            
            # Phân tích file markdown thành các tiêu đề và nội dung con
            section_data = parse_markdown_to_sections(fpath, lesson_path)
            
            if section_data:
                st.markdown(
                    f"<div class='section-header'>{icon} {roman}. {section_data['title']}</div>", 
                    unsafe_allow_html=True
                )
                
                # Hiển thị phần giới thiệu
                if section_data["intro"]:
                    st.markdown(section_data["intro"], unsafe_allow_html=True)
                    
                # Hiển thị các mục nội dung con dưới dạng expander
                for sub in section_data["subsections"]:
                    with st.expander(sub["title"], expanded=True):
                        st.markdown(sub["content"], unsafe_allow_html=True)
    
    return theory_files_info

# Hàm render TOC (Mục lục) từ danh sách headings
def render_toc(headings: list):
    """Render mục lục phân cấp từ danh sách heading."""
    if not headings:
        return
    
    html_content = "<div class='toc-container'>\n"
    html_content += "<div class='toc-title'>📋 Mục lục</div>\n"
    
    for h in headings:
        indent_class = f"toc-h{h['level']}"
        html_content += f"<div class='{indent_class}'>{h['title']}</div>\n"
    
    html_content += "</div>"
    st.markdown(html_content, unsafe_allow_html=True)

# Khởi tạo session state để lưu bài học đang chọn (Mặc định ban đầu là None để hiện trang chủ)
if "selected_topic" not in st.session_state:
    st.session_state.selected_topic = None
if "selected_lesson" not in st.session_state:
    st.session_state.selected_lesson = None

# Quét danh sách bài học động
lessons_structure = scan_lessons(LESSONS_DIR)

# --- THIẾT KẾ SIDEBAR ---
with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-logo-container">
            <div class="sidebar-logo">
                <div class="logo-icon">🚀</div>
                <div class="logo-text">AI Study Hub</div>
            </div>
            <p class="sidebar-subtitle">Sổ tay Machine Learning & Deep Learning</p>
        </div>
        """, 
        unsafe_allow_html=True
    )
    st.markdown("---")
    
    # Nút bấm quay lại Trang chủ (Welcome Page)
    if st.button("🏠 Trang chủ / Hướng dẫn"):
        st.session_state.selected_topic = None
        st.session_state.selected_lesson = None
        st.rerun()
        
    st.markdown("### 🗂️ Chủ đề bài học")
    
    TOPIC_ORDER = [
        "machine_learning",
        "deep_learning",
        "computer_vision",
        "natural_language_processing",
        "large_language_model",
        "agent",
        "mlops"
    ]

    TOPIC_DISPLAY_MAP = {
        "machine_learning": "Machine Learning",
        "deep_learning": "Deep Learning",
        "computer_vision": "Computer Vision",
        "natural_language_processing": "Natural Language Processing",
        "large_language_model": "Large Language Model",
        "agent": "Agent",
        "mlops": "MLOps"
    }

    TOPIC_ICONS = {
        "machine_learning": "🤖",
        "deep_learning": "🧠",
        "computer_vision": "👁️",
        "natural_language_processing": "💬",
        "large_language_model": "🦁",
        "agent": "🕵️",
        "mlops": "⚙️"
    }

    # Hiển thị các chủ đề theo thứ tự yêu cầu
    for topic_key in TOPIC_ORDER:
        lessons = lessons_structure.get(topic_key, [])
        topic_display = TOPIC_DISPLAY_MAP.get(topic_key, format_display_name(topic_key))
        icon = TOPIC_ICONS.get(topic_key, "🗂️")
        
        with st.expander(f"{icon} {topic_display}", expanded=True):
            if not lessons:
                st.markdown("<small style='color: #64748b;'>Chưa có bài học nào</small>", unsafe_allow_html=True)
            for lesson in lessons:
                is_active = (st.session_state.selected_topic == topic_key and 
                             st.session_state.selected_lesson == lesson["key"])
                
                button_label = lesson["display_name"]
                if is_active:
                    button_label = f"👉 {button_label}"
                
                btn_type = "primary" if is_active else "secondary"
                
                if st.button(button_label, key=f"btn_{topic_key}_{lesson['key']}", type=btn_type):
                    st.session_state.selected_topic = topic_key
                    st.session_state.selected_lesson = lesson["key"]
                    st.rerun()

    # Hiển thị các chủ đề phát sinh ngoài danh sách nếu có
    for topic_key, lessons in lessons_structure.items():
        if topic_key not in TOPIC_ORDER:
            topic_display = format_display_name(topic_key)
            icon = "🗂️"
            with st.expander(f"{icon} {topic_display}", expanded=True):
                if not lessons:
                    st.markdown("<small style='color: #64748b;'>Chưa có bài học nào</small>", unsafe_allow_html=True)
                for lesson in lessons:
                    is_active = (st.session_state.selected_topic == topic_key and 
                                 st.session_state.selected_lesson == lesson["key"])
                    button_label = lesson["display_name"]
                    if is_active:
                        button_label = f"👉 {button_label}"
                    btn_type = "primary" if is_active else "secondary"
                    if st.button(button_label, key=f"btn_{topic_key}_{lesson['key']}", type=btn_type):
                        st.session_state.selected_topic = topic_key
                        st.session_state.selected_lesson = lesson["key"]
                        st.rerun()

# --- THIẾT KẾ GIAO DIỆN CHÍNH ---
if st.session_state.selected_topic is None or st.session_state.selected_lesson is None:
    # --- HIỂN THỊ TRANG CHỦ / WELCOME PAGE (Mặc định xuất hiện đầu tiên) ---
    st.markdown(
        "<h1 style='font-size: 46px; margin-bottom: 20px;'>Chào mừng đến với <span class='main-title'>AI Study Hub</span> 🚀</h1>", 
        unsafe_allow_html=True
    )
    st.markdown(
        """
        Đây là giao diện tương tác trực quan giúp bạn **tổng hợp bài học và take note kiến thức Machine Learning (ML) và Deep Learning (DL)**. 
        Dự án hỗ trợ đọc bài học động, render công thức toán học LaTeX, hình ảnh minh họa và mã nguồn mẫu.
        """,
        unsafe_allow_html=True
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Sử dụng st.container(border=True) để bao bọc và custom header tràn viền
        with st.container(border=True):
            st.markdown("<div class='home-card-header'>🌟 Tính năng chính</div>", unsafe_allow_html=True)
            st.markdown(
                """
                - **Tự động quét bài học:** Chỉ cần commit thư mục bài học mới lên GitHub, giao diện sẽ tự cập nhật.
                - **Cấu trúc chuẩn hóa:** Mỗi bài học được phân chia rõ ràng thành 3 tab chính là **Lý thuyết**, **Bài tập** và **Kiểm tra**.
                - **Trực quan hóa sinh động:** Hỗ trợ render đầy đủ LaTeX $E = mc^2$, hình ảnh cục bộ và syntax highlighting cho code Python.
                - **Tích hợp CI/CD & quản lý bằng uv:** Sử dụng công cụ `uv` hiện đại để quản lý dependencies và đóng gói môi trường ảo nhanh chóng.
                """
            )
        
    with col2:
        # Sử dụng st.container(border=True) để bao bọc và custom header tràn viền
        with st.container(border=True):
            st.markdown("<div class='home-card-header'>✍️ Hướng dẫn thêm bài học mới</div>", unsafe_allow_html=True)
            st.markdown(
                """
                Để thêm bài học mới, bạn chỉ cần tạo thư mục trong `lessons/` theo cấu trúc sau:
                1. Tạo folder bài học: `lessons/[topic_name]/[order]_[lesson_name]/`
                   *(Ví dụ: `lessons/machine_learning/03_decision_tree/`)*
                2. Thêm các file nội dung chuẩn:
                   - `theory_intro.md`, `theory_algorithm.md`, `theory_program.md`
                   - `exercise_problem.md`, `exercise_code.py`
                   - `quiz.json` (Để thiết lập bài trắc nghiệm)
                """
            )

    st.markdown("### 💡 Bắt đầu học ngay")
    st.info("👈 Hãy mở rộng các menu ở thanh Sidebar bên trái và chọn một bài học để bắt đầu học tập nhé!")
    
else:
    # --- HIỂN THỊ NỘI DUNG BÀI HỌC ---
    topic_key = st.session_state.selected_topic
    lesson_key = st.session_state.selected_lesson
    
    # Tìm thông vị bài học được chọn
    lesson_info = None
    for lesson in lessons_structure.get(topic_key, []):
        if lesson["key"] == lesson_key:
            lesson_info = lesson
            break
            
    if lesson_info is None:
        st.error("Không tìm thấy bài học tương ứng!")
    else:
        lesson_path = lesson_info["path"]
        
        # Tiêu đề bài học
        st.markdown(
            f"<h1 style='font-size: 40px; margin-bottom: 0px;'>Bài học: <span class='main-title'>{lesson_info['display_name']}</span></h1>", 
            unsafe_allow_html=True
        )
        st.markdown(f"**Chuyên mục:** {format_display_name(topic_key)} | **Đường dẫn thư mục:** `{lesson_path.as_posix()}`")
        st.markdown("---")
        
        # Tạo 3 tab Lý thuyết, Bài tập, Kiểm tra
        tab_theory, tab_exercise, tab_quiz = st.tabs(["📖 Lý thuyết", "📝 Bài tập", "✅ Kiểm tra"])
        
        # --- TAB LÝ THUYẾT ---
        with tab_theory:
            # Kiểm tra bài học có nhiều phần (multi-part) không
            parts = scan_lesson_parts(lesson_path)
            
            if parts:
                # === MULTI-PART LESSON: Hiển thị Pill Tabs ===
                part_titles = [p["title"] for p in parts]
                
                # Khởi tạo session state cho phần đang chọn
                part_state_key = f"selected_part_{lesson_key}"
                if part_state_key not in st.session_state:
                    st.session_state[part_state_key] = part_titles[0]
                
                # Pill tabs dùng st.radio horizontal
                selected_part_title = st.radio(
                    "Chọn phần:",
                    part_titles,
                    horizontal=True,
                    key=f"part_radio_{lesson_key}",
                    label_visibility="collapsed"
                )
                st.session_state[part_state_key] = selected_part_title
                
                st.markdown("---")
                
                # Xác định thư mục nguồn cho phần được chọn
                selected_idx = part_titles.index(selected_part_title)
                content_source_path = parts[selected_idx]["path"]
            else:
                # === SINGLE-PART LESSON: Giữ nguyên logic cũ ===
                content_source_path = lesson_path
            
            # Layout 2 cột: Nội dung chính + TOC
            col_main, col_toc = st.columns([4, 1])
            
            with col_main:
                theory_files_info = render_theory_content(content_source_path, lesson_path)
            
            with col_toc:
                if theory_files_info:
                    headings = extract_toc_headings(theory_files_info)
                    render_toc(headings)
            
        # --- TAB BÀI TẬP ---
        with tab_exercise:
            notebook_file = lesson_path / "exercise.ipynb"
            if notebook_file.exists():
                st.markdown("<div class='section-header'>📓 Bài tập thực hành</div>", unsafe_allow_html=True)
                st.markdown("Dưới đây là nội dung bài tập được cấu trúc dưới dạng luồng Notebook tương tác.")
                render_notebook(notebook_file)
            else:
                st.markdown("<div class='section-header'>❓ Đề bài</div>", unsafe_allow_html=True)
                render_content_file(lesson_path / "exercise_problem.md", lesson_path)
                
                st.markdown("<div class='section-header'>🔑 Lời giải Code</div>", unsafe_allow_html=True)
                # Hỗ trợ cả file .py và .md cho phần code lời giải
                ex_code_py = lesson_path / "exercise_code.py"
                ex_code_md = lesson_path / "exercise_code.md"
                if ex_code_py.exists():
                    render_content_file(ex_code_py, lesson_path)
                else:
                    render_content_file(ex_code_md, lesson_path)
                
        # --- TAB KIỂM TRA ---
        with tab_quiz:
            st.markdown("<div class='section-header'>🧠 Bài Trắc nghiệm</div>", unsafe_allow_html=True)
            quiz_file = lesson_path / "quiz.json"
            
            if not quiz_file.exists():
                st.info(f"💡 Hiện tại bài học này chưa có bộ câu hỏi trắc nghiệm (`quiz.json`).")
            else:
                try:
                    with open(quiz_file, "r", encoding="utf-8") as f:
                        quiz_data = json.load(f)
                        
                    if len(quiz_data) == 0:
                        st.warning("⚠️ File bộ câu hỏi rỗng.")
                    else:
                        st.markdown("Kiểm tra kiến thức bạn vừa học bằng cách trả lời các câu hỏi bên dưới. Nhấn Submit để xem giải thích chi tiết.")
                        
                        # Cho phép chọn số câu hỏi tối đa
                        max_allowed = min(10, len(quiz_data))
                        if f"num_q_{lesson_key}" not in st.session_state:
                            st.session_state[f"num_q_{lesson_key}"] = max_allowed
                            
                        # Dùng st.select_slider hoặc number_input nếu muốn tiết kiệm không gian
                        col_s1, col_s2 = st.columns([1, 2])
                        with col_s1:
                            num_questions = st.number_input(
                                "Chọn số câu hỏi muốn làm:", 
                                min_value=1, max_value=max_allowed, 
                                value=st.session_state[f"num_q_{lesson_key}"],
                                step=1
                            )
                        
                        # Khởi tạo hoặc cập nhật trạng thái chọn câu hỏi ngẫu nhiên
                        state_key = f"quiz_pool_{lesson_key}"
                        
                        if state_key not in st.session_state or st.session_state[f"num_q_{lesson_key}"] != num_questions:
                            st.session_state[state_key] = random.sample(quiz_data, num_questions)
                            st.session_state[f"num_q_{lesson_key}"] = num_questions
                            st.session_state[f"quiz_submitted_{lesson_key}"] = False
                            st.rerun() # Refresh để xóa state cũ
                            
                        questions_pool = st.session_state[state_key]
                        
                        with st.form(f"quiz_form_{lesson_key}"):
                            # State để lưu đáp án của người dùng
                            user_selections = []
                            
                            for i, q_item in enumerate(questions_pool):
                                st.markdown(f"**Câu {i+1}: {q_item['question']}**")
                                ans = st.radio("Chọn đáp án:", q_item['options'], key=f"q_{lesson_key}_{i}", index=None)
                                user_selections.append(ans)
                                st.markdown("---")
                                
                            submitted = st.form_submit_button("Nộp bài & Chấm điểm (Submit)", type="primary")
                            
                        if submitted:
                            st.session_state[f"quiz_submitted_{lesson_key}"] = True
                            
                        if st.session_state.get(f"quiz_submitted_{lesson_key}", False):
                            score = 0
                            st.markdown("### 📊 Kết quả của bạn")
                            for i, q_item in enumerate(questions_pool):
                                st.markdown(f"**Câu {i+1}: {q_item['question']}**")
                                correct_ans = q_item['options'][q_item['answer']]
                                u_ans = user_selections[i]
                                
                                if u_ans == correct_ans:
                                    st.success(f"✅ Đúng! Bạn đã chọn: {u_ans}")
                                    score += 1
                                elif u_ans is None:
                                    st.warning(f"⚠️ Chưa trả lời. Đáp án đúng là: {correct_ans}")
                                else:
                                    st.error(f"❌ Sai. Bạn chọn: {u_ans} | Đáp án đúng: {correct_ans}")
                                    
                                if "explanation" in q_item:
                                    st.info(f"💡 Giải thích: {q_item['explanation']}")
                                st.markdown("---")
                                
                            st.metric(label="Điểm số đạt được", value=f"{score}/{num_questions}")
                            
                            if st.button("Làm lại bài kiểm tra"):
                                del st.session_state[state_key]
                                st.session_state[f"quiz_submitted_{lesson_key}"] = False
                                st.rerun()
                                
                except Exception as e:
                    st.error(f"Lỗi khi đọc file câu hỏi: {str(e)}")
