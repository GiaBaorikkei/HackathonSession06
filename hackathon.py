# Bài 1
price = int(input("Nhập giá sản phẩm: "))
quantity = int(input("Nhập số lượng sản phẩm: "))
total_price = price * quantity

if total_price >=1000000:
    voucher = total_price * 0.1
    print(f"Số tiền khách phải thanh toán: {total_price - voucher}")
else:
    voucher = 0
    print(f"Số tiền khách phải thanh toán: {total_price}")
    
# Bài 2
password = "123456"

input_password = input("Nhập mật khẩu: ")

for i in range(3):
    if input_password == password:
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai, vui lòng nhập lại!")
        input_password = input("Nhập mật khẩu: ")
else:
    print("Bạn đã nhập sai mật khẩu 3 lần, tài khoản đã bị khóa!")
    
# Bài 3
quantity = int(input("Nhập số lượng sản phẩm: "))
total_quantity = 0
total_box = 0   

while quantity < 0:
    print("Số lượng sản phẩm không hợp lệ, vui lòng nhập lại!")
    quantity = int(input("Nhập số lượng sản phẩm: "))
while quantity > 0:
    total_quantity += quantity
    if total_quantity % 10 == 0:
        total_box += 1
    elif total_quantity % 10 > 0:
        total_box += total_quantity // 10
    quantity = int(input("Nhập số lượng sản phẩm: "))
    if quantity == 0:
        print(f"Tổng số lượng sản phẩm: {total_quantity}")
        print(f"Tổng số hộp: {total_box}")
        break