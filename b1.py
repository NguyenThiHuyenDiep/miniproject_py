# Nhập vào đơn giá của 1 sản phẩm và số lượng mua
# Tinhs tổng tiền = đơn giá * số lượng
#Nếu Tổng tiền >= 1.000.000, giảm giá 10% trên Tổng tiền.
#Nếu Tổng tiền < 1.000.000, không giảm giá.
#In ra màn hình số tiền cuối cùng khách phải thanh toán.
price = int(input(" Nhập đơn giá sản phẩm: "))
quantity = int(input(" Nhập số lượng sản phẩm: "))
total = price * quantity
if total >= 1000000:
    total *= 0.9
    elif total < 1000000:
    final_money = total
print (f"Số tiền khách phải thanh toán: {final_money:.2f} VND")



