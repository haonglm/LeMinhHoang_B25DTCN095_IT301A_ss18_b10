"""Chương trình menu dòng lệnh báo cáo bán chạy FPT Shop. Chạy: python main.py"""
from ban_chay import make_sales, sales_report, add_sale, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - MẪU MÁY BÁN CHẠY =====")
    print("1. Xem báo cáo bán chạy")
    print("2. Thêm dòng bán")
    print("3. Đo bản cũ và bản mới")
    print("4. Thoát")


def _print_report(sales):
    lines = sales_report(sales)
    if not lines:
        print("Chưa có dòng bán")
        return
    for line in lines:
        print(line)


def _add_sale_line(sales):
    model = input("Mã mẫu máy: ")
    quantity = input("Số lượng: ")
    line_number = add_sale(sales, model, quantity)
    print(f"Đã thêm dòng {line_number}")


def _run_benchmark():
    print("n | bản cũ (ms) | bản mới (ms)")
    for size, elapsed_slow_ms, elapsed_fast_ms in benchmark((500, 1000, 2000)):
        print(f"{size} | {elapsed_slow_ms:.1f} | {elapsed_fast_ms:.1f}")


def main():
    """Vòng lặp menu dùng sales_report (bản mới)."""
    sales = make_sales()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            _print_report(sales)
        elif choice == "2":
            _add_sale_line(sales)
        elif choice == "3":
            _run_benchmark()
        elif choice == "4":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
