total_defective = 0
i=1
while True:
    defective_counter = int(input(f"Nhập số hàng lỗi của quầy {i}: "))
    i+=1
    total_defective+=defective_counter
    if defective_counter == -1 :
        print("Thống kê hoàn tất!")
        break
print("Tổng số hàng lỗi thu hồi trong ngày: ",total_defective)