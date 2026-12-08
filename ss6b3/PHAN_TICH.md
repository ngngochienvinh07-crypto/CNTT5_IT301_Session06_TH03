# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem đơn | List đơn | In mã, trạng thái, tiền và tổng số đơn | List rỗng báo chưa có đơn |
| Nhận đơn | Mã và tiền dạng chuỗi | Thêm đơn mới trạng thái MOI | Mã sai hoặc tiền không phải số nguyên dương |
| Hủy đơn | Mã đơn dạng chuỗi | Số đơn MOI đã chuyển thành HUY | Không có đơn đang chờ báo lỗi |
| Dọn danh sách | Chọn bỏ hủy, gộp trùng hoặc đảo | Báo số đơn đã bỏ hoặc danh sách đã đảo | Lựa chọn phụ sai |
| Thoát | Lựa chọn menu | Báo chốt danh sách và kết thúc | Lựa chọn menu chính sai |

## 2. Luồng chương trình

Tạo list đơn mẫu rồi lặp menu. Đọc lựa chọn để xem đơn, nhận đơn, hủy đơn hoặc mở menu dọn. Bắt lỗi dữ liệu, in thông báo và tiếp tục. Chọn thoát thì kết thúc.

## 3. Chạy tay compact

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 | 0 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 1 | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 2 | 1 | PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 3 | 2 | PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006 | 4 |
| 4 | 3 | PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006 | 4 |
| 5 | 3 | PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006 | 6 |
| 6 | 4 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006 | 8 |
| 7 | 5 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1002, PC1004, PC1006 | 10 |
| 8 | 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004 | 12 |

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mẫu có 11 tham chiếu bị dịch | O của n bình phương |
| Dồn tại chỗ | Không dồn đoạn; mẫu có 6 lần đổi chỗ, 12 phép gán | O của n |

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| List mẫu với compact | 7 đơn MOI đầu, 2 đơn HUY cuối | Đúng, thứ tự MOI được giữ |
| List mẫu với drop_cancelled | Bỏ 2 đơn HUY, còn 7 đơn | Đúng |
| List mẫu với merge_duplicates | Bỏ 3 đơn trùng liền nhau, còn 6 đơn | Đúng |
| List 200000 đơn, một nửa HUY | Bỏ 100000 đơn trong giới hạn thời gian | Đúng |
| Các đơn trùng có khoảng cách | Không gộp | Đúng |

## 6. Độ phức tạp

| Cách | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Bản cũ | O của n bình phương | O của 1 |
| remove_cancelled | O của n | O của 1 |
| keep_last | O của n | O của 1 |
