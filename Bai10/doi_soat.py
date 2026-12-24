"""Đối soát cuối ngày giữa nhật ký chuyến đi và nhật ký thanh toán của Xanh SM."""


def normalize(code):
    """Có sẵn. Mã chuyến chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def reconcile(trips, payments):
    """Trả dict ba danh sách: "chua_thanh_toan", "khong_co_chuyen", "thanh_toan_trung"."""
    trip_codes = set()
    trip_order = []
    for code in trips:
        normalized_code = normalize(code)
        if normalized_code not in trip_codes:
            trip_codes.add(normalized_code)
            trip_order.append(normalized_code)

    payment_counts = {}
    payment_order = []
    for code, _amount in payments:
        normalized_code = normalize(code)
        if normalized_code not in payment_counts:
            payment_counts[normalized_code] = 0
            payment_order.append(normalized_code)
        payment_counts[normalized_code] += 1

    # Sets and dicts provide average O(1) membership and counting; lists preserve
    # the first-seen order required by each report category.
    unpaid = []
    for code in trip_order:
        if code not in payment_counts:
            unpaid.append(code)

    payments_without_trip = []
    duplicate_payments = []
    for code in payment_order:
        if code not in trip_codes:
            payments_without_trip.append(code)
        if payment_counts[code] >= 2:
            duplicate_payments.append(code)

    return {
        "chua_thanh_toan": unpaid,
        "khong_co_chuyen": payments_without_trip,
        "thanh_toan_trung": duplicate_payments,
    }


def report(result):
    """Các dòng báo cáo đối soát (list chuỗi)."""
    labels = (
        ("chua_thanh_toan", "Chưa thanh toán"),
        ("khong_co_chuyen", "Thanh toán không có chuyến"),
        ("thanh_toan_trung", "Thanh toán trùng"),
    )
    lines = []
    for key, label in labels:
        codes = result[key]
        code_list = ", ".join(codes) if codes else "không có"
        lines.append(f"{label} ({len(codes)}): {code_list}")
    return lines


if __name__ == "__main__":
    trips = ["CX0001", "CX0002", "cx0003 ", "CX0004", "CX0002", "CX0005"]
    payments = [("CX0001", 125000), ("CX0003", 48000), ("CX0009", 61000), ("cx0001", 125000),
                ("CX0005", 230000), ("CX0001", 125000), ("CX0009", 61000)]
    for line in report(reconcile(trips, payments)):
        print(line)
    big_trips = ["CX%06d" % i for i in range(200000)]
    big_payments = [("CX%06d" % i, 50000) for i in range(1000, 201000)]
    big = reconcile(big_trips, big_payments)
    print("Ngày lớn:", len(big["chua_thanh_toan"]), len(big["khong_co_chuyen"]), len(big["thanh_toan_trung"]))
