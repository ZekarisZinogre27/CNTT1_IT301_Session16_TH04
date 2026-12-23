"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    message = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    text = text.strip().upper()
    number, letter = text[:-1], text[-1:]
    if not number.isdecimal() or letter not in ("A", "B", "C", "D", "E", "F"):
        raise ValueError(message)
    row = int(number)
    if not 1 <= row <= 40:
        raise ValueError(message)
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    key = name.strip().casefold()
    for rank, group in enumerate(GROUPS):
        if group.casefold() == key:
            return rank
    raise ValueError("Nhóm phải là một trong: " + ", ".join(GROUPS))


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()
    if len(ticket) != 6 or ticket[:2] != "VJ" or not ticket[2:].isdecimal():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")
    group = GROUPS[group_rank(group)]
    row, letter = parse_seat(seat)
    for passenger in passengers:
        if parse_seat(passenger[2]) == (row, letter):
            raise ValueError(f"Ghế {row}{letter} đã có người")
    passengers.append([ticket, group, f"{row}{letter}"])
    return ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    def key_of(passenger):
        row, letter = parse_seat(passenger[2])
        return group_rank(passenger[1]), -row, letter

    queue = [passenger[:] for passenger in passengers]
    for i in range(1, len(queue)):
        current = queue[i]
        j = i - 1
        while j >= 0 and key_of(current) < key_of(queue[j]):
            queue[j + 1] = queue[j]
            j -= 1
        queue[j + 1] = current
    return queue


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    message = f"Số khách phải từ 1 đến {len(passengers)}"
    try:
        k = int(k_text)
    except (ValueError, TypeError):
        raise ValueError(message)
    if not 1 <= k <= len(passengers):
        raise ValueError(message)
    tickets = [passenger[0] for passenger in boarding_order(passengers)[:k]]
    passengers[:] = [passenger for passenger in passengers if passenger[0] not in tickets]
    return tickets
