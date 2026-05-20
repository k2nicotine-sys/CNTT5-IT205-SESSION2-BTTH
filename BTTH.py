# Nhập thông tin bệnh nhân
patient_name = input("Mời nhập tên bệnh nhân: ")
birth_year = int(input("Mời nhập năm sinh: "))
days_sick = int(input("Mời nhập số ngày bị bệnh: "))
temperature = float-(input("Mời nhập nhiệt độ cơ thể (°C): "))
examination_cost = int(input("Mời nhập chi phí khám: "))

# Kiểm tra tính hợp lệ của dữ liệu
current_year = 2026  # Năm hiện tại
if not patient_name:
    print("LỖI: Tên không được để trống!")
    exit()
if birth_year < 1900 or birth_year > current_year:
    print("LỖI: Năm sinh không hợp lệ!")
    exit()
if days_sick < 0:
    print("LỖI: Số ngày bị bệnh không hợp lệ!")
    exit()
if temperature < 30 or temperature > 45:
    print("LỖI: Nhiệt độ không hợp lệ!")
    exit()
if examination_cost <= 0:
    print("LỖI: Chi phí khám không hợp lệ!")
    exit()

# Tính toán thông tin
age = current_year - birth_year
surcharge = examination_cost * 0.1
total_cost = examination_cost + surcharge

# Phân loại tình trạng sức khỏe
if temperature > 38 and days_sick > 3:
    health_status = "Nguy hiểm"
elif temperature > 38:
    health_status = "Sốt cao"
elif temperature > 37.5:
    health_status = "Sốt nhẹ"
else:
    health_status = "Bình thường"

# Đánh giá mức độ ưu tiên
if health_status == "Nguy hiểm":
    if age > 60:
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"
else:
    priority = "Bình thường"

# Đánh giá mức chi phí
cost_level = "Cao" if total_cost > 500000 else "Thấp"

# Hiển thị kết quả
print("\n--- Kết quả đánh giá ---")
print(f"Tên bệnh nhân: {patient_name}")
print(f"Tuổi: {age}")
print(f"Tình trạng sức khỏe: {health_status}")
print(f"Mức độ ưu tiên: {priority}")
print(f"Tổng chi phí khám: {total_cost:.2f} VND")
print(f"Mức chi phí: {cost_level}")
