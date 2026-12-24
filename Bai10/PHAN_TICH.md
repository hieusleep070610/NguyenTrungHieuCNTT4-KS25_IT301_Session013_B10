# Phân tích và thiết kế: đối soát chuyến và thanh toán

## 1. Input / Output


| Hàm / phương thức | Đầu vào (kiểu dữ liệu)                                                                   | Trả về khi hợp lệ                                                                                   | Trả về trong các bẫy                                                                  |
| --------------------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `reconcile`           | `trips`: list các mã chuyến (`str`); `payments`: list các tuple `(mã chuyến, số tiền)` | Dict gồm 3 khóa, mỗi khóa chứa một list mã chuyến theo đúng thứ tự xuất hiện đầu tiên. | Xử lý mã trùng, mã khác chữ hoa/thường, thanh toán trùng và danh sách rỗng. |
| `report`              | `result`                                                                                       | List gồm 3 chuỗi báo cáo theo đúng thứ tự quy định.                                           | List rỗng                                                                                |

## 2. Chạy tay reconcile của kịch bản


| Bước           | Cấu trúc phụ 1                | Cấu trúc phụ 2                     | Cấu trúc phụ 3                           |
| ---------------- | -------------------------------- | ------------------------------------- | ------------------------------------------- |
| Duyệt`trips`    | `trip_codes`                     | `trip_order`                          | Không có                                  |
| Duyệt`payments` | `payment_counts`                 | `payment_order`                       | Không có                                  |
| So sánh         | ``unpaid = ["CX0002", "CX0004"]` | ``payments_without_trip = ["CX0009"]` | `duplicate_payments = ["CX0001", "CX0009"]` |

## 3. Thiết kế cấu trúc phụ

- **List **`trip_order`**:** Lưu mã chuyến theo thứ tự xuất hiện đầu tiên.
- **Dict **`payment_counts`**:** Lưu mã chuyến và số lần thanh toán tương ứng.
- **List **`payment_order`**:** Lưu mã thanh toán theo thứ tự xuất hiện đầu tiên.
- **List **`unpaid`**:** Lưu các mã chuyến chưa được thanh toán.
- **List **`payments_without_trip`**:** Lưu các mã thanh toán không có chuyến tương ứng.
- **List **`duplicate_payments`**:** Lưu các mã có từ hai lần thanh toán trở lên.


## 4. Vì sao không dùng list(set(...))

Không dùng `list(set(...))` vì `set` không đảm bảo giữ thứ tự xuất hiện ban đầu.

Vd ["CX0003", "CX0001", "CX0002", "CX0003"]

Kết quả ["CX0001", "CX0002", "CX0003"]

## 5. Chi phí nếu tra trên list

Nếu sử dụng `in` trên list có 200.000 mã thanh toán:

+Một lần tìm kiếm trong trường hợp xấu nhất cần 200.000 phép so sánh.

+Có 200.000 chuyến cần kiểm tra.

Độ phức tạp thành O(n^2) tức 200000^2

## 6. Bộ dữ liệu thử


| Đầu vào                                       | Kết quả mong đợi           | Kết quả chạy thật          |
| ------------------------------------------------ | ------------------------------ | ------------------------------ |
| `trips=[]`, `payments=[]`                        | Cả 3 danh sách rỗng.        | Cả 3 danh sách rỗng.        |
| `trips=["CX001","CX001"]`, `payments=[]`         | Chưa thanh toán:`["CX001"]`. | Chưa thanh toán:`["CX001"]`. |
| `trips=["cx001 "]`, `payments=[("CX001",10000)]` | Cả 3 danh sách rỗng.        | Cả 3 danh sách rỗng.        |

## 7. Độ phức tạp


| Hàm        | Thời gian | Bộ nhớ phụ |
| ----------- | ---------- | ------------- |
| `reconcile` | O(n)       | O(n)          |
| `report`    | O(n)       | O(n)          |
