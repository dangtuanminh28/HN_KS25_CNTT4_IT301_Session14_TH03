# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output


| Chức năng | Dữ liệu nhập (kiểu)                      | Kết quả in ra khi hợp lệ                                                                                                                        | Thông báo trong các bẫy                                                                                                                                                                                                                                             |
| ----------- | -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1           | book(dict), phone_text(int), items_text(int) | Tạo đơn thành công                                                                                                                             | - Nhập sai SĐT:"Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"<br /> - Nhập sai mã thuốc:"Dòng thuốc sai dạng: (mã thuốc)"<br />- Mã thuốc trùng: "Thuốc lặp trong đơn: (mã)" <br />- Mã không tồn tại: "Không có đơn (mã)" |
| 2           | phone_text(int), choice_mini(str)            | Menu phụ:<br />- Chức năng 1: Hiển thị danh sách mã đơn theo thứ tự tạo<br />- Chức năng 2: Hiển thị thuốc khách mua nhiều nhất | - Danh sách trống: "Khách <số> chưa có đơn"<br />Menu phụ nhập sai chức năng: "Lựa chọn không hợp lệ"                                                                                                                                                  |
| 3           | order_text(str)                              | Hủy đơn thành công                                                                                                                             | Mã không có: "Không có đơn (mã)"                                                                                                                                                                                                                                |
| 4           | Không có                                   | "Thoát chương trình"                                                                                                                            | Nhập sai chức năng: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4"<br />                                                                                                                                                                            |

## 2. Luồng chương trình

make_book tạo mã đơn DT0001, DT0003 vào vòng lặp menu

Chức năng 1: Tạo đơn qua add\_order() bằng cách kiểm tra số điện thoại và mã thuốc từ người dùng nhập rồi thêm mã đơn mới

Chức năng 2: nhập số điện thoại rồi mới hiển thị menu phụ:

- Chức năng 1: hiển thị mã đơn theo thứ tự
- Chức năng 2: hiển thị mã đơn khách mua nhiều nhất

Chức năng 3: Hủy đơn qua cancle_order()

Chức năng 4: Thoát chương trình

Còn lại: Nhập lại chức năng 1-4 đến khi thỏa mãn

## 3. Hai dict sau từng thao tác


| Thao tác                 | orders                                                         | by_phone                                         |
| ------------------------- | -------------------------------------------------------------- | ------------------------------------------------ |
| make\_book()              | DT0001 (0912345678), DT0002 (0987654321), DT0003 (0912345678) | 0912345678: [DT0001, DT0003] 0987654321 [DT0002] |
| 912345678 (1, 2)          | Không đổi                                                   | Không đổi                                     |
| PARA x1, VITC x2, para x3 | Không đổi                                                   | Không đổi                                     |
| AMOX 2                    | Không đổi                                                   | Không đổi                                     |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

* Tạo mã sau khi kiểm tra xong, vì nếu tăng bộ đếm trước thì đơn lỗi vẫn tiêu một số và mã bị nhảy
* Tra theo khách bằng by\_phone: tra dict trung bình rồi chép mã đơn của khách, tổng. Duyệt list toàn bộ n đơn thì mỗi lần tra
* Với 30.000 đơn của 3.000 khách: dùng by\_phone, duyệt toàn bộ. Tạo 30.000 đơn khoảng 0,07 giây
