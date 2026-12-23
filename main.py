"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Lựa chọn chức năng từ 1 đến 4: ").strip()
        try:
            if choice == "1":
                for k, (ticket, group, seat) in enumerate(boarding_order(passengers), 1):
                    print(f"{k}. {ticket} | {group} | ghế {seat}")
            elif choice == "2":
                ticket = input("Mã vé: ")
                group = input("Nhóm: ")
                seat = input("Ghế: ")
                print(f"Đã check-in {check_in(passengers, ticket, group, seat)}")
            elif choice == "3":
                tickets = board(passengers, input("Số khách mời lên: "))
                print("Mời lên máy bay: " + ", ".join(tickets))
            elif choice == "4":
                print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
