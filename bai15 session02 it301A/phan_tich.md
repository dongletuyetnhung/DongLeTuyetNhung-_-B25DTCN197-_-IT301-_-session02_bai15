## Phân tích và phản biện mã AI: `loyal_customers` (`PHAN_TICH.md`)

### (1) Tìm dữ liệu làm lộ lỗi

| STT | Bộ dữ liệu (`buyers`, `min_orders`) | Kết quả đúng | Kết quả thực tế (mã AI) | Đúng / Sai | Sau khi sửa |
| :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | `(["KH01", "KH01"], 2)` | `["KH01"]` | `[]` | Sai | Đúng |
| 2 | `(["kh03 ", "KH03"], 2)` | `["KH03"]` | `[]` | Sai | Đúng |
| 3 | `(["KH09", "KH09", "KH02", "KH02"], 2)` | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai | Đúng |
| 4 | `(["KH01", "KH01", "KH02"], 2)` | `["KH01"]` | `["KH01"]` | Đúng | Đúng |
| 5 | `(["KH01", "KH02"], 2)` | `[]` | `[]` | Đúng | Đúng |
| 6 | `([], 2)` | `[]` | `[]` | Đúng | Đúng |
| 7 | 50.000 đơn của 25.000 khách (mỗi khách 2 đơn), `min_orders = 2` | 25.000 mã tăng dần | Chạy rất chậm (khoảng vài giây đến vài chục giây) | Sai (hiệu năng) | Đúng |

---

### (2) Phân tích chi tiết

#### 1. Các lỗi trong mã gốc của AI

- **Lỗi 1 — Sai điều kiện ngưỡng (`>` thay vì `>=`):**
  - **Dòng gây lỗi:** `if buyers.count(b) > min_orders and b not in result:`
  - **Nguyên nhân:** Đề yêu cầu khách có **từ `min_orders` đơn trở lên** (`>=`), nhưng mã AI viết `>` nên khách có đúng `min_orders` đơn bị loại.
  - **Bảng chạy tay trên bộ nhỏ nhất gây lỗi (`buyers = ["KH01", "KH01"]`, `min_orders = 2`):**
    - Lượt 1: `b = "KH01"`, `buyers.count("KH01") == 2`, `2 > 2` là `False` -> không thêm.
    - Lượt 2: `b = "KH01"`, `buyers.count("KH01") == 2`, `2 > 2` là `False` -> không thêm.
    - Kết quả trả về: `[]` (sai, lẽ ra là `["KH01"]`).

- **Lỗi 2 — Không chuẩn hóa mã khách (chữ hoa và xóa khoảng trắng):**
  - **Dòng gây lỗi:** `if buyers.count(b) > min_orders and b not in result:` và `result.append(b)`
  - **Nguyên nhân:** Không chuẩn hóa `b.strip().upper()`, nên `"kh03 "` và `"KH03"` bị tính tách rời và kết quả không chuẩn hóa thành chữ hoa không khoảng trắng.
  - **Bảng chạy tay trên bộ nhỏ nhất gây lỗi (`buyers = ["kh03 ", "KH03"]`, `min_orders = 2`):**
    - Lượt 1: `b = "kh03 "`, `buyers.count("kh03 ") == 1` -> không đạt.
    - Lượt 2: `b = "KH03"`, `buyers.count("KH03") == 1` -> không đạt.
    - Kết quả trả về: `[]` (sai, lẽ ra là `["KH03"]`).

- **Lỗi 3 — Kết quả không sắp xếp tăng dần theo mã:**
  - **Dòng gây lỗi:** `return result` (không gọi `sorted(result)` hoặc `result.sort()`).
  - **Nguyên nhân:** `result` ghi nhận theo thứ tự lần đầu gặp khách trong `buyers` chứ không xếp tăng dần.
  - **Bảng chạy tay trên bộ nhỏ nhất gây lỗi (`buyers = ["KH09", "KH09", "KH02", "KH02"]`, `min_orders = 2`):**
    - Lượt 1–2: `b = "KH09"` (đếm được 2, giả sử ngưỡng `>= 2`) -> `result = ["KH09"]`.
    - Lượt 3–4: `b = "KH02"` (đếm được 2) -> `result = ["KH09", "KH02"]`.
    - Trả về `["KH09", "KH02"]` (sai thứ tự, lẽ ra là `["KH02", "KH09"]`).

#### 2. Đếm số phép so sánh, Big-O thật và thời gian với 50.000 đơn
- Với $n$ đơn của $n$ khách khác nhau:
  - Mỗi lần gọi `buyers.count(b)` duyệt toàn bộ danh sách độ dài n, thực hiện n phép so sánh. Chạy trong vòng lặp n lần tốn n \times n = n^2 phép so sánh.
  - `b not in result` duyệt tối đa $k$ phần tử trong `result` (k \le n); trong trường hợp xấu nhất khi cả $n$ khách đều xuất hiện, tổng số lần so sánh của `not in result` là 0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}.
- **Big-O thực sự của mã AI:**
  - **Thời gian:** O(n^2) (không phải O(n) như AI giải thích).
  - **Bộ nhớ phụ:** O(n) trong trường hợp xấu nhất khi `result` chứa tới n mã khách (không phải O(1)).
- **Thời gian đo với 50.000 đơn:** Với n = 50.000, n^2 = 2,5 \times 10^9 bước kiểm tra; ở máy cá nhân thường mất khoảng vài giây đến vài chục giây tùy tải máy và cách tạo dữ liệu.

#### 3. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã AI | Quyết định | Lý do |
| :--- | :---: | :--- |
| Khởi tạo `result = []` và lặp qua từng phần tử | Giữ | Cần duyệt qua danh sách đơn và tích lũy danh sách khách đạt ngưỡng. |
| Điều kiện đếm `>` và thêm thẳng `b` chưa chuẩn hóa | Sửa | Đổi thành `>=` trên danh sách đã chuẩn hóa `b.strip().upper()`, tránh trùng lặp. |
| Trả về trực tiếp `result` chưa sắp xếp | Sửa | Sắp xếp tăng dần (`sorted(...)`) trước khi trả về theo yêu cầu kho hàng. |
| Chú thích khẳng định độ phức tạp `O(n), bộ nhớ phụ O(1)` | Loại bỏ | Lời giải thích sai thực tế thuật toán ($O(n^2)$ thời gian, tối đa $O(n)$ bộ nhớ cho `result`). |

#### 4. Giải pháp thứ hai (`loyal_customers_fast`) và so sánh hai giải pháp
- **Ý tưởng giải pháp thứ hai (không dùng `set`, `dict`, `collections`):**
  1. Tạo danh sách `normalized = [b.strip().upper() for b in buyers if b.strip()]` (nếu có chuỗi rỗng sau `strip()`, bỏ qua hoặc xử lý tùy dữ liệu).
  2. Sắp xếp `normalized.sort()` — chi phí O(n \log n) bằng Timsort của Python.
  3. Duyệt một lượt trên `normalized` đã sắp xếp: các mã giống nhau nằm liền kề nhau nên đếm số lần xuất hiện liên tiếp chỉ bằng một biến `count`, thêm vào `result` khi `count >= min_orders` và trả về `result` (vốn đã tăng dần).
- **So sánh hai giải pháp theo 5 tiêu chí:**
  - **Thời gian (Big-O):** `loyal_customers` (dùng `count()`) là O(n^2); `loyal_customers_fast` (sort + đếm dãy liên tiếp) là O(n \log n).
  - **Bộ nhớ phụ (Big-O):** `loyal_customers` là O(n) cho `result`; `loyal_customers_fast` là O(n) do tạo `normalized` độ dài $n$ (và `result` tối đa $n$).
  - **Thời gian đo với 50.000 đơn:** `loyal_customers` chậm rõ rệt (vài giây tới vài chục giây); `loyal_customers_fast` chạy nhanh, chỉ khoảng vài chục mili-giây đến dưới 1 giây.
  - **Độ dễ đọc:** `loyal_customers` ngắn gọn, trực quan cho người mới đọc; `loyal_customers_fast` thêm bước chuẩn hóa + sắp xếp + đếm cụm liên tiếp nhưng vẫn rõ ràng, chuẩn mực.
  - **Mức phù hợp (100 đơn vs 50.000 đơn):** Với 100 đơn cả hai đều tức thì; với 50.000 đơn (hoặc gian hàng lớn hơn) `loyal_customers_fast` phù hợp hơn hẳn nhờ tránh độ phức tạp bậc hai.
- **Lựa chọn cho báo cáo quý:** Chọn `loyal_customers_fast` vì đáp ứng đúng quy tắc nghiệp vụ, không sửa danh sách gốc, không dùng cấu trúc bảng băm ngoài phạm vi buổi học, và chạy ổn định với 50.000 đơn.