import os
import re
import base64
import mimetypes
from pathlib import Path

def format_display_name(name: str, is_lesson: bool = False) -> str:
    """
    Chuẩn hóa tên hiển thị từ tên thư mục.
    Ví dụ: "machine_learning" -> "Machine Learning"
           "01_linear_regression" -> "01. Linear Regression"
    """
    if is_lesson:
        match = re.match(r"^(\d+)_(.+)$", name)
        if match:
            num, title = match.groups()
            title_formatted = title.replace("_", " ").title()
            return f"{num}. {title_formatted}"
    
    return name.replace("_", " ").title()

def scan_lessons(base_dir: Path):
    """
    Quét động các bài học trong thư mục base_dir.
    Trả về cấu trúc dict dạng:
    {
        "topic_name": [
            {"key": "01_lesson", "display_name": "01. Lesson", "path": Path(...)},
            ...
        ]
    }
    """
    structure = {}
    if not base_dir.exists():
        return structure
    
    for topic_dir in base_dir.iterdir():
        if topic_dir.is_dir() and not topic_dir.name.startswith("."):
            topic_key = topic_dir.name
            lessons = []
            
            for lesson_dir in topic_dir.iterdir():
                if lesson_dir.is_dir() and not lesson_dir.name.startswith("."):
                    lessons.append({
                        "key": lesson_dir.name,
                        "display_name": format_display_name(lesson_dir.name, is_lesson=True),
                        "path": lesson_dir
                    })
            
            lessons.sort(key=lambda x: x["key"])
            structure[topic_key] = lessons
            
    return structure

def get_file_base64(file_path: Path) -> str:
    """
    Đọc tệp cục bộ và trả về chuỗi data URI Base64.
    """
    try:
        mime_type, _ = mimetypes.guess_type(str(file_path))
        if not mime_type:
            mime_type = "application/octet-stream"
            
        with open(file_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
        return f"data:{mime_type};base64,{encoded}"
    except Exception as e:
        return ""

def parse_markdown_images(md_content: str, lesson_path: Path) -> str:
    """
    Chuyển đổi đường dẫn ảnh và tài liệu tương đối trong Markdown sang dữ liệu Base64 
    để hiển thị trực tiếp trong Streamlit mà không bị lỗi tải tài nguyên.
    """
    # Phép thế cho ảnh và các tệp đa phương tiện (có dấu !)
    def replace_img_path(match):
        caption = match.group(1)
        img_filename = match.group(2)
        
        if img_filename.startswith(("http://", "https://", "data:")):
            return match.group(0)
            
        actual_path = lesson_path / img_filename
        if actual_path.exists() and actual_path.is_file():
            mime_type, _ = mimetypes.guess_type(str(actual_path))
            if not mime_type:
                mime_type = "image/png"
                
            base64_data = get_file_base64(actual_path)
            if not base64_data:
                return match.group(0)
                
            if mime_type.startswith("image/"):
                return f"![{caption}]({base64_data})"
            elif mime_type.startswith("video/"):
                return f'<video controls style="max-width: 100%; border-radius: 8px; margin: 10px 0;"><source src="{base64_data}" type="{mime_type}"></video>'
            elif mime_type.startswith("audio/"):
                return f'<audio controls style="margin: 10px 0;"><source src="{base64_data}" type="{mime_type}"></audio>'
                
        return match.group(0)

    # Phép thế cho đường dẫn liên kết tải tệp thông thường (không có dấu !)
    def replace_link_path(match):
        text = match.group(1)
        filename = match.group(2)
        
        if filename.startswith(("http://", "https://", "data:", "#", "mailto:")):
            return match.group(0)
            
        actual_path = lesson_path / filename
        if actual_path.exists() and actual_path.is_file():
            base64_data = get_file_base64(actual_path)
            if base64_data:
                return f'<a href="{base64_data}" download="{actual_path.name}" style="color: var(--primary-blue); font-weight: 600; text-decoration: underline;">{text}</a>'
                
        return match.group(0)
    
    # 1. Xử lý ảnh/video/audio
    pattern_img = r'!\[(.*?)\]\((.*?)\)'
    content = re.sub(pattern_img, replace_img_path, md_content)
    
    # 2. Xử lý các liên kết tài liệu thông thường
    pattern_link = r'(?<!\!)\[(.*?)\]\((.*?)\)'
    content = re.sub(pattern_link, replace_link_path, content)
    
    return content

def parse_markdown_to_sections(file_path: Path, lesson_path: Path):
    """
    Phân tích file markdown để trích xuất Heading 1 đầu tiên (làm tiêu đề section),
    văn bản trước Heading 2 đầu tiên (làm phần giới thiệu),
    và các Heading 2 làm các phần nội dung con (subsections).
    """
    if not file_path.exists():
        return None
        
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        return None

    lines = content.splitlines()
    
    title = None
    intro_lines = []
    subsections = []
    current_sub = None
    in_code_block = False
    
    for line in lines:
        # Kiểm tra khối code block để tránh nhận diện nhầm ký tự comment là header
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            if current_sub is not None:
                current_sub["lines"].append(line)
            else:
                intro_lines.append(line)
            continue
            
        # Tìm Heading 1 đầu tiên bên ngoài code block
        if not in_code_block and line.startswith("# ") and title is None:
            title = line[2:].strip()
            continue
            
        # Tìm Heading 2 bên ngoài code block
        elif not in_code_block and line.startswith("## "):
            sub_title = line[3:].strip()
            if current_sub is not None:
                subsections.append(current_sub)
            current_sub = {
                "title": sub_title,
                "lines": []
            }
            continue
            
        # Dòng nội dung bình thường
        if current_sub is not None:
            current_sub["lines"].append(line)
        else:
            intro_lines.append(line)
            
    # Thêm phần nội dung con cuối cùng nếu có
    if current_sub is not None:
        subsections.append(current_sub)
        
    # Xử lý và làm sạch dữ liệu
    intro_text = "\n".join(intro_lines).strip()
    if intro_text:
        intro_text = parse_markdown_images(intro_text, lesson_path)
    else:
        intro_text = ""
        
    formatted_subsections = []
    for sub in subsections:
        sub_content = "\n".join(sub["lines"]).strip()
        sub_content = parse_markdown_images(sub_content, lesson_path)
        formatted_subsections.append({
            "title": sub["title"],
            "content": sub_content
        })
        
    # Tiêu đề mặc định nếu không tìm thấy Heading 1
    if not title:
        title = file_path.stem.replace("theory_", "").replace("_", " ").title()
        
    return {
        "title": title,
        "intro": intro_text,
        "subsections": formatted_subsections
    }

def scan_lesson_parts(lesson_path: Path):
    """
    Kiểm tra xem bài học có chia thành nhiều phần (multi-part) hay không.
    Nếu tồn tại file parts.json → đọc và trả về danh sách phần.
    Nếu không → trả về None (bài đơn phần, giữ nguyên logic cũ).

    Trả về:
        list | None: Danh sách [{"folder": "...", "title": "...", "path": Path}, ...]
                     hoặc None nếu không phải bài multi-part.
    """
    parts_file = lesson_path / "parts.json"
    if not parts_file.exists():
        return None

    try:
        import json
        with open(parts_file, "r", encoding="utf-8") as f:
            parts_data = json.load(f)

        if not isinstance(parts_data, list) or len(parts_data) == 0:
            return None

        parts = []
        for part in parts_data:
            folder = part.get("folder", "")
            title = part.get("title", folder)
            part_path = lesson_path / folder

            if part_path.exists() and part_path.is_dir():
                parts.append({
                    "folder": folder,
                    "title": title,
                    "path": part_path
                })

        return parts if parts else None

    except Exception:
        return None

def extract_toc_headings(theory_files_info: list):
    """
    Trích xuất tất cả heading (H1-H4) từ danh sách file markdown để tạo Mục lục (TOC).
    Bỏ qua heading nằm trong code blocks. Thêm số La Mã vào đầu các heading cấp 1.

    Args:
        theory_files_info: Danh sách tuple (Path, str) chứa file path và số La Mã tương ứng.

    Trả về:
        list[dict]: Danh sách [{"level": int, "title": str}, ...]
    """
    headings = []

    for file_path, roman in theory_files_info:
        if not file_path.exists():
            continue

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
        except Exception:
            continue

        in_code_block = False
        first_h1_found = False
        for line in content.splitlines():
            stripped = line.strip()

            # Phát hiện code block để bỏ qua heading giả
            if stripped.startswith("```"):
                in_code_block = not in_code_block
                continue

            if in_code_block:
                continue

            # Nhận diện heading từ H1 đến H4
            match = re.match(r'^(#{1,4})\s+(.+)', line)
            if match:
                level = len(match.group(1))
                title = match.group(2).strip()
                
                # Thêm số La Mã vào tiêu đề H1 đầu tiên của mỗi file
                if level == 1 and not first_h1_found:
                    title = f"{roman}. {title}"
                    first_h1_found = True
                    
                headings.append({
                    "level": level,
                    "title": title
                })

    return headings

