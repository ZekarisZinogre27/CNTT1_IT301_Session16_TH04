# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự | Không có | k. Mã vé \| Nhóm \| ghế X | Không có |
| 2. Check-in | Mã vé, nhóm, ghế (str) | Đã check-in <mã vé> | Lỗi: Mã vé phải có dạng VJ và 4 chữ số; Lỗi: Hành khách đã check-in: <mã vé>; Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường; Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F; Lỗi: Ghế <ghế> đã có người |
| 3. Mời lên máy bay | k (str, đổi sang int) | Mời lên máy bay: <các mã vé> | Lỗi: Số khách phải từ 1 đến <n> |
| 4. Thoát | Không có | Còn <n> khách chờ. Tạm biệt! | Không có |

## 2. Luồng chương trình

- Tạo dữ liệu mẫu bằng make_passengers().
- Lặp: in menu, đọc lựa chọn (chuỗi).
- Gọi hàm tương ứng trong len_may_bay.py. Dữ liệu sai thì hàm raise ValueError.
- main.py bắt lỗi, in Lỗi: <thông báo> rồi quay lại menu.
- Chọn 4 thì in số khách còn chờ và thoát.

## 3. Khóa so sánh ba tiêu chí

Xét lần lượt, hòa mới xét tiếp:
- Nhóm: Hỗ trợ đặc biệt → SkyBoss → Thường.
- Hàng ghế: số lớn lên trước (từ cuối máy bay).
- Chữ ghế: A → F.
 
Trong code, khóa là (hạng nhóm, -hàng, chữ), khóa nhỏ hơn lên trước. Ví dụ ghế 31A nhóm Thường là (2, -31, "A").

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Giống xếp bài trên tay: lấy từng khách, chèn vào đúng chỗ trong phần đã xếp phía trước.

| Chèn | Danh sách sau khi chèn |
|---|---|
| Ban đầu | 1001, 1002, 1003, 1004, 1005, 1006 |
| 1002 | 1002, 1001, 1003, 1004, 1005, 1006 |
| 1003 | 1002, 1003, 1001, 1004, 1005, 1006 |
| 1004 | 1004, 1002, 1003, 1001, 1005, 1006 |
| 1005 | 1004, 1002, 1005, 1003, 1001, 1006 |
| 1006 | 1004, 1002, 1006, 1005, 1003, 1001 |
