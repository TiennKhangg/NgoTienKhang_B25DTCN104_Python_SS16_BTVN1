patient_diagnoses = ["Sốt Xuất Huyết"]
def add_diagnosis(raw_diagnosis, current_list):
    new_diagnosis = raw_diagnosis.strip().title()
    current_list.append(new_diagnosis)
    return current_list

raw_diagnosis  = " viEm phE QUan "
updated_diagnoses = add_diagnosis(raw_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)

# Vì string là bất biến nên không thể thay đổi trực tiếp nên em đã tạo 1 cái new_diagnosis để lưu giá trị thay đổi
# ta lưu theo kiểu :     new_diagnosis = raw_diagnosis.strip().title()
# extend() khi nhận một chuỗi sẽ coi chuỗi là một tập hợp ký tự và thêm từng ký tự vào danh sách:
# để thay add hoàn chỉnh ta thay bằng append