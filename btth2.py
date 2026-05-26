# PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# 1. Phân tích Input / Output
# Dữ liệu đầu vào (Input):
# Lựa chọn menu (str trước khi kiểm tra và ép kiểu số nguyên).
# Chức năng 1: Tên shop, Tên sản phẩm, Mô tả sản phẩm, Danh mục sản phẩm (str), Danh sách từ khóa (str phân tách bởi dấu phẩy).
# Chức năng 3: Mã giảm giá (str).
# Chức năng 4: Từ khóa cần tìm (str), Từ khóa thay thế (str).
# Dữ liệu đầu ra (Output): Các thông báo kết quả, chuỗi sau khi chuẩn hóa, các thông số thống kê hoặc thông báo lỗi tương ứng được in trực tiếp ra màn hình console.
# 2. Đề xuất giải pháp xử lý Chuỗi & Bẫy dữ liệu (Edge Cases)
# Xử lý khoảng trắng: Sử dụng phương thức .strip() để loại bỏ khoảng trắng thừa ở hai đầu.
# Biến đổi chữ hoa/chữ thường: Sử dụng .title() (viết hoa chữ cái đầu), .lower() (chuyển chữ thường), .upper() (chuyển chữ hoa).
# Tìm kiếm và thay thế: Sử dụng toán tử in để kiểm tra tồn tại, hàm .count() để đếm số lần xuất hiện và .replace() để thay thế chuỗi.
# Xử lý bẫy dữ liệu:
# Kiểm tra chuỗi rỗng sau khi strip bằng câu lệnh điều kiện if not string.strip().
# Dùng phương thức .isdigit() để kiểm tra lựa chọn menu có phải là số hay không trước khi ép kiểu dữ liệu nhằm tránh lỗi runtime làm sập chương trình.
# PHẦN 2: TRIỂN KHAI SOURCE CODE PYTHON 
shop_name = ""
product_name = ""
product_desc = ""
category = ""
keywords_list = []
coupon_list = []

while True:
    print("\n================== HE THONG KIEM DUYET SAN PHAM SHOPEE ==================")
    print("1. Nhap du lieu san pham va xem bao cao thong ke")
    print("2. Chuan hoa ten Shop")
    print("3. Kiem tra ma giam gia hop le")
    print("4. Tim kiem va thay the tu khoa trong mo ta san pham")
    print("5. Thoat chuong trinh")
    print("========================================================================")
    
    user_choice = input("Moi ban chon chuc nang (1-5): ").strip()
    
    if not user_choice.isdigit():
        print("Loi: Lua chon khong hop le (phai la so nguyen tu 1 den 5). Vui long nhap lai!")
        continue
        
    choice = int(user_choice)
    
    if choice < 1 or choice > 5:
        print("Loi: Lua chon khong nam trong khoan 1 den 5. Vui long nhap lai!")
        continue

    if choice == 1:
        print("\n--- NHAP DU LIEU SAN PHAM ---")
        
        shop_name = input("Nhap ten shop: ")
        if not shop_name.strip():
            print("Loi: Ten shop khong duoc bo trong")
            shop_name = ""
            continue
            
        product_name = input("Nhap ten san pham: ")
        
        product_desc = input("Nhap mo ta san pham: ")
        if not product_desc.strip():
            print("Loi: Mo ta san pham khong duoc rong")
            product_desc = ""
            continue
            
        category = input("Nhap danh muc san pham: ")
        keywords_input = input("Nhap danh sach tu khoa (cach nhau boi dau phay): ")
        
        if keywords_input.strip():
            keywords_list = [kw.strip() for kw in keywords_input.split(",") if kw.strip()]
        else:
            keywords_list = []

        print("\n----------------- BAO CAO THONG KE SAN PHAM -----------------")
        print(f"Ten shop (chuan hoa khoang trang dau cuoi): '{shop_name.strip()}'")
        print(f"Ten san pham (Title Case): '{product_name.strip().title()}'")
        print(f"Mo ta san pham (Goc dau cuoi): '{product_desc.strip()}'")
        print(f"Do dai mo ta san pham: {len(product_desc)}")
        print(f"Danh muc san pham: '{category.strip().lower()}'")
        print(f"Danh sach tu khoa da chuan hoa: {keywords_list}")
        print(f"So luong tu khoa tim kiem: {len(keywords_list)}")
        print(f"Mo ta dang chu thuong: {product_desc.lower()}")
        print(f"Mo ta dang chu hoa: {product_desc.upper()}")
        print("------------------------------------------------------------")

    elif choice == 2:
        print("\n--- CHUAN HOA TEN SHOP ---")
        if not shop_name:
            print("Canh bao: Chua co du lieu ten shop. Vui long chay Chuc nang 1 truoc!")
            continue
            
        print(f"Ten shop ban dau: '{shop_name}'")
        
        normalized_shop = shop_name.strip().lower()
        normalized_shop = "-".join(normalized_shop.split())
        
        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop
            
        print(f"Ten shop sau khi duoc chuan hoa: '{normalized_shop}'")

    elif choice == 3:
        print("\n--- KIEM TRA MA GIAM GIA ---")
        coupon = input("Nhap ma giam gia can kiem tra: ")
        
        if not coupon:
            print("That bai: Ma giam gia khong duoc rong")
        elif " " in coupon:
            print("That bai: Ma giam gia khong duoc chua khoang trang")
        elif not (6 <= len(coupon) <= 12):
            print("That bai: Ma giam gia phai co do dai tu 6 den 12 ky tu")
        elif not coupon.isupper():
            print("That bai: Ma giam gia phai duoc viet hoa toan bo")
        elif not coupon.isalnum():
            print("That bai: Ma giam gia chi duoc chua chu cai va chu so")
        elif not coupon.startswith("SALE"):
            print("That bai: Ma giam gia phai bat dau bang chuoi SALE")
        else:
            print("Ma giam gia hop le")
            coupon_list.append(coupon)
            print(f"Danh sach ma giam gia hien tai: {coupon_list}")

    elif choice == 4:
        print("\n--- TIM KIEM VA THAY THE TRONG MO TA ---")
        if not product_desc:
            print("Canh bao: Chua co du lieu mo ta san pham. Vui long chay Chuc nang 1!")
            continue
            
        search_kw = input("Nhap tu khoa can tim: ")
        replace_kw = input("Nhap tu khoa thay the: ")
        
        if search_kw in product_desc:
            count_appear = product_desc.count(search_kw)
            updated_desc = product_desc.replace(search_kw, replace_kw)
            
            print(f"So len xuat hien cua tu khoa: {count_appear}")
            print(f"Mo ta sau khi thay the:\n{updated_desc}")
            product_desc = updated_desc
        else:
            print(f"Khong tim thay tu khoa '{search_kw}' trong mo ta san pham.")

    elif choice == 5:
        print("\nThoat chuong trinh")
        break
        search_kw = input("Nhập từ khóa cần tìm: ")
        replace_kw = input("Nhập từ khóa thay thế: ")
        
        if search_kw in product_desc:
            count_appear = product_desc.count(search_kw)
            updated_desc = product_desc.replace(search_kw, replace_kw)
            
            print(f"👉 Số lần xuất hiện của từ khóa: {count_appear}")
            print(f"👉 Mô tả sau khi thay thế:\n{updated_desc}")
            product_desc = updated_desc
        else:
            print(f"❌ Không tìm thấy từ khóa '{search_kw}' trong mô tả sản phẩm.")

    elif choice == 5:
        print("\nThoát chương trình")
        break