# Phân tích và thiết kế: báo cáo bán chạy FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `1. Xem báo cáo bán chạy` | Không nhập thêm | In danh sách `<stt>. <mã>: <tổng> máy` theo số lượng giảm dần, cùng số theo mã chữ tăng dần; sau đó là các dòng bỏ qua | Danh sách rỗng -> `Chưa có dòng bán`; không sửa `sales` |
| `2. Thêm dòng bán` | `str` (`model`, `qty`) | `Đã thêm dòng <số dòng>` (chưa lọc lỗi ngay, kiểm tra khi xuất báo cáo) | Dòng trống mã -> `Bỏ qua dòng <k>: mã máy trống`; số lượng không hợp lệ/0 -> `Bỏ qua dòng <k>: số lượng '<qty>' không hợp lệ` |
| `3. Đo bản cũ và bản mới` | Không nhập thêm (`500`, `1000`, `2000`, hạt giống `10`) | Bảng `n \| bản cũ (ms) \| bản mới (ms)` | Khớp kết quả `slow_report` và `sales_report` trước khi ghi nhận |
| `4. Thoát` | `str` (`"4"`) | `Tạm biệt!` rồi thoát vòng lặp | Chọn sai menu -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `sales = make_sales()` (9 dòng hóa đơn mẫu) và lặp menu `1..4` trong `main()`.
2. Với lựa chọn `1`: gọi `sales_report(sales)` (không làm thay đổi `sales`) rồi in từng dòng báo cáo và dòng bỏ qua.
3. Với lựa chọn `2`: đọc `model`, `qty`, gọi `add_sale(sales, model, qty)` và in `Đã thêm dòng <số dòng>`.
4. Với lựa chọn `3`: gọi `benchmark((500, 1000, 2000))` và in bảng thời gian của `slow_report` và `sales_report`; với `4`: in `Tạm biệt!` và thoát.

## 3. Vì sao slow_report chậm

- Phình dữ liệu trung gian: mỗi dòng hợp lệ gọi `units.extend([m] * int(q))`, tạo ra danh sách có tổng độ dài bằng tổng số máy bán ra.
- Đếm lặp `O(n^2)`: duyệt từng phần tử `m` trong `units` rồi gọi `units.count(m)` (quét lại toàn bộ `units`), khiến chi phí cộng dồn tăng rất mạnh khi số lượng bán lớn.
- Sắp xếp nổi bọt không cờ dừng: Bubble Sort duyệt đủ các cặp `(i, j)` với độ phức tạp `O(r^2)` trên `r` mẫu máy.

## 4. Thiết kế sales_report và vì sao cùng kết quả

- Cộng dồn trực tiếp vào `dict` `totals` theo khóa `model.strip().upper()` (thay vì nhân bản `units` và gọi `.count()`), đồng thời ghi nhận `skipped` theo đúng chỉ số dòng `1..len(sales)` và thông điệp lỗi gốc.
- Sắp xếp danh sách `(mã, tổng)` bằng Merge Sort theo khóa `(-total, model)` (`O(m log m)`), giữ nguyên thứ tự giảm dần theo số máy và tăng dần theo mã khi bằng nhau.
- Kết quả khớp `slow_report` trên mọi đầu vào vì quy tắc chuẩn hóa mã, kiểm tra số lượng hợp lệ, khóa sắp xếp và thứ tự ghép `lines + skipped` đều giống hệt, không sửa `sales`.

## 5. Bảng số đo trên máy của bạn

| n | bản cũ (ms) | bản mới (ms) |
|---|---|---|
|500 | 13.8 | 0.6|
|1000 | 31.1 | 1.9|
|2000 | 62.2 | 2.3|

Phiên bản Python, máy đo: Python 3.14.6, Windows 11 Home Single Language 64-bit, AMD Ryzen 5 7235HS (Lenovo LOQ 83JC, 24GB RAM).

- Trên bảng số đo, bản mới nhanh hơn khoảng `23.0x` ở `n = 500`, `16.4x` ở `n = 1000` và `27.0x` ở `n = 2000`; trên `200.000` dòng của `200` mẫu máy vẫn hoàn thành nhanh trong giới hạn kiểm thử.

## 6. Nghiên cứu mở rộng: collections.Counter

- `collections.Counter` tối ưu việc cộng dồn khóa bằng cài đặt C nội bộ của Python, nhưng `Counter.most_common()` chỉ sắp xếp theo tần suất giảm dần và không đảm bảo tie-break theo mã chữ tăng dần khi bằng số lượng.
- Do đó, khi dùng `Counter` cho bài này vẫn cần sắp xếp lại theo khóa `(-total, model)` để khớp `sales_report`.

Nguồn đã đọc:
- Tài liệu chuẩn Python: `collections.Counter`, `timeit`
- Tệp dự án trong `session-16-thuc-hanh-cli/bai-10`: `ban_chay.py`, `main.py`, `kiem_tra.py`, `nghien_cuu.py`
