raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "


while True:
    print("=====================================================================================")
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("=====================================================================================")
    while True:
        choose = int(input("Nhập lựa chọn của bạn (1-4):"))
        if(choose < 1 or choose > 4):
            print("Nhập lựa chọn không hợp lệ. Vui lòng nhập lại!")
        else:
            break

    match choose:
        case 1:
            print("Chuỗi dữ liệu gốc:", raw_data)
        case 2:
            print("===================---BÁO CÁO NHÂN SỰ---===================")
            each_employees = raw_data.split("|")
            for each_employee in each_employees:
                information_field_of_each_employee = each_employee.split(";")

                id = information_field_of_each_employee[0].strip().upper()
                name = information_field_of_each_employee[1].strip().title()
                phone = information_field_of_each_employee[2].strip().replace("-","")
                department = information_field_of_each_employee[3].strip().upper()

                if (phone.isdigit()):
                    phone = "******" + phone[-4:-1]
                else:
                    phone = "Invakid Format"
                
                print(f"{id:<10} | {name:<15} | {phone:<15} | {department:<15}")

        case 3:
            search_id = input("Nhập mã id cần tìm:").strip().upper()

            check = 0

            each_employees = raw_data.split("|")
            for each_employee in each_employees:
                information_field_of_each_employee = each_employee.split(";")

                id = information_field_of_each_employee[0].strip().upper()
                name = information_field_of_each_employee[1].strip().title()
                phone = information_field_of_each_employee[2].strip().replace("-","")
                department = information_field_of_each_employee[3].strip().upper()

                if (phone.isdigit()):
                    phone = "******" + phone[-4:-1]
                else:
                    phone = "Invakid Format"
                
                if(search_id == id):
                    print(f"Thông tin nhân viên có mã {search_id}:")
                    print(f"{id:<10} | {name:<15} | {phone:<15} | {department:<15}")
                    check += 1
                    break
                
            if(check == 0):
                print(f"Không tìm thấy nhân viên với mã id: {search_id}")

        case 4:
            print("KẾT THÚC CHƯƠNG TRÌNH!")
            break