"""
    Không lưu giá trị chuỗi: Hàm .strip() và .title() không thay đổi chuỗi gốc mà trả về chuỗi mới. 
    Gán giá trị: raw_diagnosis = raw_diagnosis.strip().title()
    Hàm .extend() sẽ tách từng chữ cái của chuỗi ra thành các phần tử riêng biệt.
    Dùng .append() để thêm toàn bộ chuỗi bệnh vào danh sách.
    
"""

# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Cố gắng chuẩn hóa tên bệnh
    cleaned_diagnosis = raw_diagnosis.strip().title()
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(cleaned_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)