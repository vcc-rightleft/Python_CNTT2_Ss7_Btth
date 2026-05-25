def main():
    raw_input = "   nGuyen vaN aN  ;  2004   "
    
    while True:
        print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
        print("1. Hiển thị chuỗi dữ liệu gốc")
        print("2. Chuẩn hóa Họ tên và tính Tuổi")
        print("3. Tạo Mã ID và Email tự động")
        print("4. Thoát chương trình")
        print("=====================================")
        
        choice = input("Nhập lựa chọn của bạn (1-4): ")
        
        if choice == '1':
            print(f"\n[+] Dữ liệu gốc: '{raw_input}'")
            
        elif choice == '2':
            parts = raw_input.split(';')
            name_normalized = " ".join(parts[0].split()).title()
            birth_year = int(parts[1].strip())
            age = 2026 - birth_year
            
            print("\n KẾT QUẢ CHUẨN HÓA:")
            print(f"- Họ và tên : {name_normalized}")
            print(f"- Tuổi      : {age} tuổi")
            
        elif choice == '3':
            parts = raw_input.split(';')
            name_words = parts[0].split()
            year_str = parts[1].strip()
            
            last_name = name_words[0].lower()
            first_name = name_words[-1].lower()
            middle_names = name_words[1:-1] 
            
            mid_initials = "".join([word[0] for word in middle_names])
            email = f"{last_name[0]}{mid_initials}{first_name}@company.com"
            
            id_code = f"{first_name.upper()}{year_str[-2:]}"
            full_name = " ".join(name_words).title()
            
            print("\n" + f"┌{'─'*32}┐")
            print(f"│{'THẺ THÀNH VIÊN':^32}│")
            print(f"├{'─'*32}┤")
            print(f"│ Họ tên : {full_name:<21} │")
            print(f"│ ID     : {id_code:<21} │")
            print(f"│ Email  : {email:<21} │")
            print(f"└{'─'*32}┘")
            
        elif choice == '4':
            print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
            break
            
        else:
            print("\n[!] Lựa chọn không hợp lệ, vui lòng nhập lại!")