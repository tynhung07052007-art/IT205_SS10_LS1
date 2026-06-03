# Phân tích và Thiết kế giải pháp
# Input
# Người dùng nhập lựa chọn menu (số từ 1–5).
# Khi thêm/cập nhật sản phẩm: nhập Mã sản phẩm (str), Tên sản phẩm (str), Số lượng (int), Đơn giá (int).

# Output
# Hiển thị giỏ hàng dưới dạng bảng.
# Hiển thị tổng số lượng và tổng tiền.
# Thông báo khi thêm, cập nhật, xóa thành công hoặc báo lỗi khi dữ liệu không hợp lệ.

# Giải pháp
# Dùng list để lưu giỏ hàng, mỗi sản phẩm là một list con [id, name, qty, price].
# Dùng vòng lặp while True để hiển thị menu và xử lý lựa chọn.
# Kiểm tra dữ liệu hợp lệ:
# Số lượng > 0, đơn giá ≥ 0.
# Mã sản phẩm tồn tại hay không.
# Các chức năng:
# Xem giỏ hàng + tổng tiền.
# Thêm sản phẩm mới hoặc tăng số lượng.
# Cập nhật số lượng.
# Xóa sản phẩm.
# Thoát.

# Pseudocode
# cart_items = [[...], [...]]

# while True:
#     in ra menu
#     chọn = input()

#     nếu chọn == 1:
#         hiển thị giỏ hàng + tổng tiền
#     nếu chọn == 2:
#         nhập id, tên, số lượng, đơn giá
#         nếu id đã tồn tại -> cộng dồn số lượng
#         ngược lại -> thêm mới
#     nếu chọn == 3:
#         nhập id, số lượng mới
#         nếu id tồn tại -> cập nhật
#         ngược lại -> báo lỗi
#     nếu chọn == 4:
#         nhập id
#         nếu id tồn tại -> xóa
#         ngược lại -> báo lỗi
#     nếu chọn == 5:
#         break
#     ngược lại:
#         báo lỗi nhập sai menu
# Shopee Cart Management CLI
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\nShopee cart management system")
    print("""1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới % Cộng dồn số lượng
3. Cập nhật số lượng của 1 sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
        """)
    choice = input("Nhập vào lựa chọn của bạn: ").strip()

    match choice:
        case "1":
            print("-Chi tiết giỏ hàng-")
            print("STT | Mã SP | Tên sản phẩm           | SL | Đơn giá          | Thành tiền        |")
            print("----------------------------------------------------------------------------------")
            total_quantity = 0
            total_price = 0
            for index, value in enumerate(cart_items, start=0):
                line_total = cart_items[index][2] * cart_items[index][3]
                print(f"{index + 1} | {cart_items[index][0]} | {cart_items[index][1]} | {cart_items[index][2]} | {cart_items[index][3]} | {line_total}")
                total_quantity += cart_items[index][2]
                total_price += line_total
            print("----------------------------------------------------------------------------------")
            print(f"Tổng số lượng: {total_quantity}")
            print(f"Tổng tiền: {total_price} VND")

        case "2":
            product_id = input("Mã sản phẩm: ").strip().upper()
            product_name = input("Tên sản phẩm: ").strip()
            try:
                product_quantity = int(input("Nhập số lượng: "))
                product_price = float(input("Nhập đơn giá: "))
            except ValueError:
                print("Số lượng và đơn giá phải là số!")
                continue

            if product_quantity <= 0 or product_price < 0:
                print("Số lượng phải > 0 và đơn giá >= 0!")
                continue

            flag = False
            for i in range(len(cart_items)):
                if cart_items[i][0] == product_id:
                    print("Mã sản phẩm này đã tồn tại, tiến hành cập nhật!")
                    cart_items[i][2] += product_quantity
                    flag = True
                    break
            if not flag:
                cart_items.append([product_id, product_name, product_quantity, product_price])
                print("Đã thêm sản phẩm mới!")

        case "3":
            new_product_id = input("Mã sản phẩm cần cập nhật: ").strip().upper()
            try:
                new_product_quantity = int(input("Nhập số lượng mới: "))
            except ValueError:
                print("Số lượng phải là số!")
                continue

            if new_product_quantity <= 0:
                print("Số lượng phải > 0!")
                continue

            flag = False
            for i in range(len(cart_items)):
                if cart_items[i][0] == new_product_id:
                    cart_items[i][2] = new_product_quantity
                    print("Đã cập nhật!")
                    flag = True
                    break
            if not flag:
                print("Không tìm thấy mã sản phẩm!")

        case "4":
            delete_id = input("Nhập vào mã sản phẩm muốn xóa: ").strip().upper()
            flag = False
            for i in range(len(cart_items)):
                if cart_items[i][0] == delete_id:
                    cart_items.pop(i)
                    print("Xóa sản phẩm thành công!")
                    flag = True
                    break
            if not flag:
                print("Không tìm thấy sản phẩm!")

        case "5":
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")
