# 1. Phân tích Input / Output
# Dữ liệu đầu vào (Input):
# Lựa chọn chức năng từ Menu: Số nguyên hoặc chuỗi ký tự (chức năng từ 1 đến 5).
# Chức năng 1: Tên shop (str), Tên sản phẩm (str), Mô tả sản phẩm (str), 
# Danh mục sản phẩm (str), Danh sách từ khóa (str, cách nhau bởi dấu phẩy).
# Chức năng 3: Mã giảm giá (str).
# Chức năng 4: Từ khóa cần tìm (str), Từ khóa thay thế (str).
# Dữ liệu đầu ra (Output):
# In ra màn hình thông tin đã được chuẩn hóa, các thông báo lỗi cụ 
# thể khi vi phạm edge cases, hoặc thông báo thoát chương trình.
# 2. Đề xuất giải pháp xử lý chuỗi
# Loại bỏ khoảng trắng đầu/cuối: Sử dụng .strip().
# Viết hoa chữ cái đầu mỗi từ: Sử dụng .title().
# Chuyển đổi chữ hoa/thường: Sử dụng .upper() và .lower().
# Thay thế chuỗi: Sử dụng .replace("chuỗi_cũ", "chuỗi_mới").
# Đếm số lần xuất hiện: Sử dụng .count("từ_khóa").
# Tách từ khóa: Sử dụng .split(","), kết hợp với List Comprehension 
# để loại bỏ khoảng trắng dư thừa cho từng từ khóa.
# Kiểm tra ký tự và số: Sử dụng .isalnum().

shop_name = ""
product_name = ""
description = ""
category = ""
keywords_string = ""
vouchers_string = ""
choice_input = ""
choice = 0

while choice != 5:
    print("\n" + "="*15 + " HỆ THỐNG KIỂM DUYỆT SHOPEE " + "="*15)
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")
    print("="*58)
    
    choice_input = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    if not choice_input.isdigit() or int(choice_input) < 1 or int(choice_input) > 5:
        print("Lựa chọn không hợp lệ! Vui lòng nhập số nguyên từ 1 đến 5.")
        continue
        
    choice = int(choice_input)
    
    match choice:
        case 1:
            print("\n--- NHẬP THÔNG TIN SẢN PHẨM ---")
            input_shop = input("Nhập tên shop: ")
            if not input_shop.strip():
                print("Lại lỗi: Tên shop không được bỏ trống!")
                continue
                
            input_product = input("Nhập tên sản phẩm: ")
            
            input_description = input("Nhập mô tả sản phẩm: ")
            if not input_description.strip():
                print("Lại lỗi: Mô tả sản phẩm không được rỗng!")
                continue
                
            input_category = input("Nhập danh mục sản phẩm: ")
            input_keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")
            
            shop_name = input_shop.strip()
            product_name = input_product.strip().title()
            description = input_description.strip()
            category = input_category.strip().lower()
            keywords_string = input_keywords.strip()
            
            if keywords_string == "":
                keywords_count = 0
            else:
                keywords_count = keywords_string.count(",") + 1
            
            print("\n" + "-"*15 + " BÁO CÁO THỐNG KÊ " + "-"*15)
            print(f"1. Tên shop (loại bỏ khoảng trắng): '{shop_name}'")
            print(f"2. Tên sản phẩm chuẩn hóa: '{product_name}'")
            print(f"3. Mô tả sản phẩm (loại bỏ khoảng trắng): '{description}'")
            print(f"4. Độ dài mô tả sản phẩm: {len(description)} ký tự")
            print(f"5. Danh mục sản phẩm (chữ thường): '{category}'")
            print(f"6. Chuỗi từ khóa hiện tại: {keywords_string}")
            print(f"7. Số lượng từ khóa tìm kiếm: {keywords_count}")
            print(f"8. Mô tả sản phẩm (toàn bộ chữ thường): {description.lower()}")
            print(f"9. Mô tả sản phẩm (toàn bộ chữ hoa): {description.upper()}")
            print("-"*48)

        case 2:
            if not shop_name:
                print("Chưa có dữ liệu tên shop. Vui lòng chạy chức năng 1 trước!")
                continue
                
            print("\n--- CHUẨN HÓA TÊN SHOP ---")
            print(f"Tên shop ban đầu: '{shop_name}'")
            
            clean_shop = shop_name.lower().replace("@", "")
            
            while "  " in clean_shop:
                clean_shop = clean_shop.replace("  ", " ")
            clean_shop = clean_shop.replace(" ", "-")
            
            if not clean_shop.startswith("shop-"):
                clean_shop = "shop-" + clean_shop
                
            print(f"Tên shop sau khi được chuẩn hóa: '{clean_shop}'")

        case 3:
            print("\n--- KIỂM TRA MÃ GIẢM GIÁ (VOUCHER) ---")
            input_voucher = input("Nhập mã giảm giá cần kiểm tra: ").strip()
            
            is_valid = True
            error_messages = "" 
            
            if input_voucher == "":
                is_valid = False
                error_messages += "+ Mã giảm giá không được rỗng\n"
            else:
                if " " in input_voucher:
                    is_valid = False
                    error_messages += "+ Mã giảm giá không được chứa khoảng trắng\n"
                
                if not (6 <= len(input_voucher) <= 12):
                    is_valid = False
                    error_messages += "+ Mã giảm giá phải có độ dài từ 6 đến 12 ký tự\n"
                    
                if not input_voucher.isupper():
                    is_valid = False
                    error_messages += "+ Mã giảm giá phải được viết hoa toàn bộ\n"
                    
                if not input_voucher.isalnum():
                    is_valid = False
                    error_messages += "+ Mã giảm giá chỉ được chứa chữ cái và chữ số\n"
                    
                if not input_voucher.startswith("SALE"):
                    is_valid = False
                    error_messages += "+ Mã giảm giá phải bắt đầu bằng chuỗi 'SALE'\n"
            
            if is_valid:
                print("Mã giảm giá hợp lệ")
                if vouchers_string == "":
                    vouchers_string = input_voucher
                else:
                    vouchers_string += ", " + input_voucher
                print(f"Danh sách mã giảm giá hiện tại: {vouchers_string}")
            else:
                print("Mã giảm giá KHÔNG hợp lệ. Lý do:")
                print(error_messages, end="")

        case 4:
            if not description:
                print("Chưa có dữ liệu mô tả sản phẩm. Vui lòng chạy chức năng 1 trước!")
                continue
                
            print("\n--- TÌM KIẾM & THAY THẾ TRONG MÔ TẢ ---")
            print(f"Mô tả sản phẩm hiện tại:\n{description}")
            
            search_word = input("Từ khóa cần tìm: ")
            replace_word = input("Từ khóa thay thế: ")
            
            if search_word in description:
                word_count = description.count(search_word)
                description = description.replace(search_word, replace_word)
                
                print(f"\n=> Số lần xuất hiện của từ khóa '{search_word}': {word_count}")
                print(f"=> Mô tả sau khi thay thế:\n{description}")
            else:
                print(f"Không tìm thấy từ khóa '{search_word}' trong mô tả sản phẩm.")

        case 5:
            print("\nThoát chương trình thành công. Hẹn gặp lại!")