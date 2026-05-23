qty_laptop = 0
qty_phone = 0
qty_tablet = 0
LOW_STOCK_THRESHOLD = 5

while True:
    print("========================================")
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
        print("1. Laptop    :", qty_laptop, "sản phẩm")
        print("2. Điện thoại :", qty_phone, "sản phẩm")
        print("3. Máy tính bảng:", qty_tablet, "sản phẩm")
        print("--------------------------------")
        
    elif choice == "2":
        print("--- CHỨC NĂNG 2: NHẬP KHO HÀNG HÓA ---")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")
        item_choice = input("Chọn mặt hàng muốn nhập (1-3): ")
        
        if item_choice == "1" or item_choice == "2" or item_choice == "3":
            amount_in_str = input("Nhập số lượng cần thêm: ")
            amount_in = int(amount_in_str)
            
            if amount_in < 0:
                print("LOI: Số lượng nhập không được nhỏ hơn 0.")
            else:
                if item_choice == "1":
                    qty_laptop = qty_laptop + amount_in
                    print("Thanh cong: Da nhap kho Laptop. Ton kho moi:", qty_laptop)
                elif item_choice == "2":
                    qty_phone = qty_phone + amount_in
                    print("Thanh cong: Da nhap kho Dien thoai. Ton kho moi:", qty_phone)
                elif item_choice == "3":
                    qty_tablet = qty_tablet + amount_in
                    print("Thanh cong: Da nhap kho May tinh bang. Ton kho moi:", qty_tablet)
        else:
            print("LOI: Mat hang chon khong hop le.")
            
    elif choice == "3":
        print("--- CHỨC NĂNG 3: XUẤT KHO HÀNG HÓA ---")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")
        item_choice = input("Chọn mặt hàng muốn xuất (1-3): ")
        
        if item_choice == "1" or item_choice == "2" or item_choice == "3":
            amount_out_str = input("Nhập số lượng cần xuất: ")
            amount_out = int(amount_out_str)
            
            if amount_out < 0:
                print("LOI: Số lượng xuất không được nhỏ hơn 0.")
            else:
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
                        print("Thanh cong: Da xuat kho May tinh bang. Ton kho con lai:", qty_tablet)
        else:
            print("LOI: Mat hang chon khong hop le.")
            
    elif choice == "4":
        print("--- CHỨC NĂNG 4: CẢNH BÁO HÀNG TỒN KHO THẤP ---")
        low_stock_count = 0
        
        if qty_laptop < LOW_STOCK_THRESHOLD:
            print("CANH BAO: Laptop sap het hang (Hien tai:", qty_laptop, "< Nguong:", LOW_STOCK_THRESHOLD, ")")
            low_stock_count = low_stock_count + 1
            
        if qty_phone < LOW_STOCK_THRESHOLD:
            print("CANH BAO: Dien thoai sap het hang (Hien tai:", qty_phone, "< Nguong:", LOW_STOCK_THRESHOLD, ")")
            low_stock_count = low_stock_count + 1
            
        if qty_tablet < LOW_STOCK_THRESHOLD:
            print("CANH BAO: May tinh bang sap het hang (Hien tai:", qty_tablet, "< Nguong:", LOW_STOCK_THRESHOLD, ")")
            low_stock_count = low_stock_count + 1
            
        if low_stock_count == 0:
            print("An toan: Tat ca cac mat hang deu co so luong ton kho dat muc on dinh.")
            
    elif choice == "5":
        print("--- CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH ---")
        print("Chuong trinh dang ket thuc...")
        break
        
    else:
        print("LOI: Lua chon khong hop le! Vui long chon tu 1 den 5.")