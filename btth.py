name = str(input('Nhập tên bệnh nhân: '))
dob = int(input('Nhập năm sinh: '))
sick_day = int(input('Nhập số ngày bị bệnh: '))
temperature = float(input('Nhập nhiệt độ cơ thể (độ C): '))
price = float(input('Nhập chi phí khám: '))

age = 2026 - dob
total_price = price + (price * 0.1)
# Tên không được để trống
if not name: 
    print('Tên không được để trống')
# Năm sinh phải nằm trong khoảng hợp lệ (1900 → năm hiện tại)
elif dob < 1900 or dob > 2026:
    print('Năm sinh không hợp lệ')
# Số ngày bị bệnh ≥ 0
elif sick_day < 0:
    print('Số ngày bị bệnh không hợp lệ')
# Nhiệt độ nằm trong khoảng 30 → 45°C
elif temperature > 45 or temperature < 30 :
    print("Nhiệt độ không hợp lệ")
# Chi phí khám > 0
elif price <= 0: 
    print('Chi phí khám không hợp lệ')
else: 
    print('Kết quả')
    print('Tên: ', name)
    print('Tuổi', age)
    print("Nhiệt độ: ", temperature, "C")
    print("Số ngày bị bệnh: ", sick_day)
    if temperature > 38 and sick_day > 3 :
        print("Tình trạng: Nguy hiểm" )
    elif temperature > 38 :
        print("Tình trạng: Sốt cao" )
    elif temperature <= 37.5 :
        print("Tình trạng: Sốt nhẹ" )
    else :
        print("Tình trạng: Bình thường" )
    if age > 60 and temperature > 38 and sick_day > 3 :
        print("Mức độ ưu tiên: Cấp cứu" )
    elif age > 60 and sick_day < 3 :
        print("Mức độ ưu tiên: Ưu tiên cao" )
    else :
        print("Mức độ ưu tiên: Bình thường")

    print("Tổng chi phí: ", total_price, "VND")

    text_total = "Cao" if total_price > 500000 else "Thấp"
    print("Mức chi phí:", text_total)
