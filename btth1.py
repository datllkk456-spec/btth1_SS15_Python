inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Thêm hàng vào kho.

    Tham số:
        amount (int): số lượng hàng cần nhập
    """
    global inventory_stock

    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def calculate_final_price(quantity, price):
    """
    Tính tổng tiền sau khi giảm giá và thuế VAT.

    Tham số:
        quantity (int): số lượng mua
        price (float): đơn giá

    Trả về:
        float: tổng tiền cuối cùng
    """
    temp_total = quantity * price

    discount = 0
    if temp_total >= 1000:
        discount = temp_total * 0.10
        temp_total -= discount

    vat = temp_total * 0.08
    final_total = temp_total + vat

    print(f"Tạm tính: ${quantity * price}")
    print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${vat}")

    return final_total


def process_sale(quantity, price):
    """
    Xử lý bán hàng: kiểm tra kho, tính tiền và cập nhật doanh thu.
    """
    global inventory_stock, total_revenue

    if quantity <= 0 or price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return

    final_total = calculate_final_price(quantity, price)

    inventory_stock -= quantity
    total_revenue += final_total

    print(f"Tổng thanh toán: ${final_total}")
    print("Đã bán thành công!")


def print_report():
    """
    In báo cáo tồn kho và doanh thu hiện tại.
    """
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")


def main():
    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        try:
            choice = int(choice)
        except ValueError:
            print("Sai định dạng dữ liệu!")
            continue

        if choice == 1:
            try:
                print("\n--- NHẬP HÀNG ---")
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                add_stock(amount)
            except ValueError:
                print("Sai định dạng dữ liệu!")

        elif choice == 2:
            try:
                print("\n--- BÁN HÀNG ---")
                quantity = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))
                process_sale(quantity, price)
            except ValueError:
                print("Sai định dạng dữ liệu!")

        elif choice == 3:
            print_report()

        elif choice == 4:
            print("Thoát chương trình...")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()