"""Giao diện dòng lệnh cho hệ thống tích điểm Highlands Coffee."""

from typing import Optional

from tich_diem import count_big, largest, tier, total_points


def format_money(amount: int) -> str:
    """Định dạng tiền đồng với dấu chấm phân cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".") + "đ"


def show_menu() -> None:
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def read_integer(prompt: str) -> Optional[int]:
    try:
        return int(input(prompt).strip())
    except ValueError:
        return None


def main() -> None:
    history = []

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":
                if not history:
                    print("Chưa có hóa đơn nào.")
                else:
                    for index, amount in enumerate(history, start=1):
                        print(f"{index}. {format_money(amount)}")
                    points = total_points(history)
                    print(f"Điểm: {points} - Hạng: {tier(points)}")

            elif choice == "2":
                amount = read_integer("Số tiền hóa đơn (đồng): ")
                if amount is None or not 1_000 <= amount <= 5_000_000:
                    print("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
                else:
                    history.append(amount)
                    points = total_points(history)
                    print(
                        f"Đã thêm hóa đơn {format_money(amount)}. "
                        f"Điểm mới: {points}."
                    )

            elif choice == "3":
                threshold = read_integer("Ngưỡng (đồng): ")
                if threshold is None or threshold <= 0:
                    print("Lỗi: Ngưỡng phải là số nguyên dương")
                else:
                    number = count_big(history, threshold)
                    print(
                        f"Có {number} hóa đơn từ "
                        f"{format_money(threshold)} trở lên."
                    )

            elif choice == "4":
                amount = largest(history)
                if amount is None:
                    print("Chưa có hóa đơn nào.")
                else:
                    print(f"Hóa đơn lớn nhất: {format_money(amount)}")

            elif choice == "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                return

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except EOFError:
            return
        except RecursionError:
            print("Lỗi: Lịch sử quá dài để xử lý bằng đệ quy.")


if __name__ == "__main__":
    main()
