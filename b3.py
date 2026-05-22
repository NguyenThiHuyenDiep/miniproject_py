#viết chương trình cho phép thủ kho nhập liên tục số lượng sản phẩm của từng thùng vào hệ thống.
#1. Khai báo các biến cần thiết để lưu trữ Tổng số lượng sản phẩm và Số thùng hàng hợp lệ.
total_product = 0
valid_boxes = 0
while True:
    number = int(input("Nhập số lượng thùng hàng: "))
    if number <= 0:
        print ("Số lượng thùng không hợp lệ, bỏ qua thùng này!")
    elif number == 0:
        break
    else:
        valid_boxes += 1
        total_product += number