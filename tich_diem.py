"""Nghiệp vụ tích điểm cho chương trình thẻ thành viên."""

from typing import List, Optional


def total_points(history: List[int]) -> int:
    """Tính tổng điểm, mỗi 10.000 đồng được một điểm."""
    if not history:
        return 0
    return history[0] // 10_000 + total_points(history[1:])


def count_big(history: List[int], threshold: int) -> int:
    """Đếm số hóa đơn có giá trị lớn hơn hoặc bằng ngưỡng."""
    if not history:
        return 0
    current_count = 1 if history[0] >= threshold else 0
    return current_count + count_big(history[1:], threshold)


def largest(history: List[int]) -> Optional[int]:
    """Trả về hóa đơn lớn nhất, hoặc None nếu lịch sử rỗng."""
    if not history:
        return None
    largest_rest = largest(history[1:])
    if largest_rest is None or history[0] > largest_rest:
        return history[0]
    return largest_rest


def tier(points: int) -> str:
    """Xác định hạng theo tổng điểm tích lũy."""
    if points >= 500:
        return "Vàng"
    if points >= 100:
        return "Bạc"
    return "Thành viên"
