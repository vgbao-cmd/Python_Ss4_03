count_bill = int(input("Nhập số lượng hóa đơn: "))
max_bill = 0
min_bill = 0

for i in range(count_bill):
    value_bill = float(input(f"Nhập hóa đơn thứ {i+1}: "))
    if i == 0:
        max_bill = value_bill
        min_bill = value_bill
    else:
        if max_bill < value_bill:
            max_bill = value_bill
        if min_bill > value_bill:
            min_bill = value_bill
print("---Kết quả tính toán ca---")
print(f"Hóa đơn có giá trị cao nhất: {max_bill} VNĐ")
print(f"Hóa đơn có giá trị thấp nhất: {min_bill} VNĐ")