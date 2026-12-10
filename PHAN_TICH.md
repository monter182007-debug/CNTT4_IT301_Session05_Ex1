# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                    | Thông báo trong các bẫy                                                                                         |
| --------- | ------------------- | ------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| 1         | Không có            | Hiển thị ra các hóa đơn và hạng             | Chưa có hóa đơn nào                                                                                             |
| 2         | int                 | Đã thêm hóa đơn thành công và hiển thị điểm | Số tiền ngoài 1.000–5.000.000 hoặc không phải số nguyên:`Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` |
| 3         | int                 | In số hóa đơn có trong ngưỡng vừa nhập      | +) Ngưỡng không phải số nguyên dương: **`Lỗi: Ngưỡng phải là số nguyên dương`.**                                |
| 4         | Không               | In số hóa đơn lớn nhất                      | Nếu ko có in ra Chưa có hóa đơn nào                                                                             |
| 5         | int                 | In ra `Cảm ơn quý khách. Hẹn gặp lại!`      | Nếu ko hợp lệ in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5`                                           |

## 2. Luồng chương trình

+) 1. Hiện menu, Và cho người dùng chọn chức năng

    +) 2 . Chọn chức năng 1: Xem lịch sử và điểm:

    	-) Nếu có hóa đơn: Hiển thị ra từng hóa đơn kèm theo điểm vào số 		 hạng

    	-)Nếu ko có: In ra Chưa có hóa đơn nào

    +) 3. Chọn chức năng 2: Thêm hóa đơn

    	-) Đầu tiên người dùng nhập vào số tiền thỏa mãn vào yêu cầu

    		+) Nếu thỏa mãn : Hiển thị ra "Đã thêm hóa đơn số tiền và điểm

    		+) Nếu tiền ngoài khoảng 10000 - 5000000 và ko phải số

    		nguyên in lỗi

    +4. Chức năng 3: Điếm hóa đơn lớn

    	-) Đầu tiên : Cho người dùng nhập ngưỡng tiền

    		+)Nếu thỏa mãn: In ra số hóa đơn trong ngưỡng đó

    		+) Nếu ngưỡng không phải số nguyên dương: In `Lỗi: Ngưỡng phải là số nguyên dương`

    +) 5. Chức năng 5: Thoát

    	+) Chọn 5 : Thoát chương trình và in Cảm ơn hẹn gặp lại

    	+Lỗi in : `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 3. Ba hàm đệ quy

| Hàm          | Trường hợp cơ sở            | Bước đệ quy                       | Vì sao dừng                                         |
| ------------ | --------------------------- | --------------------------------- | --------------------------------------------------- |
| total_points | Khi danh sách rỗng trả về 0 | `point + total_points(bills[1:])` | Vì đến một lúc mảng rỗng thì sẽ dừng trả ra kết quả |
| count_big    | Khi danh sách rỗng trả về 0 | `count_big(bills[1:],threshold)`  | Vì đến một lúc mảng rỗng thì sẽ dừng trả ra kết quả |
| largest      |                             |                                   |                                                     |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

total_points([45000, 120000, 59000])
-> (45000 // 10000) + total_points([120000, 59000])
-> 4 + total_points([120000, 59000])
-> (120000 // 10000) + total_points([59000])
-> 12 + total_points([59000])
-> (59000 // 10000) + total_points([])
-> 5 + total_points([])
-> 0 [Trường hợp cơ sở: danh sách rỗng]

5 + 0 = 5 (trả về cho total_points([59000]))
12 + 5 = 17 (trả về cho total_points([120000, 59000]))
4 + 17 = 21 (kết quả cuối cùng của total_points([45000, 120000, 59000]))

## 4. Hội viên có 5.000 hóa đơn

**Vượt quá giới hạn độ sâu đệ quy tối đa)** và dừng chương trình nếu không xử lý/điều chỉnh.**vượt quá giới hạn độ sâu đệ quy tối đa)** và dừng chương trình nếu không xử lý/điều chỉnh.

Vì với 5.000 hóa đơn cần độ sâu ~5.000 tầng, vượt mức giới hạn đệ quy mặc định (~1.000) của Python
