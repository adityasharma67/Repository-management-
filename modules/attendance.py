from typing import Dict, List


def mark_student_attendance(
    attendance_records: Dict[str, List[bool]],
    student_name: str,
    attended: bool,
) -> None:
    """Append an attendance result for a student."""
    attendance_records.setdefault(student_name, []).append(attended)


def calculate_attendance_percentage(attended: int, total: int) -> float:
    """Calculate the percentage of classes attended."""
    if total == 0:
        return 0.0
    return round(attended / total * 100, 2)
