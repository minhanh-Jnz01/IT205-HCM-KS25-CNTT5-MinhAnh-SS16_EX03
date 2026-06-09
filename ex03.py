'''
Phân tích Input/Output cho từng hàm
Hàm validate_gender(gender_input)
Input: gender_input (str) - giới tính người dùng nhập.
Xử lý: Dùng .strip() loại bỏ khoảng trắng, .lower() chuyển về chữ thường, kiểm tra có phải "nam" hoặc "nu" hay không.
Output: bool
True: hợp lệ.
False: không hợp lệ.
Hàm find_patient_index(patient_list, patient_id)
Input:
patient_list (list): danh sách bệnh nhân.
patient_id (str): mã bệnh nhân cần tìm.
Xử lý: Chuẩn hóa mã bằng .strip().upper(), duyệt danh sách và so sánh mã bệnh nhân.
Output: int
Trả về vị trí (index) nếu tìm thấy.
Trả về -1 nếu không tìm thấy.
Hàm display_patients()
Input: Không có tham số.
Xử lý: Duyệt danh sách bệnh nhân và hiển thị thông tin.
Output: Không trả về giá trị (None).
Hàm add_patient()
Input: Dữ liệu nhập từ bàn phím gồm mã BN, tên BN, giới tính, chẩn đoán bệnh.
Xử lý:
Kiểm tra dữ liệu rỗng.
Kiểm tra trùng mã bệnh nhân.
Kiểm tra giới tính hợp lệ.
Chuẩn hóa dữ liệu chuỗi.
Thêm bệnh nhân mới bằng .append().
Output: Không trả về giá trị (None).
Hàm update_diagnosis()
Input: Mã bệnh nhân và chẩn đoán mới.
Xử lý:
Tìm bệnh nhân bằng find_patient_index().
Kiểm tra dữ liệu nhập.
Cập nhật phần tử bệnh trong danh sách con.
Output: Không trả về giá trị (None).
Hàm search_by_disease()
Input: Từ khóa tên bệnh.
Xử lý:
Duyệt toàn bộ danh sách.
So sánh bằng .lower() để không phân biệt hoa thường.
Đếm số kết quả tìm được.
Output: Không trả về giá trị (None).
'''


patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    """Kiểm tra giới tính hợp lệ."""
    gender = gender_input.strip().lower()
    return gender == "nam" or gender == "nu"

def find_patient_index(patient_list, patient_id):
    """Tìm vị trí bệnh nhân theo mã."""
    patient_id = patient_id.strip().upper()

    for index in range(len(patient_list)):
        if patient_list[index][0] == patient_id:
            return index

    return -1

def display_patients():
    """Hiển thị danh sách bệnh nhân."""
    if len(patients) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
    else:
        print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
        print(f"STT|Mã bệnh nhân | Tên bệnh nhân          | Giới tính | Chẩn đoán bệnh              |")
        stt = 1
        for patient in patients:
            print(f"{stt:<3}|{patient[0]:<13}| {patient[1]:<22}| {patient[2]:<10}| {patient[3]:<28}|")
            stt += 1

def add_patient():
    """Tiếp nhận bệnh nhân mới."""
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patients, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    patient_name = " ".join(input("Nhập tên bệnh nhân: ").split()).title()

    if patient_name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender = input("Nhập giới tính Nam/Nu: ").strip().lower()

        if validate_gender(gender):
            gender = gender.capitalize()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    disease = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    patient = [patient_id, patient_name, gender, disease]
    patients.append(patient)

    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis():
    """Cập nhật chẩn đoán bệnh."""
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patients, patient_id)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(f"Tìm thấy bệnh nhân: {patients[index][1]}")
    print(f"Chẩn đoán hiện tại: {patients[index][3]}")

    new_disease = input("Nhập chẩn đoán mới: ").strip().capitalize()

    if new_disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patients[index][3] = new_disease

    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease():
    """Tìm kiếm bệnh nhân theo tên bệnh."""
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input("Nhập từ khóa tên bệnh: ").strip()

    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("Kết quả tìm kiếm:")

    for patient in patients:
        if keyword.lower() in patient[3].lower():
            count += 1
            print(f"{count}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

while True:
    print("""
        ===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
        1. Hiển thị danh sách bệnh nhân
        2. Tiếp nhận bệnh nhân mới
        3. Cập nhật chẩn đoán bệnh theo mã BN
        4. Tìm kiếm và thống kê theo tên bệnh
        5. Thoát chương trình
        ===========================================
    """)

    choice = input(">>>> Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            display_patients()
        case "2":
            add_patient()
        case "3":
            update_diagnosis()
        case "4":
            search_by_disease()
        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không tồn tại!")
            continue