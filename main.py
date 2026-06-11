def menu():
    print("=" * 60)
    print("         ===== QUẢN LÝ DANH SÁCH KHÁCH HÀNG =====")
    print("=" * 60)
    print("""
            1. Hiển thị danh sách khách hàng
            2. Đăng ký khách hàng mới
            3. Cập Nhật thông tin giao dịch 
            4. Xóa dữ liệu khách hàng
            5. Tìm kiếm khách hàng
            6. Thống kê phân hạng thành viên
            7. Phân hạng khách hàng tự động
            8. Thoát chương trình!
            """)
    print("=" * 60)

def validate_input(prompt: str, input_type: str = "string"):
    while True:
        user_input = input(prompt)
        if not user_input:
            print("Dữ liệu không được để trống, Nhập lại!")
            continue

        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương!")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ, Nhập lại!")
                continue
        return user_input
    
def rank(employs):
    if employs < 5000000:
        return "Đồng"
    elif employs < 15000000:
        return "Bạc"
    elif employs < 30000000:
        return "Vàng"
    else:
        return "Kim cương"
        
def display_employ(employs: list[dict]):
    if not employs:
        print("Danh sách khách hàng rỗng!")
        return
    print("====Danh sách khách hàng=====")
    print(f"{"Mã KH":<8} | {"Họ tên":<20} | {"Số điện thoại":<15} | {"Tổng chi tiêu":<15} | {"Số lần mua":<15} | {"Tỷ lệ chiết khấu":<15} | {"Hạng thành viên"}")
    for employ in employs:
        print(f"{employ.get('id').upper():<8} | {employ.get('name'):<20} | {employ.get('tel') :<15} | {employ.get('sumary') :<15} | {employ.get('amount') :<15} | {employ.get('percent') :<15} | {employ.get('rank')}")

def register(employs):
    while True:
        id_employ = validate_input("Nhập vào mã khách hàng: ")
        for employ in employs:
            if (id_employ.lower() == employ.get("id").lower()):
                print("Mã khách hàng trùng lặp, Nhập lại")
                break
        else:
            name_employ = validate_input("Nhập vào tên khách hàng: ")
            tel_employ = validate_input("Nhập vào số điện thoại khách hàng: ")
            sumary_employ = validate_input("Nhập vào tổng chi tiêu: ")
            amount_buy = validate_input("Nhập vào số lượng mua ", "int")
            percent_employ = validate_input("Nhập vào tỷ lệ chiết khấu: ")
            rank_employ = rank(employs)

            new_employ = {
                "id" : id_employ,
                "name" : name_employ,
                "tel" : tel_employ,
                "sumary" : sumary_employ,
                "amount" : amount_buy,
                "percent" : percent_employ,
                "rank" : rank_employ
            }
            employs.append(new_employ)
            break

def del_employ(employs):
    del_inp = validate_input("Nhập vào mã khách hàng cần xóa: ")
    if not employs:
        print("Danh sách khách hàng rỗng!")
        return
    if del_inp.get("id").lower():
        print("")

def main():
    employs = [
        {"id" : "KH001", "name" : "Tran Minh Cuong", "tel" : "0987654321", "sumary" : "12500000", "amount" : 5, "percent" : "5%"}
    ]
    while True:
        menu()
        choice = validate_input("Nhập vào lựa chọn của bạn(1 - 8): ")
        match choice:
            case "1":
                display_employ(employs)
            case "2":
                register(employs)
            case "3":
                print()
            case "4":
                print()
            case "5":
                print()
            case "6":
                print()
            case "8":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()
