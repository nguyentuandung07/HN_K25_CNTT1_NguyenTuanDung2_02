find_product_by_id = lambda products, find_id : [index for index,product in enumerate(products) if product["Id"] == find_id]
cal_total_value = lambda price, stock: price * stock
classify = lambda stock, safety_stock: "Out_Of_Stock" if stock < 0 else "Waring" if stock < safety_stock else "Overload" if stock > safety_stock *3 else "Safety" 

find_products_by_id = lambda products, find_id : [product for product in products if product["Id"] == find_id]
find_products_by_name = lambda products, find_name : [product for product in products if find_name in product["Name"]]

def view_products(products:list) -> None:
    print("=====DANH SÁCH KHO HÀNG=====")
    if not products:
        print("Danh Sách Đang Trống")
        return
    print(f"{"Mã SP":<7}|{"Tên SP":<30}|{"Capital_Price":<15}|{"Stock":<10}|{"Safety_Stock":<15}|{"Total_Value":<15}|{"Status":<10}")
    for product in products:
        print(f"{product["Id"]:<7}|{product["Name"]:<30}|{product["Capital_Price"]:<15}|{product["Stock"]:<10}|{product["Safety_Stock"]:<15}|{product["Total_Value"]:<15}|{product["Status"]:<10}")

def input_products(products:list) -> None:
    #new ID
    while True:
        new_id = input("Nhập Mã Sản Phẩm: ").strip().upper()
        if new_id == "":
            print("Vui Lòng Nhập Mã Sản Phẩm!")
            continue
        if find_product_by_id(products,new_id):
           print("Mã Sản Phẩm Đã Tồn Tại!")
           continue 
        break
    #new Name
    while True:
        new_name = input("Nhập Tên Sản Phẩm: ").strip()
        if new_name == "":
            print("Vui Lòng Nhập Tên Sản Phẩm!")
            continue
        break
    #new Price
    while True:
        new_price = input("Nhập Đơn Giá Vốn: ").strip()
        if new_price == "":
            print("Vui Lòng Nhập Đơn Giá Vốn!")
            continue
        if not new_price.isdigit():
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        new_price = int(new_price)
        if new_price < 0:
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        break
    #new Stock
    while True:
        new_stock = input("Nhập Số Lượng Tồn Kho: ").strip()
        if new_stock == "":
            print("Vui Lòng Nhập Số Lượng Tồn Kho!")
            continue
        if not new_stock.isdigit():
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        new_stock = int(new_stock)
        if new_stock < 0:
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        break
    #new Safety Stock
    while True:
        new_safety_stock = input("Nhập Định Mức Tối Thiểu: ").strip()
        if new_safety_stock == "":
            print("Vui Lòng Nhập Định Mức Tối Thiểu!")
            continue
        if not new_safety_stock.isdigit():
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        new_safety_stock = int(new_safety_stock)
        if new_safety_stock < 0:
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        break

    products.append(
        {
            "Id":new_id,
            "Name":new_name,
            "Capital_Price":new_price,
            "Stock":new_stock,
            "Safety_Stock":new_safety_stock,
            "Total_Value":cal_total_value(new_price,new_stock),
            "Status": classify(new_stock,new_safety_stock)
        }
    )
    print("Thêm Sản Phẩm Mới Thành Công")

def update_products(products:list) -> None:
    #new ID
    while True:
        new_id = input("Nhập Mã Sản Phẩm: ").strip().upper()
        if new_id == "":
            print("Vui Lòng Nhập Mã Sản Phẩm!")
            continue
        if not find_product_by_id(products,new_id):
            print("Mã Sản Phẩm Không Tồn Tại!")
            continue
        index = find_product_by_id(products,new_id)[0]
        break
    #new Price
    while True:
        new_price = input("Nhập Đơn Giá Vốn: ").strip()
        if new_price == "":
            print("Vui Lòng Nhập Mã Sản Phẩm!")
            continue
        if not new_price.isdigit():
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        new_price = int(new_price)
        if new_price < 0:
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        break
    #new Stock
    while True:
        new_stock = input("Nhập Số Lượng Tồn Kho: ").strip()
        if new_stock == "":
            print("Vui Lòng Nhập Mã Sản Phẩm!")
            continue
        if not new_stock.isdigit():
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        new_stock = int(new_stock)
        if new_stock < 0:
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        break
    #new Safety Stock
    while True:
        new_safety_stock = input("Nhập Định Mức Tối Thiểu: ").strip()
        if new_safety_stock == "":
            print("Vui Lòng Nhập Mã Sản Phẩm!")
            continue
        if not new_safety_stock.isdigit():
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        new_safety_stock = int(new_safety_stock)
        if new_safety_stock < 0:
            print("Vui Lòng Nhập Số Nguyên Duong!")
            continue
        break

    products[index]["Capital_Price"] = new_price
    products[index]["Stock"] = new_stock
    products[index]["Safety_Stock"] = new_safety_stock
    products[index]["Total_Value"] = cal_total_value(new_price,new_stock)
    products[index]["Status"] = classify(new_stock,new_safety_stock)
    print("Cập Nhật Sản Phẩm Thành Công")

def remove_products(products:list) -> None:
     #new ID
    while True:
        new_id = input("Nhập Mã Sản Phẩm: ").strip().upper()
        if new_id == "":
            print("Vui Lòng Nhập Mã Sản Phẩm!")
            continue
        if not find_product_by_id(products,new_id):
            print("Mã Sản Phẩm Không Tồn Tại!")
            continue
        index = find_product_by_id(products,new_id)[0]
        break

    while True:
        conform = input("> bạn Có Chắc Chắn Muốn Xóa Sản Phẩm Này Khỏi Danh Mục Không? (Y/N)").strip().lower()
        if conform == "y":
            del products[index]
            print("Đã Xóa Thành Công!")
            break
        print("Đã Hủy Thao Tác Xóa!")
        break

def find_products(products:list) -> None:
    print(
        f"{"="*20}\n"
        "Menu Tìm Kiếm\n"
        f"{"="*20}\n"
        "1. Tìm Theo Mã SP\n"
        "2. Tìm Tương Đối Theo Tên\n"
        "3. Thoát Tìm Kiếm\n"
        f"{"="*20}"
    )
    while True:
        choice = input("> Vui Lòng Nhập Lựa Chọn: ").strip()
        if not choice.isdigit() or choice == "":
            print("Lựa Chọn Không Hợp Lệ!")
            continue
        choice = int(choice)
        match choice:
            case 1:
                while True:
                    find_id = input("Nhập Mã Sản Phẩm: ").strip().upper()
                    if find_id == "":
                        print("Vui Lòng Nhập Mã Sản Phẩm!")
                        continue
                    if not find_product_by_id(products,find_id):
                        print("Không Tìm Thấy Sản Phẩm")
                        continue
                    break
                view_products(find_products_by_id(products,find_id))
                return
            case 2:
                while True:
                    find_name = input("Nhập Tên Sản Phẩm: ").strip().upper()
                    if find_name == "":
                        print("Vui Lòng Nhập Tên Sản Phẩm!")
                        continue
                    break
                view_products(find_products_by_name(products,find_name))
            case 3:return
            case _:print("Lựa Chọn Không Hợp Lệ!")

def ThongKe(products:list) -> None:
    lit = {
        "Out_Of_Stock":0,
        "Warning":0,
        "Safety":0,
        "Overload":0
    }
    for product in products:
        lit[product["Status"]] += 1

    print(
        f"Out_Of_Stock: {lit["Out_Of_Stock"]}\n"
        f"Warning: {lit["Warning"]}\n"
        f"Safety: {lit["Safety"]}\n"
        f"Overload: {lit["Overload"]}"
    )
def desplay_menu():
    print(
        f"{"="*40}\n"
        f"Hệ Thống Quản Lý Kho Hàng\n"
        f"{"="*40}\n"
        f"1. Hiển Thị Danh Sách Kho Hàng\n"
        f"2. Khai Báo Sản Phẩm Mới\n"
        f"3. Cập Nhật Số Lượng Vầ Giá Vốn\n"
        f"4. Xóa Sản Phẩm Khỏi Danh Mục\n"
        f"5. Tìm Kiếm Sản Phẩm\n"
        f"6. Thống Kê Trạng Thái Kho Hàng\n"
        f"0. Thoát Chương Trình\n"
        f"{"="*40}"
    )

def main():
    products = [
        {
            "Id":"SP001",
            "Name":"Chuot khong day Logictech",
            "Capital_Price":"250000",
            "Stock":"15",
            "Safety_Stock":"20",
            "Total_Value":"3750000",
            "Status":"Warning"
        }
    ]
    desplay_menu()
    while True:
        choice = input("> Vui Lòng Nhập Lựa Chọn: ").strip()
        if not choice.isdigit() or choice == "":
            print("Lựa Chọn Không Hợp Lệ!")
            continue
        choice = int(choice)
        match choice:
            case 1:view_products(products)
            case 2:input_products(products)
            case 3:update_products(products)
            case 4:remove_products(products)
            case 5:find_products(products)
            case 6:ThongKe(products)
            case 0:
                print("Thoát Chương Trình!")
                break
            case _:print("Lựa Chọn Không Hợp Lệ!")

if __name__ == "__main__":
    
    main()