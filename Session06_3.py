inventory = 100

while True:
    export_quantity = int(input("Nhập số lượng hàng hóa muốn xuất: "))
    if export_quantity < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif export_quantity > inventory:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        print("Xuất kho thành công!")
        inventory -= export_quantity
        break