"""Kiểm tra cấu trúc các thư mục bài học trong lessons/.

Quy tắc:
- Bỏ qua các thư mục topic hoặc thư mục bài học trống.
- Với các thư mục bài học không trống:
  - Nếu thuộc topic `mlops`: bắt buộc có `theory_intro.md`.
  - Các topic còn lại: bắt buộc có `theory_intro.md` và `theory_algorithm.md`.
- Nếu bài học có `parts.json` (bài học nhiều phần), kiểm tra từng thư mục phần không trống.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

LESSONS_DIR = Path("lessons")


def is_empty_dir(path: Path) -> bool:
    """Trả về True nếu thư mục không chứa bất kỳ file hay thư mục con nào."""
    return not any(path.iterdir())


def get_required_files(topic_name: str) -> list[str]:
    """Trả về danh sách file bắt buộc theo từng topic."""
    if topic_name == "mlops":
        return ["theory_intro.md"]
    return ["theory_intro.md", "theory_algorithm.md"]


def check_target_dir(target_dir: Path, required_files: list[str]) -> list[str]:
    """Kiểm tra các file bắt buộc trong một thư mục bài học (hoặc phần bài học)."""
    missing = []
    for filename in required_files:
        if not (target_dir / filename).is_file():
            missing.append(filename)
    return missing


def validate_lessons(lessons_dir: Path = LESSONS_DIR) -> tuple[int, list[str]]:
    """Quét và kiểm tra toàn bộ bài học trong lessons_dir.

    Trả về (số lượng đơn vị đã kiểm tra, danh sách lỗi).
    """
    if not lessons_dir.is_dir():
        return 0, [f"Không tìm thấy thư mục '{lessons_dir}'."]

    checked_count = 0
    errors: list[str] = []

    for topic_dir in sorted(lessons_dir.iterdir()):
        if not topic_dir.is_dir() or topic_dir.name.startswith("."):
            continue
        if is_empty_dir(topic_dir):
            continue

        required_files = get_required_files(topic_dir.name)

        for lesson_dir in sorted(topic_dir.iterdir()):
            if not lesson_dir.is_dir() or lesson_dir.name.startswith("."):
                continue
            if is_empty_dir(lesson_dir):
                continue

            parts_file = lesson_dir / "parts.json"
            if parts_file.is_file():
                try:
                    parts_data = json.loads(parts_file.read_text(encoding="utf-8"))
                except json.JSONDecodeError as exc:
                    errors.append(f"{parts_file.as_posix()}: JSON không hợp lệ ({exc})")
                    continue

                if not isinstance(parts_data, list):
                    errors.append(f"{parts_file.as_posix()}: nội dung phải là một mảng JSON.")
                    continue

                for part in parts_data:
                    folder = part.get("folder", "") if isinstance(part, dict) else ""
                    part_dir = lesson_dir / folder
                    if not folder or not part_dir.is_dir() or is_empty_dir(part_dir):
                        continue

                    checked_count += 1
                    missing = check_target_dir(part_dir, required_files)
                    if missing:
                        errors.append(
                            f"{part_dir.as_posix()}: thiếu {', '.join(missing)}"
                        )
            else:
                checked_count += 1
                missing = check_target_dir(lesson_dir, required_files)
                if missing:
                    errors.append(
                        f"{lesson_dir.as_posix()}: thiếu {', '.join(missing)}"
                    )

    return checked_count, errors


def main() -> int:
    checked_count, errors = validate_lessons()
    print(f"Đã kiểm tra {checked_count} thư mục bài học/phần bài học không trống.")

    if errors:
        print("\nPhát hiện thư mục chưa đạt yêu cầu:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("Tất cả thư mục bài học đều hợp lệ.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
