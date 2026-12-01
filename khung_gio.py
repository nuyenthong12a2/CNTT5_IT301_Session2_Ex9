DIGITS = "0123456789"


def parse_hour(text):
    # Trả về giờ (int) nếu chuỗi hợp lệ, ngược lại trả về None
    s = text.strip()                                   # bẫy 1: bỏ khoảng trắng hai đầu
    if len(s) != 5 or s[2] != ":":                     # đúng 5 ký tự và có ':' ở giữa
        return None
    if not all(c in DIGITS for c in s[:2] + s[3:]):    # phải là chữ số thật
        return None
    hour, minute = int(s[:2]), int(s[3:])              # đến đây int() mới an toàn
    if hour > 23 or minute > 59:
        return None
    return hour


def count_by_hour(times):
    counts = [0] * 24            # 24 ô cố định => bộ nhớ phụ O(1)
    invalid = 0
    for t in times:              # duyệt đúng một lần => O(n)
        hour = parse_hour(t)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    counts, invalid = count_by_hour(times)
    best_hour = 0
    for h in range(1, 24):                    # duyệt từ giờ sớm đến muộn
        if counts[h] > counts[best_hour]:     # dùng '>' (không phải '>=') nên bằng nhau thì giữ giờ sớm hơn
            best_hour = h
    if counts[best_hour] == 0:                # bẫy 5: không có đơn hợp lệ
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return (f"Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 "
            f"({counts[best_hour]} đơn). Bỏ qua {invalid} dòng lỗi.")


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
