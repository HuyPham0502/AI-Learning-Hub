import unittest
import tempfile
import shutil
from pathlib import Path
from utils import format_display_name, parse_markdown_images, scan_lessons, scan_lesson_parts, extract_toc_headings

class TestUtils(unittest.TestCase):
    
    def test_format_display_name_topic(self):
        # Kiểm tra format tên topic
        self.assertEqual(format_display_name("machine_learning"), "Machine Learning")
        self.assertEqual(format_display_name("deep_learning"), "Deep Learning")
        self.assertEqual(format_display_name("computer_vision"), "Computer Vision")
        
    def test_format_display_name_lesson(self):
        # Kiểm tra format tên bài học (có chứa số thứ tự ở đầu)
        self.assertEqual(format_display_name("01_linear_regression", is_lesson=True), "01. Linear Regression")
        self.assertEqual(format_display_name("02_logistic_regression", is_lesson=True), "02. Logistic Regression")
        self.assertEqual(format_display_name("10_convolutional_neural_networks", is_lesson=True), "10. Convolutional Neural Networks")
        
        # Nếu không có số thứ tự ở đầu
        self.assertEqual(format_display_name("mlp", is_lesson=True), "Mlp")
        
    def test_parse_markdown_images(self):
        lesson_path = Path("lessons/machine_learning/01_linear_regression")
        
        # Tạo file ảnh giả để test (nếu chưa có)
        test_img = lesson_path / "test_image.png"
        lesson_path.mkdir(parents=True, exist_ok=True)
        with open(test_img, "w") as f:
            f.write("dummy content")
            
        try:
            # 1. Đường dẫn ảnh cục bộ có tồn tại
            md_with_local_img = "Dưới đây là đồ thị:\n![Đồ thị hồi quy](test_image.png)\nKết thúc."
            expected_output = f"Dưới đây là đồ thị:\n![Đồ thị hồi quy]({test_img.as_posix()})\nKết thúc."
            self.assertEqual(parse_markdown_images(md_with_local_img, lesson_path), expected_output)
            
            # 2. Đường dẫn ảnh online (phải giữ nguyên)
            md_with_online_img = "Ảnh online: ![Cat Image](https://example.com/cat.jpg)"
            self.assertEqual(parse_markdown_images(md_with_online_img, lesson_path), md_with_online_img)
            
            # 3. Đường dẫn ảnh cục bộ không tồn tại (phải giữ nguyên)
            md_with_missing_img = "Ảnh không tồn tại: ![Missing](missing_file.jpg)"
            self.assertEqual(parse_markdown_images(md_with_missing_img, lesson_path), md_with_missing_img)
            
        finally:
            # Dọn dẹp file test
            if test_img.exists():
                test_img.unlink()

    def test_scan_lessons(self):
        # Tạo thư mục test tạm thời
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            
            # Tạo cấu trúc thư mục giả
            ml_dir = tmp_path / "machine_learning"
            dl_dir = tmp_path / "deep_learning"
            ml_dir.mkdir()
            dl_dir.mkdir()
            
            # Tạo các bài học trong machine_learning
            (ml_dir / "01_linear_regression").mkdir()
            (ml_dir / "02_logistic_regression").mkdir()
            
            # Tạo các bài học trong deep_learning
            (dl_dir / "01_mlp").mkdir()
            
            # Quét bài học
            structure = scan_lessons(tmp_path)
            
            # Kiểm tra các keys
            self.assertIn("machine_learning", structure)
            self.assertIn("deep_learning", structure)
            
            # Kiểm tra số lượng bài học
            self.assertEqual(len(structure["machine_learning"]), 2)
            self.assertEqual(len(structure["deep_learning"]), 1)
            
            # Kiểm tra thông tin bài học ML 1
            self.assertEqual(structure["machine_learning"][0]["key"], "01_linear_regression")
            self.assertEqual(structure["machine_learning"][0]["display_name"], "01. Linear Regression")
            
            # Kiểm tra tính sắp xếp thứ tự
            self.assertEqual(structure["machine_learning"][1]["key"], "02_logistic_regression")


class TestScanLessonParts(unittest.TestCase):
    """Tests cho hàm scan_lesson_parts()."""
    
    def test_lesson_with_valid_parts(self):
        """Bài học có parts.json hợp lệ → trả về danh sách phần."""
        import json
        with tempfile.TemporaryDirectory() as tmpdir:
            lesson_path = Path(tmpdir)
            
            # Tạo parts.json
            parts_data = [
                {"folder": "part_01", "title": "Phần 1"},
                {"folder": "part_02", "title": "Phần 2"}
            ]
            with open(lesson_path / "parts.json", "w", encoding="utf-8") as f:
                json.dump(parts_data, f)
            
            # Tạo thư mục part
            (lesson_path / "part_01").mkdir()
            (lesson_path / "part_02").mkdir()
            
            result = scan_lesson_parts(lesson_path)
            self.assertIsNotNone(result)
            self.assertEqual(len(result), 2)
            self.assertEqual(result[0]["title"], "Phần 1")
            self.assertEqual(result[1]["title"], "Phần 2")
            self.assertEqual(result[0]["path"], lesson_path / "part_01")
    
    def test_lesson_without_parts(self):
        """Bài học không có parts.json → trả về None."""
        with tempfile.TemporaryDirectory() as tmpdir:
            lesson_path = Path(tmpdir)
            result = scan_lesson_parts(lesson_path)
            self.assertIsNone(result)
    
    def test_empty_parts_json(self):
        """parts.json rỗng → trả về None."""
        import json
        with tempfile.TemporaryDirectory() as tmpdir:
            lesson_path = Path(tmpdir)
            with open(lesson_path / "parts.json", "w") as f:
                json.dump([], f)
            
            result = scan_lesson_parts(lesson_path)
            self.assertIsNone(result)
    
    def test_parts_with_missing_folder(self):
        """parts.json có folder không tồn tại → bỏ qua phần đó."""
        import json
        with tempfile.TemporaryDirectory() as tmpdir:
            lesson_path = Path(tmpdir)
            
            parts_data = [
                {"folder": "part_01", "title": "Tồn tại"},
                {"folder": "part_missing", "title": "Không tồn tại"}
            ]
            with open(lesson_path / "parts.json", "w", encoding="utf-8") as f:
                json.dump(parts_data, f)
            
            # Chỉ tạo part_01
            (lesson_path / "part_01").mkdir()
            
            result = scan_lesson_parts(lesson_path)
            self.assertIsNotNone(result)
            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["title"], "Tồn tại")


class TestExtractTocHeadings(unittest.TestCase):
    """Tests cho hàm extract_toc_headings()."""
    
    def test_extract_basic_headings(self):
        """Trích xuất heading cơ bản từ file markdown."""
        with tempfile.TemporaryDirectory() as tmpdir:
            md_file = Path(tmpdir) / "test.md"
            md_file.write_text(
                "# Tiêu đề chính\n\nNội dung\n\n## Mục con 1\n\nText\n\n### Mục con 1.1\n\n#### Chi tiết\n",
                encoding="utf-8"
            )
            
            headings = extract_toc_headings([(md_file, "I")])
            self.assertEqual(len(headings), 4)
            self.assertEqual(headings[0], {"level": 1, "title": "I. Tiêu đề chính"})
            self.assertEqual(headings[1], {"level": 2, "title": "Mục con 1"})
            self.assertEqual(headings[2], {"level": 3, "title": "Mục con 1.1"})
            self.assertEqual(headings[3], {"level": 4, "title": "Chi tiết"})
    
    def test_skip_headings_in_code_blocks(self):
        """Bỏ qua heading nằm trong code blocks."""
        with tempfile.TemporaryDirectory() as tmpdir:
            md_file = Path(tmpdir) / "test.md"
            md_file.write_text(
                "# Heading thật\n\n```python\n# Đây là comment Python, không phải heading\n```\n\n## Heading thật 2\n",
                encoding="utf-8"
            )
            
            headings = extract_toc_headings([(md_file, "I")])
            self.assertEqual(len(headings), 2)
            self.assertEqual(headings[0]["title"], "I. Heading thật")
            self.assertEqual(headings[1]["title"], "Heading thật 2")
    
    def test_multiple_files(self):
        """Trích xuất heading từ nhiều file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            file1 = Path(tmpdir) / "file1.md"
            file2 = Path(tmpdir) / "file2.md"
            file1.write_text("# File 1 Title\n## Section A\n", encoding="utf-8")
            file2.write_text("# File 2 Title\n## Section B\n", encoding="utf-8")
            
            headings = extract_toc_headings([(file1, "I"), (file2, "II")])
            self.assertEqual(len(headings), 4)
            self.assertEqual(headings[0]["title"], "I. File 1 Title")
            self.assertEqual(headings[2]["title"], "II. File 2 Title")
    
    def test_empty_file_list(self):
        """Danh sách file rỗng → trả về danh sách rỗng."""
        headings = extract_toc_headings([])
        self.assertEqual(headings, [])
    
    def test_nonexistent_file(self):
        """File không tồn tại → bỏ qua."""
        headings = extract_toc_headings([(Path("nonexistent.md"), "I")])
        self.assertEqual(headings, [])


if __name__ == "__main__":
    unittest.main()
