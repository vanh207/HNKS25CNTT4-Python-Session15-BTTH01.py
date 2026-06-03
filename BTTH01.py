# GLOBAL
inventory_stock = 100 
total_revenue = 0.0
# 
""" 
    Hàm hiện menu
        + Đầu vào: không có
        + Đầu ra: để người dùng nhập menu cho người dùng
"""
def show_menu():
    return int(input(
        f"{"TECHSTORE MANAGEMENT SYSTEM".center(60,"=")} \n"
        f"{"1. Nhập thêm hàng vào kho".ljust(60," ")} \n"
        f"{"2. Bán hàng (Tính toán hóa đơn)".ljust(60," ")} \n"
        f"{"3. Xem báo cáo tổng quan".ljust(60," ")} \n"
        f"{"4. Thoát chương trình".ljust(60," ")} \n"
        f"{""*60} \n"
        f">> Chọn chức năng (1-4): "
        ))
    
""" 
    HÀM THÊM HÀNG VÀO KHO 
    add_stock(amount)
    + Đầu vào: sẽ là biến toàn cục inventory stock 
    + Đầu ra: sẽ là thông bason nhập thành công bao nhiêu sản phẩm và tồn kho hiện tại  
"""
""" 
    HÀM PHỤ ĐỂ CHECK SỐ LƯỢNG !
"""
def validate_quantity(quantity):
    if(quantity < 0):
        return True 
    return False
def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(
        f"Đã nhập thành công {amount} sản phẩm \n"
        f"Tồn kho hiện tại: {inventory_stock}"
    )

""" 
    HÀM BÁN HÀNG CYAR MỘT SẢN PHẨM
    ĐẦU VÀO: LÀ SỐ LƯỢNG VÀ GIÁ CỦA 1 SẢN PHẨM
    ĐẦU RA IN RA HÓA ĐƠN HOẶC LỖI NẾU NHẬP LỖI
"""
def calculate_final_price(quantity, price):
    global inventory_stock
    global total_revenue
    total_money = quantity * price
    if(check_quantity(quantity)):
        print("Số lượng không đủ !")
    else:
        inventory_stock -= quantity
        print(">>> HÓA ĐƠN CHI TIẾT <<<")
        print(f"Số lượng {quantity} | Đơn giá: ${price}")
        if (total_money >= 1000):
            discount_money = total_money *0.1
        else:
            discount_money = total_money *0
        vat_money = (total_money - discount_money) * 0.08
        result_money = total_money - discount_money + vat_money
        print(
            f"Tạm tính: ${total_money} \n"
            f"Giảm giá  (10%): ${discount_money} \n"
            f"Thuế VAT (8%): ${vat_money} \n"
            f"Tổng thanh toán: ${result_money} \n"
            )
        total_revenue += result_money
        print("Đã bán thành công ")
        # print(inventory_stock, total_revenue)
    
    
# HÀM PHỤ ĐỂ CHECK SỐ LƯỢNG HÀNG 
def check_quantity(quantity):
    global inventory_stock
    if(quantity >  inventory_stock):
        return True
    return False 

""" 
    HÀM IN RA SỐ TỒN KHO HIỆN TẠI VÀ TỔNG DANH THU 
    + ĐẦU VÀO: KHÔNG CẦN CÓ BIẾN NÀO
    + ĐÀU RA: IN RA BẢNG THỐNG KÊ
"""
def print_report():
    print("--- BÁO CÁO KINH DOANH ---")
    print(
        f"Tồn kho hiện tại: {inventory_stock} \n"
        f"Tổng danh thu: ${total_revenue} \n"
    )
""" 
    HÀM QUẢN LÝ MENU 
    ĐẦU VÀO: KHÔNG CÓ 
    ĐẦU RA: THÔNG BÁO TỪ CÁC CHỨC NĂNG
"""
def management_menu():
    while True:
        try:
            choose = show_menu()
        except:
            print("Lỗi vì lựa chọn không khớp kiểu dữ liệu !")
            continue 
        match choose:
            case 1:
                print()
                print("--- NHẬP HÀNG ---")
                while True:
                    try:
                        quantity_wanna_up = int(input("Nhập số lượng sản phẩm muốn thêm: "))
                    except:
                        print("Số lượng không phù hợp dữ liệu !")
                        continue 
                    if(validate_quantity(quantity_wanna_up)):
                        print("Số lượng hàng không được âm !")
                        continue 
                    break
                add_stock(quantity_wanna_up)
                # print(inventory_stock)
                print()
            case 2:
                print()
                print("--- NHẬP HÀNG ---")
                while True:
                    try:
                        quantity_wanna_sell = int(input("Nhập số lượng sản phẩm muốn mua: "))
                    except:
                        print("Số lượng không phù hợp dữ liệu !")
                        continue 
                    if(validate_quantity(quantity_wanna_sell)):
                        print("Số lượng mua không được âm !")
                        continue 
                    break
                while True:
                    try:
                        price_wanna_sell = float(input("Nhập Giá tiền ($): "))
                    except:
                        print("Số lượng không phù hợp dữ liệu !")
                        continue 
                    if(validate_quantity(price_wanna_sell)):
                        print("Số lượng mua không được âm !")
                        continue 
                    break
                calculate_final_price(quantity_wanna_sell, price_wanna_sell)
                print()
            case 3:
                print()
                print_report()
                print()
            case 4:
                print()
                print("Cảm on vì đã sử dụng chương trình")
                print()
                break
            case _:
                print("Lựa chọn menu không hợp lệ !")
                
""" 
HÀM MAIN
    + ĐẦU VÀO : KHÔNG CÓ
    + ĐẦU RA: CHỈ CHẠY THEO HÀM
"""
def main():
    management_menu()

if(__name__ == "__main__"):
    main()
                    
            
    
    