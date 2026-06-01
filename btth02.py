product_description = ""

while True:

    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    # Bẫy 4
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    # Bẫy 3
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ!")
        continue

    if choice == 1:

        shop_name = input("Nhập tên shop: ")

        # Bẫy 1
        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ")

        product_description = input("Nhập mô tả sản phẩm: ")

        # Bẫy 2
        if product_description.strip() == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        category = input("Nhập danh mục sản phẩm: ")

        keywords = input(
            "Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): "
        )

        # Chuẩn hóa
        shop_name_clean = shop_name.strip()

        product_name_clean = product_name.strip().title()

        description_clean = product_description.strip()

        category_clean = " ".join(
            category.strip().split()
        ).lower()

        keyword_list = [
            keyword.strip()
            for keyword in keywords.split(",")
            if keyword.strip() != ""
        ]

        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print("Tên shop:", shop_name_clean)

        print("Tên sản phẩm:", product_name_clean)

        print("Mô tả:", description_clean)

        print("Độ dài mô tả:", len(description_clean))

        print("Danh mục:", category_clean)

        print("Danh sách từ khóa:", keyword_list)

        print("Số lượng từ khóa:", len(keyword_list))

        print("Mô tả chữ thường:")
        print(description_clean.lower())

        print("Mô tả chữ hoa:")
        print(description_clean.upper())

    elif choice == 2:

        shop_name = input("Nhập tên shop: ")

        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        normalized_shop = "-".join(
            shop_name.strip().lower().split()
        )

        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop

        print("Tên shop ban đầu:", shop_name)
        print("Tên shop sau chuẩn hóa:", normalized_shop)

    elif choice == 3:

        discount_code = input(
            "Nhập mã giảm giá: "
        )

        if discount_code == "":
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Độ dài mã giảm giá phải từ 6 đến 12 ký tự")

        elif not discount_code.isupper():
            print("Mã giảm giá phải viết hoa toàn bộ")

        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")

        else:
            print("Mã giảm giá hợp lệ")

    elif choice == 4:

        if product_description.strip() == "":
            print(
                "Chưa có mô tả sản phẩm. Hãy nhập dữ liệu ở chức năng 1 trước."
            )
            continue

        keyword_find = input(
            "Nhập từ khóa cần tìm: "
        )

        keyword_replace = input(
            "Nhập từ khóa thay thế: "
        )

        count_keyword = product_description.count(
            keyword_find
        )

        if count_keyword > 0:

            new_description = product_description.replace(
                keyword_find,
                keyword_replace
            )

            print(
                "Số lần xuất hiện của từ khóa:",
                count_keyword
            )

            print("Mô tả sau khi thay thế:")
            print(new_description)

        else:
            print(
                "Không tìm thấy từ khóa trong mô tả sản phẩm."
            )

    elif choice == 5:
        print("Thoát chương trình")
        break