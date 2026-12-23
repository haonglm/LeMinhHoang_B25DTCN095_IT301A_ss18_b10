"""Báo cáo mẫu máy bán chạy của FPT Shop: viết lại hàm cũ chậm, giữ nguyên kết quả."""
import random
import timeit


def make_sales():
    """Có sẵn. Dữ liệu mẫu: các dòng bán (mã mẫu máy, số lượng dạng chữ) theo thứ tự hóa đơn."""
    return [("IP15-128", "2"), ("SS-A55", "1"), ("ip15-128", "1"), ("RN13", "x"), ("SS-A55", "2"),
            ("", "1"), ("OPPO-A3", "3"), ("RN13", "0"), ("RN13", "1")]


def slow_report(sales):
    """Có sẵn. Bản cũ (đúng nhưng chậm): dòng báo cáo theo số máy giảm dần, cùng số theo mã; rồi các dòng bỏ qua."""
    units, skipped = [], []
    for k, (model, qty) in enumerate(sales, 1):
        m, q = model.strip().upper(), qty.strip()
        if not m:
            skipped.append("Bỏ qua dòng %d: mã máy trống" % k)
        elif not q.isdigit() or int(q) == 0:
            skipped.append("Bỏ qua dòng %d: số lượng '%s' không hợp lệ" % (k, qty))
        else:
            units.extend([m] * int(q))
    rows = []
    for m in units:
        if all(r[0] != m for r in rows):
            rows.append([m, units.count(m)])
    for i in range(len(rows) - 1):
        for j in range(len(rows) - 1 - i):
            a, b = rows[j], rows[j + 1]
            if (-a[1], a[0]) > (-b[1], b[0]):
                rows[j], rows[j + 1] = b, a
    return ["%d. %s: %d máy" % (k, m, c) for k, (m, c) in enumerate(rows, 1)] + skipped


def _merge_items(items):
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = _merge_items(items[:mid])
    right = _merge_items(items[mid:])

    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        left_model, left_total = left[left_index]
        right_model, right_total = right[right_index]
        if (-left_total, left_model) <= (-right_total, right_model):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def sales_report(sales):
    """Bản mới: cùng kết quả với slow_report trên mọi đầu vào, nhanh hơn nhiều."""
    totals = {}
    skipped = []
    for line_number, (model, quantity) in enumerate(sales, 1):
        normalized_model = model.strip().upper()
        normalized_quantity = quantity.strip()
        if not normalized_model:
            skipped.append("Bỏ qua dòng %d: mã máy trống" % line_number)
        elif not normalized_quantity.isdigit() or int(normalized_quantity) == 0:
            skipped.append("Bỏ qua dòng %d: số lượng '%s' không hợp lệ" % (line_number, quantity))
        else:
            totals[normalized_model] = totals.get(normalized_model, 0) + int(normalized_quantity)

    ordered_items = _merge_items(list(totals.items()))
    report_lines = [
        "%d. %s: %d máy" % (rank, model, total)
        for rank, (model, total) in enumerate(ordered_items, 1)
    ]
    return report_lines + skipped


def add_sale(sales, model, qty):
    """Có sẵn. Thêm một dòng bán (chưa kiểm tra, báo cáo sẽ kiểm tra); trả số dòng."""
    sales.append((model, qty))
    return len(sales)


def benchmark(sizes=(500, 1000, 2000)):
    """Mỗi n một dòng (n, ms bản cũ, ms bản mới): n dòng bán ngẫu nhiên của 50 mẫu máy (hạt giống 10)."""
    rows = []
    for size in sizes:
        generator = random.Random(10)
        dataset = [
            (f"M{generator.randint(0, 49):02d}", str(generator.randint(1, 10)))
            for _ in range(size)
        ]

        start_slow = timeit.default_timer()
        slow_output = slow_report(dataset)
        elapsed_slow_ms = (timeit.default_timer() - start_slow) * 1000.0

        start_fast = timeit.default_timer()
        fast_output = sales_report(dataset)
        elapsed_fast_ms = (timeit.default_timer() - start_fast) * 1000.0

        assert slow_output == fast_output
        rows.append((size, elapsed_slow_ms, elapsed_fast_ms))
    return rows
