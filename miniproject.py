qty_laptop = 0
qty_phone = 0
qty_tablet = 0
LOW_STOCK_THRESHOLD = 10

while True:
    print("\n========================================")
    print("     HỆ THỐNG QUẢN LÝ KHO RIKKEI ACADEMY")
    print("========================================")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    print("========================================")
    
    choice = input("Vui lòng chọn chức năng (1-5): ")
    
    if choice == "1":
        print("--- CHỨC NĂNG 1: BÁO CÁO TỒN KHO HIỆN TẠI ---")
        
        # Sử dụng vòng lặp for chạy 1 lần để tạo chuỗi dấu sao theo đúng đặc tả
        for i in range(1):
            print("1. Laptop (", qty_laptop, "): ", qty_laptop * "*")
            print("2. Điện thoại (", qty_phone, "): ", qty_phone * "*")
            print("3. Máy tính bảng (", qty_tablet, "): ", qty_tablet * "*")
            
        print("--------------------------------")
        
    elif choice == "2":
        print("--- CHỨC NĂNG 2: NHẬP KHO HÀNG HÓA ---")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")
        item_choice = input("Chọn mặt hàng muốn nhập (1-3): ")
        
        if item_choice == "1" or item_choice == "2" or item_choice == "3":
            while True:
                amount_in_str = input("Nhập số lượng cần thêm: ")
                if amount_in_str.isdigit():
                    amount_in = int(amount_in_str)
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
            if item_choice == "1":
                qty_laptop = qty_laptop + amount_in
                print("Thanh cong: Da nhap kho Laptop. Ton kho moi:", qty_laptop)
            elif item_choice == "2":
                qty_phone = qty_phone + amount_in
                print("Thanh cong: Da nhap kho Dien thoai. Ton kho moi:", qty_phone)
            elif item_choice == "3":
                qty_tablet = qty_tablet + amount_in
                print("Thanh cong: Da nhap kho May tính bang. Ton kho moi:", qty_tablet)
        else:
            print("LOI: Mat hang chon khong hop le.")
            
    elif choice == "3":
        print("--- CHỨC NĂNG 3: XUẤX KHO HÀNG HÓA ---")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")
        item_choice = input("Chọn mặt hàng muốn xuất (1-3): ")
        
        if item_choice == "1" or item_choice == "2" or item_choice == "3":
            while True:
                amount_out_str = input("Nhập số lượng cần xuất: ")
                if amount_out_str.isdigit():
                    amount_out = int(amount_out_str)
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
            if item_choice == "1":
                if amount_out > qty_laptop:
                    print("LOI: Khong du hang! Trong kho chi con:", qty_laptop)
                else:
                    qty_laptop = qty_laptop - amount_out
                    print("Thanh cong: Da xuat kho Laptop. Ton kho con lai:", qty_laptop)
            elif item_choice == "2":
                if amount_out > qty_phone:
                    print("LOI: Khong du hang! Trong kho chi con:", qty_phone)
                else:
                    qty_phone = qty_phone - amount_out
                    print("Thanh cong: Da xuat kho Dien thoai. Ton kho con lai:", qty_phone)
            elif item_choice == "3":
                if amount_out > qty_tablet:
                    print("LOI: Khong du hang! Trong kho chi con:", qty_tablet)
                else:
                    qty_tablet = qty_tablet - amount_out
                    print("Thanh cong: Da xuat kho May tính bang. Ton kho con lai:", qty_tablet)
        else:
            print("LOI: Mat hang chon khong hop le.")
            
    elif choice == "4":
        print("--- CHỨC NĂNG 4: CẢNH BÁO HÀNG TỒN KHO THẤP ---")
        low_stock_count = 0
        
        # Điều kiện kiểm tra < 10 và in đúng mẫu chuỗi của đề bài
        if qty_laptop < LOW_STOCK_THRESHOLD:
            print("[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn", qty_laptop, "sản phẩm)")
            low_stock_count = low_stock_count + 1
            
        if qty_phone < LOW_STOCK_THRESHOLD:
            print("[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn", qty_phone, "sản phẩm)")
            low_stock_count = low_stock_count + 1
            
        if qty_tablet < LOW_STOCK_THRESHOLD:
            print("[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn", qty_tablet, "sản phẩm)")
            low_stock_count = low_stock_count + 1
            
        if low_stock_count == 0:
            print("An toan: Tat ca cac mat hang deu co so luong ton kho dat muc on dinh.")
            
    elif choice == "5":
        print("--- CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH ---")
        print("Chuong trinh dang ket thuc...")
        break
        
    else:
        print("LOI: Lua chon khong hop le! Vui long chon tu 1 den 5.")