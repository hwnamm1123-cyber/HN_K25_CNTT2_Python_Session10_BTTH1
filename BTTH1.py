# Khởi tạo mặc định
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("SHOPEE CART MANAGEMENT SYSTEM")
    print("[1] Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("[2] Thêm sản phẩm mới / Cộng dồn số lượng")
    print("[3] Cập nhật số lượng của một sản phẩm")
    print("[4] Xóa sản phẩm khỏi giỏ hàng")
    print("[5] Thoát chương trình")
    
    choice = input("Mời bạn chọn chức năng: ").strip()
    
    match choice:
        
        # cn1 xem chi tiết giỏ hàng và tính tiền
        case "1":
            print("CHI TIẾT GIỎ HÀNG")
            if len(cart_items) == 0:
                print("Giỏ hàng hiện tại đang trống")
                continue
                
            # căn lê bảng 
            print(f"{'STT'.ljust(5)}| {'Mã SP'.ljust(7)}| {'Tên Sản Phẩm'.ljust(25)}| {'SL'.ljust(5)}| {'Đơn Giá'.ljust(15)}| {'Thành Tiền'}")
            
            total_quantity = 0
            total_amount = 0
            
            # duyệt danh sách hiển thị và tính toán
            for index, item in enumerate(cart_items, start=1):
                product_id = item[0]
                product_name = item[1]
                quantity = item[2]
                price = item[3]
                
                # Tính thành tiền của từng sản phẩm
                sub_total = quantity * price
                
                # cộng dồn vào giỏ hàng
                total_quantity += quantity
                total_amount += sub_total

                # in thông tin 
                print(f"{str(index).ljust(5)}| {product_id.ljust(7)}| {product_name.ljust(25)}| {str(quantity).ljust(5)}| {f'{price:,}đ'.ljust(15)}| {f'{sub_total:,}đ'}")
            
            print(f"Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
            print(f"TỔNG TIỀN THANH TOÁN: {total_amount}")

        # cn2 thêm sp mới cộng số lượng
        case "2":
            print("THÊM SẢN PHẨM VÀO GIỎ HÀNG")
            raw_id = input("Nhập mã sản phẩm: ").strip().upper()
            raw_name = input("Nhập tên sản phẩm: ").strip()
            raw_qty = input("Nhập số lượng: ").strip()
            raw_price = input("Nhập đơn giá: ").strip()
            
            # bẫy 3 xử lí nhập vào sai định dạng
            if not (raw_qty.isdigit() and raw_price.isdigit()):
                print("Số lượng và đơn giá phải là số nguyên hợp lệ")
                continue
                
            int_qty = int(raw_qty)
            int_price = int(raw_price)
            
            # bẫy 1 xử lí các dl âm
            if int_qty <= 0:
                print("Số lượng sản phẩm thêm mới phải lớn hơn 0")
                continue
            if int_price < 0:
                print("Đơn giá sản phẩm không được nhỏ hơn 0")
                continue
                
            # ktra sản phẩm đẫ tồn tại
            is_existed = False
            for item in cart_items:
                if item[0] == raw_id:
                    # tiến hành cộng dồn số lượng
                    item[2] += int_qty
                    print(f"Mã sản phẩm {raw_id} đã tồn tại")
                    is_existed = True
                    break
            
            # chx tồn tại cộng vào cuối
            if not is_existed:
                new_item = [raw_id, raw_name, int_qty, int_price]
                cart_items.append(new_item)
                print(f"Thêm thành công sản phẩm mới '{raw_name}' vào giỏ hàng")

        # cn3 cập nhật sl sản phẩm
        case "3":
            print("CẬP NHẬT SỐ LƯỢNG SẢN PHẨM")
            raw_id = input("Nhập mã sản phẩm cần sửa số lượng: ").strip().upper()
            raw_qty = input("Nhập số lượng mới: ").strip()
            
            # ktra k phải số
            if not raw_qty.isdigit():
                print("Số lượng nhập vào phải là số nguyên hợp lệ")
                continue
                
            int_qty = int(raw_qty)
            
            # bẫy 1 sl k phải số
            if int_qty <= 0:
                print("Số lượng cập nhật phải lớn hơn 0")
                continue
                
            found = False
            for item in cart_items:
                if item[0] == raw_id:
                    item[2] = int_qty
                    print("Cập nhật thành công")
                    found = True
                    break
            
            # bẫy 2 sp k tồn tại
            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng")

        # cn4 xóa sản phẩm
        case "4":
            print("XÓA SẢN PHẨM KHỎI GIỎ HÀNG")
            raw_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
            
            target_index = -1
            
            # tìm vị trí
            for index in range(len(cart_items)):
                if cart_items[index][0] == raw_id:
                    target_index = index
                    break
            
            # tìm tháy -> xóa 
            if target_index != -1:
                removed_item = cart_items.pop(target_index)
                print("Đã xóa hoàn toàn sản phẩm")
            else:
                # bẫy 2 nếu k tìm thấy
                print("Mã sản phẩm không tồn tại trong giỏ hàng")

        case "5":
            print("Thoát chương trình quản lý giỏ hàng")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")