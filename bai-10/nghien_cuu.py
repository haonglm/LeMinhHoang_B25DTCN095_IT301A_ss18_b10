"""Nghiên cứu mở rộng (AI-1): so sánh báo cáo bằng collections.Counter với sales_report."""
from collections import Counter
import random
import timeit

from ban_chay import make_sales, sales_report


def counter_report(sales):
    """Dùng Counter cộng dồn số lượng và sắp xếp lại theo (-total, model)."""
    totals = Counter()
    skipped = []
    for line_number, (model, quantity) in enumerate(sales, 1):
        normalized_model = model.strip().upper()
        normalized_quantity = quantity.strip()
        if not normalized_model:
            skipped.append("Bỏ qua dòng %d: mã máy trống" % line_number)
        elif not normalized_quantity.isdigit() or int(normalized_quantity) == 0:
            skipped.append("Bỏ qua dòng %d: số lượng '%s' không hợp lệ" % (line_number, quantity))
        else:
            totals[normalized_model] += int(normalized_quantity)

    ordered_items = sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))
    report_lines = [
        "%d. %s: %d máy" % (rank, model, total)
        for rank, (model, total) in enumerate(ordered_items, 1)
    ]
    return report_lines + skipped


def main():
    sample_sales = make_sales()
    assert counter_report(sample_sales) == sales_report(sample_sales)

    generator = random.Random(100)
    for _ in range(300):
        dataset = [
            (
                generator.choice(["a1", "A1", " b2 ", "C3", "", "d4"]),
                generator.choice(["1", "2", "0", "-1", "x", " 3 ", "10"]),
            )
            for _ in range(generator.randint(0, 15))
        ]
        assert counter_report(dataset) == sales_report(dataset)

    large_generator = random.Random(101)
    large_dataset = [
        (f"M{large_generator.randint(0, 199):03d}", str(large_generator.randint(1, 50)))
        for _ in range(200000)
    ]

    start_sales = timeit.default_timer()
    sales_output = sales_report(large_dataset)
    sales_ms = (timeit.default_timer() - start_sales) * 1000.0

    start_counter = timeit.default_timer()
    counter_output = counter_report(large_dataset)
    counter_ms = (timeit.default_timer() - start_counter) * 1000.0

    assert sales_output == counter_output
    print(f"200.000 dòng | sales_report: {sales_ms:.1f} ms | Counter: {counter_ms:.1f} ms")


if __name__ == "__main__":
    main()
