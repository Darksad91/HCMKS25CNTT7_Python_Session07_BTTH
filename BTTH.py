raw_input = "   nGuyen vaN aN  ;  2004   "
current_year = 2026
status = True
while status:
    print("===== HỆ THỐNG QUẢN LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hoá họ tên và tính chuỗi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=======================================")
    choose = input("Nhập lựa chọn của bạn (1-4): ")

    match choose:
        case '1':
            print(raw_input)  
        case '2':
            print("- Họ và tên: ", raw_input[0:17].strip().title())
            print(f"- Tuổi hiện tại: {current_year - int(raw_input[21:25])} tuổi")
        case '3':
            print("========================================")
            print("            THẺ THÀNH VIÊN MỚI          ")
            print("========================================")
            print(f"Họ và tên: {raw_input[0:17].strip().title()}")
            print(f"Mã ID    : {raw_input[14:16].upper()}{raw_input[23:25]}")
            print(f"Email:   : {raw_input[3:11:7]}{raw_input[14:16].lower()}@company.com")
            print("========================================")
        case '4':
            print("Chương trình đã dừng!")
            status == False
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 4.")