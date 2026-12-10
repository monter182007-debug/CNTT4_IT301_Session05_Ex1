# Phân tích và thiết kế: thẻ thành viên Highlands Coffee

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / dữ liệu sai |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không có | In từng hóa đơn theo thứ tự, ví dụ `1. 45.000đ`, rồi in `Điểm: 51 - Hạng: Bạc`. | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Chuỗi số tiền; phải chuyển được thành số nguyên trong khoảng 1.000–5.000.000. | Thêm vào cuối lịch sử, in `Đã thêm hóa đơn 95.000đ. Điểm mới: 60.` | Chuỗi rỗng, chữ, số thập phân, số dưới 1.000 hoặc trên 5.000.000: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; lịch sử không đổi. |
| 3. Đếm hóa đơn lớn | Ngưỡng là số nguyên dương. | Đếm hóa đơn có số tiền `>=` ngưỡng, ví dụ `Có 4 hóa đơn từ 60.000đ trở lên.` | Chữ, số thập phân, 0 hoặc số âm: `Lỗi: Ngưỡng phải là số nguyên dương`. |
| 4. Hóa đơn lớn nhất | Không có | In `Hóa đơn lớn nhất: 210.000đ`. | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát | Lựa chọn `5`. | In `Cảm ơn quý khách. Hẹn gặp lại!` rồi dừng. | Lựa chọn khác `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

Menu in tiêu đề `===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====`, năm lựa chọn và lời nhắc `Chọn chức năng (1-5): `. Nếu input kết thúc đột ngột (EOF), chương trình thoát gọn.

### Bốn bẫy dữ liệu

1. **Lịch sử rỗng hoặc một hóa đơn:** tổng điểm và số hóa đơn đạt ngưỡng đều bằng 0 khi danh sách rỗng; `largest([])` trả `None`. Với một hóa đơn, hàm lớn nhất trả đúng hóa đơn đó.
2. **Ranh giới tính điểm:** điểm hóa đơn là `amount // 10.000`; 9.999đ được 0 điểm, 10.000đ được 1 điểm, 19.999đ vẫn được 1 điểm.
3. **Dữ liệu tiền/ngưỡng không hợp lệ:** hóa đơn phải là số nguyên từ 1.000 đến 5.000.000; ngưỡng phải là số nguyên dương. Lỗi được báo đúng thông điệp và không thêm hóa đơn sai vào lịch sử.
4. **Bằng đúng ngưỡng và lựa chọn menu sai:** hóa đơn có giá trị bằng ngưỡng vẫn được đếm; lựa chọn menu ngoài 1–5 báo lỗi rồi hỏi lại, không làm dừng chương trình.

## 2. Luồng chương trình

1. Khởi tạo lịch sử bằng bản sao của `SAMPLE_BILLS`.
2. In menu và đọc lựa chọn.
3. Lựa chọn 1 gọi `show_history`: in hóa đơn có đánh số; khi có dữ liệu, tính tổng điểm và hạng.
4. Lựa chọn 2 đọc chuỗi tiền và gọi `add_bill`. Chỉ sau khi chuyển đổi và kiểm tra được số tiền hợp lệ, hàm mới thêm hóa đơn; CLI in tổng điểm mới.
5. Lựa chọn 3 đọc ngưỡng, kiểm tra số nguyên dương rồi gọi `count_big`.
6. Lựa chọn 4 gọi `largest`; kết quả `None` được xử lý riêng.
7. Lựa chọn 5 in lời chào và kết thúc. Lựa chọn sai báo lỗi, sau đó vòng lặp hiển thị lại menu.

`total_points`, `count_big`, `largest` và `add_bill` là các hàm nghiệp vụ: không gọi `input()` hay `print()`. Các hàm đệ quy chỉ đọc lịch sử, không sửa danh sách.

## 3. Thiết kế các hàm đệ quy

### `total_points(bills)`

- **Trường hợp cơ sở:** `bills` rỗng thì trả về `0`.
- **Bước đệ quy:** lấy `bills[0] // 10000`, cộng với `total_points(bills[1:])`.
- **Vì sao dừng:** mỗi lần gọi bỏ phần tử đầu, nên độ dài danh sách giảm một; danh sách hữu hạn cuối cùng trở thành rỗng.

### `count_big(bills, threshold)`

- **Trường hợp cơ sở:** danh sách rỗng trả về `0`.
- **Bước đệ quy:** cộng `1` nếu `bills[0] >= threshold`, nếu không cộng `0`, rồi cộng kết quả của `count_big(bills[1:], threshold)`.
- **Vì sao dừng:** mỗi lời gọi xử lý một phần tử và gọi tiếp trên danh sách ngắn hơn một phần tử, cho đến danh sách rỗng.

### `largest(bills)`

- **Trường hợp cơ sở:** danh sách rỗng trả về `None`; danh sách một phần tử trả về chính phần tử đó.
- **Bước đệ quy:** tìm giá trị lớn nhất trong `bills[1:]`, rồi so sánh với `bills[0]`.
- **Vì sao dừng:** độ dài danh sách giảm một ở mỗi lời gọi và cuối cùng còn một phần tử hoặc rỗng.

### Chuỗi lời gọi `total_points([45000, 120000, 59000])`

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21 điểm
```

## 4. Hội viên có 5.000 hóa đơn

Độ sâu lời gọi đệ quy tăng theo số hóa đơn. Python thường giới hạn độ sâu khoảng 1.000 lời gọi (giá trị thực tế có thể xem bằng `sys.getrecursionlimit()`). Vì vậy, với 5.000 hóa đơn, các hàm thường chạm giới hạn trước trường hợp cơ sở và phát sinh `RecursionError`. CLI bắt lỗi này và báo `Lỗi: Lịch sử quá dài để xử lý bằng đệ quy.`; hàm nghiệp vụ không che giấu lỗi.

Nếu không tính giới hạn đệ quy, mỗi danh sách được duyệt có O(n) bước và cần O(n) khung lời gọi trên ngăn xếp. Tuy nhiên, `bills[1:]` tạo bản sao danh sách con ở mỗi bước: tổng lượng sao chép và bộ nhớ tạm có thể là O(n²). Do đó lịch sử lớn vừa có nguy cơ `RecursionError`, vừa tốn thời gian và bộ nhớ đáng kể. Bộ kiểm tra dùng 500 hóa đơn để xác nhận các hàm vẫn hoàn tất trong giới hạn thời gian; 5.000 hóa đơn minh họa giới hạn của cách đệ quy này.
