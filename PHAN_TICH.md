# Phân tích lỗi và tối ưu phân trang lịch sử đơn hàng

## 1. Tính số trang (`total_pages`)
- Với `7` đơn và `3` đơn mỗi trang, `7 // 3` bằng `2`. Phép chia lấy phần nguyên bỏ đi phần dư `1` đơn nên trang cuối thiếu đơn không được tính thành một trang.
- Công thức làm tròn lên chỉ dùng phép tính số nguyên (với `n_orders >= 0` và `size > 0`):
  `total_pages(n_orders, size) = (n_orders + size - 1) // size`
  (Nếu `n_orders <= 0` hoặc `size <= 0` thì trả về `0`).
- Kiểm tra với `size = 3`:
  - `6` đơn: `(6 + 3 - 1) // 3 = 8 // 3 = 2`
  - `7` đơn: `(7 + 3 - 1) // 3 = 9 // 3 = 3`
  - `0` đơn: `(0 + 3 - 1) // 3 = 2 // 3 = 0`

## 2. Lỗi trang 1 và vị trí trong `newest_first`
- Với trang `1` và `size = 3`, mã cũ tính `start = 1 * 3 = 3`, khiến trang 1 bắt đầu từ phần tử chỉ số `3` (`DH8004`) thay vì đầu danh sách.
- Đơn mới nhất nằm ở chỉ số `0` trong `newest_first`.
- Vì đánh số trang bắt đầu từ `1`, trang `page` cần bỏ qua `(page - 1) * size` phần tử đầu tiên (với trang `1`, số phần tử bỏ qua là `(1 - 1) * 3 = 0`).

## 3. Lỗi trang 0 và điều kiện kiểm tra đầu vào
- Với `page = 0`, mã cũ tính `start = 0 * 3 = 0` rồi cắt `newest_first[0:3]`, vô tình trả về 3 đơn mới nhất cho một trang không hợp lệ.
- Trước khi lấy đơn, cần kiểm tra:
  - `size <= 0` hoặc `len(orders) == 0`
  - `page < 1` (trang `0` hoặc số âm)
  - `page > total_pages(len(orders), size)` (vượt quá tổng số trang)
  Nếu rơi vào các trường hợp này thì trả về `[]`.

## 4. Chi phí bộ nhớ của `orders[::-1]`
- Lát cắt `orders[::-1]` tạo ra một danh sách mới chứa toàn bộ phần tử theo chiều ngược lại. Với khách có `50.000` đơn, thao tác này tạo thêm `50.000` phần tử trong bộ nhớ phụ.
- Bộ nhớ phụ của `get_page` hiện tại là `O(n)` với `n` là số lượng đơn hàng.

## 5. Truy cập trực tiếp trên `orders` và chạy tay trang 2
- Với `orders` có độ dài `n` (cũ ở đầu `0`, mới nhất ở cuối `n - 1`), đơn mới nhất của trang `page` nằm ở chỉ số:
  `start_idx = (n - 1) - (page - 1) * size`
- Duyệt lùi về tối đa `size` phần tử đến chỉ số:
  `end_idx = max(0, start_idx - size + 1)`
  rồi gom từng phần tử `orders[idx]` với `idx` giảm dần từ `start_idx` về `end_idx`. Cách này chỉ tạo list kết quả có tối đa `size` phần tử mà không sao chép hay đảo ngược toàn bộ `orders`.
- Chạy tay với trang `2` (`n = 7`, `page = 2`, `size = 3`):
  - `start_idx = (7 - 1) - (2 - 1) * 3 = 6 - 3 = 3` (`orders[3]` là `'DH8004'`)
  - `end_idx = max(0, 3 - 3 + 1) = 1` (`orders[1]` là `'DH8002'`)
  - Duyệt `idx` từ `3` xuống `1`: lấy `'DH8004'`, `'DH8003'`, `'DH8002'`.

## 6. Bảng độ phức tạp của `get_page` (theo `n` và `size`)

| Phiên bản `get_page` | Thời gian | Bộ nhớ phụ |
| :--- | :--- | :--- |
| Trước khi sửa | `O(n)` | `O(n)` |
| Sau khi sửa | `O(size)` | `O(size)` |