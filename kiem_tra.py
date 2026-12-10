"""Bộ kiểm thử độc lập cho bài tập tích điểm."""

import ast
import os
import subprocess
import sys
from pathlib import Path

from tich_diem import count_big, largest, total_points


ROOT = Path(__file__).resolve().parent


def run_cli(user_input: str) -> str:
    environment = os.environ.copy()
    environment["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        input=user_input,
        text=True,
        encoding="utf-8",
        capture_output=True,
        cwd=str(ROOT),
        env=environment,
        timeout=10,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout


def test_total_points() -> None:
    assert total_points([]) == 0
    assert total_points([9_999, 10_000, 45_000, 120_000]) == 17


def test_count_big() -> None:
    assert count_big([], 1) == 0
    assert count_big([1_000, 2_000, 1_999, 2_000], 2_000) == 2


def test_largest() -> None:
    assert largest([]) is None
    assert largest([45_000]) == 45_000
    assert largest([45_000, 120_000, 59_000, 120_000]) == 120_000


def test_recursion_and_immutability() -> None:
    history = [45_000, 120_000, 59_000]
    original = history.copy()
    assert total_points(history) == 21
    assert count_big(history, 60_000) == 1
    assert largest(history) == 120_000
    assert history == original

    source = (ROOT / "tich_diem.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    functions = {
        node.name: node
        for node in tree.body
        if isinstance(node, ast.FunctionDef)
    }
    for name in ("total_points", "count_big", "largest"):
        assert not any(
            isinstance(node, (ast.For, ast.While))
            for node in ast.walk(functions[name])
        )


def test_cli_history_and_largest() -> None:
    output = run_cli("2\n45000\n1\n4\n5\n")
    assert "Đã thêm hóa đơn 45.000đ. Điểm mới: 4." in output
    assert "1. 45.000đ" in output
    assert "Điểm: 4 - Hạng: Thành viên" in output
    assert "Hóa đơn lớn nhất: 45.000đ" in output
    assert "Cảm ơn quý khách. Hẹn gặp lại!" in output


def test_cli_invoice_validation() -> None:
    output = run_cli("2\nabc\n2\n999\n2\n5000001\n2\n10000\n5\n")
    error = "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    assert output.count(error) == 3
    assert "Đã thêm hóa đơn 10.000đ. Điểm mới: 1." in output


def test_cli_menu_and_threshold_validation() -> None:
    output = run_cli("9\n2\n45000\n3\nabc\n3\n45000\n5\n")
    assert (
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        in output
    )
    assert "Lỗi: Ngưỡng phải là số nguyên dương" in output
    assert "Có 1 hóa đơn từ 45.000đ trở lên." in output


def run_tests() -> int:
    tests = [
        test_total_points,
        test_count_big,
        test_largest,
        test_recursion_and_immutability,
        test_cli_history_and_largest,
        test_cli_invoice_validation,
        test_cli_menu_and_threshold_validation,
    ]
    failures = 0
    for index, test in enumerate(tests, start=1):
        try:
            test()
            print(f"[PASS] Item {index}/7: {test.__name__}")
        except Exception as error:
            failures += 1
            print(f"[FAIL] Item {index}/7: {test.__name__}: {error}")
    print(f"Result: {len(tests) - failures}/7 passed.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(run_tests())
