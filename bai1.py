# Khởi tạo cart_items

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu chọn 1:
#         Xem giỏ hàng

#     Nếu chọn 2:
#         Thêm sản phẩm

#     Nếu chọn 3:
#         Cập nhật sản phẩm

#     Nếu chọn 4:
#         Xóa sản phẩm

#     Nếu chọn 5:
#         Thoát chương trình

#     Ngược lại:
#         Báo lỗi lựa chọn không hợp lệ

# ==============================
# SHOPEE CART MANAGEMENT SYSTEM
# ==============================

# ==============================
# SHOPEE CART MANAGEMENT SYSTEM
# ==============================

cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]



def view_cart():

    if len(cart_items) == 0:
        print("\nGio hang dang trong.")
        return

    total_quantity = 0
    total_price = 0

    print("\n===== CHI TIET GIO HANG =====")

    print(f"{'STT':<5}{'Ma SP':<10}{'Ten San Pham':<30}{'SL':<5}{'Don Gia':<15}{'Thanh Tien'}")

    for index, item in enumerate(cart_items, start=1):

        product_id = item[0]
        product_name = item[1]
        quantity = item[2]
        price = item[3]

        subtotal = quantity * price

        total_quantity += quantity
        total_price += subtotal

        print(f"{index:<5}{product_id:<10}{product_name:<30}{quantity:<5}{price:,}đ".ljust(70) + f"{subtotal:,}đ")

    print(f"\nTong so luong san pham: {total_quantity}")
    print(f"TONG TIEN THANH TOAN: {total_price:,}đ")
def add_product():

    product_id = input("Nhap ma san pham: ").strip()
    product_name = input("Nhap ten san pham: ").strip()
    try:
        quantity = int(input("Nhap so luong: "))
        price = int(input("Nhap don gia: "))
    except ValueError:
        print("Du lieu nhap vao khong hop le.")
        return
    match quantity <= 0 or price < 0:
        case True:
            print("So luong va don gia phai lon hon 0.")
            return
        case False:
            for item in cart_items:
                match item[0] == product_id:
                    case True:
                        item[2] += quantity
                        print("Da cong don so luong san pham.")
                        return

            cart_items.append([product_id,product_name,quantity,price])
            print("Them san pham thanh cong.")

def update_product():

    product_id = input("Nhap ma san pham can cap nhat: ").strip()

    try:
        new_quantity = int(input("Nhap so luong moi: "))

    except ValueError:
        print("So luong khong hop le.")
        return

    match new_quantity <= 0:
        case True:
            print("So luong phai lon hon 0.")
            return

        case False:
            for item in cart_items:
                match item[0] == product_id:
                    case True:
                        item[2] = new_quantity
                        print("Cap nhat so luong thanh cong.")
                        return

            print("Ma san pham khong ton tai trong gio hang.")
def delete_product():

    product_id = input("Nhap ma san pham can xoa: ").strip()

    for item in cart_items:

        match item[0] == product_id:
            case True:
                cart_items.remove(item)
                print("Xoa san pham thanh cong.")
                return

    print("Ma san pham khong ton tai trong gio hang.")

while True:

    print("\n===== SHOPEE CART MANAGEMENT SYSTEM =====")
    print("1. Xem chi tiet gio hang & Tinh tong tien")
    print("2. Them san pham moi / Cong don so luong")
    print("3. Cap nhat so luong san pham")
    print("4. Xoa san pham khoi gio hang")
    print("5. Thoat chuong trinh")

    choice = input("Moi ban chon chuc nang (1-5): ")

    match choice:

        case "1":
            view_cart()

        case "2":
            add_product()

        case "3":
            update_product()

        case "4":
            delete_product()

        case "5":
            print("Thoat chuong trinh...")
            break

        case _:
            print("Lua chon khong hop le. Vui long chon tu 1-5.")