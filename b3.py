# input: mã nhân viên, tên , phòng ban
# output: phiếu hồ sơ của tối đa 3 người

count = 0

while count < 3:
    id = input("nhập mã nhân viên: ")
    if(id.strip() == ""):
        print("[CẢNH BÁO] Dữ Liệu tên hoặc mã không hợp Lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        break

    name = input("nhập tên nhân viên: ")
    if(name.strip() == ""):
        print("[CẢNH BÁO] Dữ Liệu tên hoặc mã không hợp Lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        break
    
    Working_department = input("nhập phòng ban công tác: ")

    employees_id = "HO" + id
    
    print("--- PHIẾU HỒ SƠ ĐIỆN TỬ ---")
    print(f"mã nhân viên: {employees_id}")
    print(f"họ và tên nhân viên: {name}")
    print(f"phòng ban công tác: {Working_department}")  
    print("---------------------------")

    count += 1 
print("bạn đã nhập đủ 3 lần. THOÁT CHƯƠNG TRÌNH!!!")
