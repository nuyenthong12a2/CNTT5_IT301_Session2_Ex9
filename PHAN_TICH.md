# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `str` dạng "HH:MM" | `int` từ 0 đến 23, ví dụ "20:15" → 20 | " 09:05 " → 9 (bỏ khoảng trắng); "24:10", "07:60", "9:05", "ab:cd", "" → `None` |
| `count_by_hour(times)` | `list[str]` | tuple `(list 24 số nguyên, số dòng lỗi)` | Dòng lỗi không làm dừng chương trình, chỉ tăng số dòng lỗi; danh sách rỗng → `([0]*24, 0)` |
| `peak_hour_message(times)` | `list[str]` | `str`, ví dụ "Giờ cao điểm: 20:00 - 20:59 (3 đơn). Bỏ qua 3 dòng lỗi." | Hai giờ bằng nhau → chọn giờ sớm hơn; giờ 0 → "00:00 - 00:59"; rỗng hoặc toàn lỗi → "Chưa có đơn hàng hợp lệ. Bỏ qua k dòng lỗi." |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Bài toán chỉ hỏi "giờ nào có nhiều đơn nhất", nên chỉ cần biết số đơn của từng giờ,
không cần biết đơn nào đặt lúc nào. Mỗi giờ hợp lệ chỉ có 24 khả năng (0 đến 23),
nên 24 ô đếm chứa đủ thông tin cần thiết. Số ô không tăng theo số đơn nên bộ nhớ phụ là O(1).

| Giờ | Số đơn |
|---|---|
| 20 | 3 |
| (điền các giờ còn lại, tự đếm từ dữ liệu ở cuối khung_gio.py) | |

## 3. Các bước kiểm tra trong parse_hour

1. Dùng `strip()` bỏ khoảng trắng hai đầu.
2. Kiểm tra độ dài đúng 5 ký tự (loại "9:05", "").
3. Kiểm tra ký tự vị trí số 2 là dấu `:`.
4. Kiểm tra hai ký tự giờ và hai ký tự phút đều là chữ số (loại "ab:cd").
5. Đổi sang số bằng `int()`.
6. Kiểm tra giờ ≤ 23 và phút ≤ 59 (loại "24:10", "07:60"). Hợp lệ thì trả về giờ.

Phải kiểm tra độ dài và dấu `:` trước khi gọi `int()` vì `int("ab")` ném `ValueError`
làm chương trình dừng. Ngoài ra `int(" 9")` hay `int("+9")` vẫn chạy được dù chuỗi
sai định dạng, nên nếu không kiểm tra hình dạng trước thì chuỗi sai có thể lọt qua.

## 4. Mã giả của peak_hour_message

```
counts, invalid = count_by_hour(times)
best_hour = 0
for h from 1 to 23:
    if counts[h] > counts[best_hour]:      # dùng '>' chứ không dùng '>='
        best_hour = h
if counts[best_hour] == 0:
    return "Chưa có đơn hàng hợp lệ. Bỏ qua <invalid> dòng lỗi."
return "Giờ cao điểm: <best_hour:02d>:00 - <best_hour:02d>:59 (<counts[best_hour]> đơn). Bỏ qua <invalid> dòng lỗi."
```

Chỗ bảo đảm chọn giờ sớm hơn khi bằng nhau: vòng lặp duyệt từ giờ nhỏ đến lớn và chỉ
đổi `best_hour` khi `counts[h]` lớn hơn hẳn (`>`). Khi bằng nhau thì giữ giờ đã có, tức giờ sớm hơn.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n + 24) = O(n) | O(1) |

So với cách lưu tất cả các giờ vào một list rồi sắp xếp: cách đó tốn O(n log n) thời gian
và O(n) bộ nhớ phụ. Cách 24 ô đếm chỉ duyệt một lần, tốn O(n) thời gian và O(1) bộ nhớ,
phù hợp khi có hàng trăm nghìn đơn mỗi ngày cho nhiều gian hàng chạy cùng lúc.

## 6. Thêm khung giờ vắng nhất

Không cần thêm cấu trúc dữ liệu mới, vẫn dùng 24 ô đếm. Chỉ cần thêm một vòng duyệt 24 ô,
bỏ qua các ô bằng 0 và tìm ô có giá trị nhỏ nhất (dùng `<` để khi bằng nhau vẫn giữ giờ sớm hơn).
Độ phức tạp không đổi: vẫn O(n) thời gian và O(1) bộ nhớ, vì thêm 24 bước là hằng số.