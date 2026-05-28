inventory = int(input("Nhập số lượng tồn kho: "))
if inventory >= 50:
    status = ("Hàng đầy kho")
    print("Tình trạng: ", status)
elif inventory >= 10:
    status = ("Mức an toàn")
    print("Tình trạng: ", status)
else:
    status = ("Sắp hết hàng, cần báo cáo kho nhập thêm")
    print("Tình trạng: ", status)
