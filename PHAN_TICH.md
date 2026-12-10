# Bài 1: Hệ thống tích điểm thẻ thành viên Highlands Coffee

## Quy ước

- Lịch sử là danh sách số nguyên không âm, mỗi số là giá trị một hóa đơn (đồng).
- Điểm của một hóa đơn là `amount // 10.000`; tổng điểm là tổng điểm của mọi hóa đơn.
- Hạng được xác định theo tổng điểm: dưới 100 là **Thành viên**, từ 100 đến 499 là **Bạc**, từ 500 trở lên là **Vàng**. Repository ban đầu trống nên đây là các ngưỡng mặc định được chọn cho bài làm; nếu đề gốc quy định ngưỡng khác, chỉ cần cập nhật hàm `tier`.
- Các hàm nghiệp vụ chỉ nhận dữ liệu và trả kết quả, không đọc bàn phím, không in màn hình, và không thay đổi lịch sử.

## Input/Output theo chức năng

| Chức năng | Input | Output thường | Trường hợp biên / dữ liệu không hợp lệ |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không có input bổ sung | In từng hóa đơn theo thứ tự, ví dụ `1. 45.000đ`, sau đó `Điểm: 4 - Hạng: Thành viên` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Số nguyên từ 1.000 đến 5.000.000 tại lời nhắc `Số tiền hóa đơn (đồng): ` | Thêm vào cuối lịch sử, in hóa đơn và tổng điểm mới, ví dụ `Đã thêm hóa đơn 45.000đ. Điểm mới: 4.` | Chữ, số thập phân, số nhỏ hơn 1.000 hoặc lớn hơn 5.000.000 đều in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; dữ liệu sai không được thêm. |
| 3. Đếm hóa đơn lớn | Số nguyên dương tại lời nhắc `Ngưỡng (đồng): ` | Đếm hóa đơn có giá trị **lớn hơn hoặc bằng** ngưỡng, ví dụ `Có 2 hóa đơn từ 50.000đ trở lên.` | Chữ, số thập phân, số 0 hoặc số âm in `Lỗi: Ngưỡng phải là số nguyên dương`. Lịch sử rỗng với ngưỡng hợp lệ cho kết quả 0. |
| 4. Hóa đơn lớn nhất | Không có input bổ sung | In hóa đơn lớn nhất, ví dụ `Hóa đơn lớn nhất: 120.000đ` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát | Chọn `5` | In `Cảm ơn quý khách. Hẹn gặp lại!` rồi kết thúc | Nếu luồng input kết thúc đột ngột (EOF), chương trình thoát gọn, không traceback. |

Menu in tiêu đề `===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====`, năm lựa chọn 1–5 và lời nhắc `Chọn chức năng (1-5): `. Chọn sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi tiếp tục hiện menu.

### Bốn bẫy dữ liệu cần chú ý

1. **Ranh giới tính điểm:** hóa đơn 9.999đ được 0 điểm; 10.000đ được 1 điểm; 19.999đ vẫn được 1 điểm. Dùng phép chia nguyên `//`, không làm tròn.
2. **Kiểu dữ liệu tiền:** `10000.5`, chuỗi chữ, chuỗi rỗng hoặc số nguyên quá lớn không hợp lệ. Chỉ nhận biểu diễn chuyển được thành số nguyên; giá trị hóa đơn còn phải nằm trong giới hạn cho phép.
3. **Ranh giới ngưỡng:** hóa đơn bằng đúng ngưỡng được tính vì điều kiện là `amount >= threshold`; ngưỡng 0 và ngưỡng âm không hợp lệ.
4. **Lịch sử rỗng:** tổng điểm và số hóa đơn đạt ngưỡng là 0; hóa đơn lớn nhất là `None`, để CLI in thông báo rỗng thay vì gọi `max()` hoặc phát sinh lỗi.

## Luồng chương trình

1. Khởi tạo `history` là danh sách rỗng.
2. In menu và đọc lựa chọn.
3. Với lựa chọn 1, in lịch sử; nếu có hóa đơn, tính tổng điểm bằng `total_points` và in hạng bằng `tier`.
4. Với lựa chọn 2, đọc và kiểm tra số tiền; dữ liệu hợp lệ được thêm vào cuối danh sách, sau đó tính lại tổng điểm.
5. Với lựa chọn 3, kiểm tra ngưỡng rồi gọi `count_big`.
6. Với lựa chọn 4, gọi `largest`; xử lý riêng kết quả `None`.
7. Với lựa chọn 5, in lời chào tạm biệt và kết thúc; các lựa chọn khác báo lỗi rồi lặp lại menu.

## Thiết kế các hàm đệ quy

### `total_points(history)`

- **Trường hợp cơ sở:** danh sách rỗng trả về `0`.
- **Bước đệ quy:** lấy điểm phần tử đầu (`history[0] // 10_000`) cộng với `total_points(history[1:])`.
- **Điều kiện dừng:** mỗi lời gọi bỏ đi đúng một phần tử đầu. Với danh sách hữu hạn có độ dài `n`, sau `n` bước danh sách trở thành rỗng và chạm trường hợp cơ sở.

### `count_big(history, threshold)`

- **Trường hợp cơ sở:** danh sách rỗng trả về `0`.
- **Bước đệ quy:** cộng `1` nếu phần tử đầu `>= threshold`, nếu không cộng `0`, rồi cộng kết quả đếm trên `history[1:]`.
- **Điều kiện dừng:** độ dài danh sách giảm một ở mỗi lời gọi và cuối cùng bằng 0.

### `largest(history)`

- **Trường hợp cơ sở:** danh sách rỗng trả về `None`.
- **Bước đệ quy:** tìm giá trị lớn nhất trong `history[1:]`, rồi so sánh với `history[0]`; nếu phần còn lại rỗng thì phần tử đầu chính là kết quả.
- **Điều kiện dừng:** mỗi lần gọi xử lý một danh sách ngắn hơn một phần tử, nên danh sách hữu hạn luôn đến trường hợp rỗng.

### Chuỗi lời gọi `total_points([45000, 120000, 59000])`

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21 điểm
```

## Tác động với 5.000 hóa đơn

Ba hàm trên được viết đệ quy theo yêu cầu, nên độ sâu lời gọi tăng tuyến tính theo số hóa đơn. Python giới hạn độ sâu đệ quy (thường khoảng 1.000; giá trị thực tế có thể xem bằng `sys.getrecursionlimit()`). Với 5.000 hóa đơn, thông thường lời gọi sẽ vượt giới hạn trước khi chạm trường hợp cơ sở và phát sinh `RecursionError`. CLI bắt lỗi này và báo `Lỗi: Lịch sử quá dài để xử lý bằng đệ quy.` để không kết thúc đột ngột; bản thân hàm nghiệp vụ vẫn để lỗi nổi lên thay vì che giấu nó. Không nên tăng giới hạn đệ quy tùy tiện vì giới hạn này giúp tránh tràn ngăn xếp.

Mỗi hàm xử lý `n` phần tử nên cần O(n) phép xử lý và có O(n) lời gọi đang chờ trên ngăn xếp. Do bước đệ quy dùng lát cắt `history[1:]`, Python còn phải sao chép các danh sách con: tổng số phần tử được sao chép có thể là O(n²), và các lát cắt đang được giữ trong lúc lời gọi chờ trả về cũng có thể tiêu tốn O(n²) bộ nhớ. Vì vậy, ở 5.000 phần tử hàm vừa có nguy cơ `RecursionError` vừa tốn bộ nhớ/thời gian đáng kể. Đó là hạn chế của cách đệ quy thuần túy theo yêu cầu bài tập; ứng dụng thực tế nên dùng vòng lặp hoặc cách duyệt không tạo lát cắt.
