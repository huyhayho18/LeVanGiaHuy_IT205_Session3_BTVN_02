print (" --- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT --- ")

# Vòng Lặp chạy dúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân vien số", employee_number, " -- ")

# Yêu cầu kế toán nhập dữ Liệu
    working_days = int(input ("Nhập số ngày công trong thang: "))

# Kiểm tra diều kiện
    if working_days == 0:
        print ("CANH BAO: Nhan vien nghi ca thang. Khong xet duyet thuong.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đã gui Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tien thưong!")
        print("----------------------------------------------------------------------")

print("Đa hoan tat qua trình duyệt thưởng cho 3 nhân viên!")