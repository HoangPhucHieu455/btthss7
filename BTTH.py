# Hệ thống xử lý thành viên

raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        print("Chuỗi dữ liệu gốc:", raw_input)

    elif choice == "2":
        parts = raw_input.split(";")
        if len(parts) == 2:
            name = parts[0].strip().title()
            year = parts[1].strip()
            age = 2026 - int(year)
            print("Họ tên:", name)
            print("Năm sinh:", year)
            print("Tuổi:", age)
        else:
            print("Dữ liệu không hợp lệ")

    elif choice == "3":
        parts = raw_input.split(";")
        if len(parts) == 2:
            name = parts[0].strip().title()
            year = parts[1].strip()
            words = name.split()
            if len(words) >= 3:
                first = words[0][0].lower()
                middle = words[1][0].lower()
                last = words[-1].lower()
                email = first + middle + last + "@company.com"
                member_id = words[-1].upper() + year[-2:]
                print("\n===== THẺ THÀNH VIÊN =====")
                print(f"{'Họ tên':<15}: {name}")
                print(f"{'Năm sinh':<15}: {year}")
                print(f"{'Mã ID':<15}: {member_id}")
                print(f"{'Email':<15}: {email}")
                print("===========================")
            else:
                print("Không đủ thông tin để tạo thẻ")
        else:
            print("Dữ liệu không hợp lệ")

    elif choice == "4":
        print("Tạm biệt! Hẹn gặp lại.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
