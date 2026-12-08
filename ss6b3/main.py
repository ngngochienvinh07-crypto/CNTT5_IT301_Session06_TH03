"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """In từng đơn theo thứ tự và tổng số đơn."""
    if not orders:
        print("Chưa có đơn nào.")
        return
    for index, order in enumerate(orders, 1):
        print(f"{index}. {order[0]} | {order[1]} | {money(order[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Menu phụ bỏ đơn hủy, gộp đơn trùng liền nhau hoặc đảo thứ tự."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    choice = input("Chọn: ").strip()
    if choice == "1":
        removed = drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
    elif choice == "2":
        removed = merge_duplicates(orders)
        print(f"Đã gộp {removed} đơn trùng. Còn {len(orders)} đơn.")
    elif choice == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Lặp menu chính, báo lỗi dữ liệu và tiếp tục hoạt động."""
    orders = make_orders()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break
        try:
            if choice == "1":
                show_orders(orders)
            elif choice == "2":
                code = input("Mã đơn: ")
                amount = input("Số tiền (đồng): ")
                order = add_order(orders, code, amount)
                print(f"Đã nhận đơn {order[0]}. Tổng: {len(orders)} đơn.")
            elif choice == "3":
                code = input("Mã đơn cần hủy: ")
                cancelled = cancel_order(orders, code)
                print(f"Đã hủy {cancelled} đơn.")
            elif choice == "4":
                clean_menu(orders)
            elif choice == "5":
                print("Đã chốt danh sách đơn. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
