# # 1. PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

# ## Phân tích Input/Output

# ### 1. display_statements(records)

# Input:

# * records (list chứa các dictionary học viên)

# Output:

# * Không return, chỉ in sao kê điểm số

# Luồng xử lý:

# * Duyệt danh sách học viên
# * Xác định trạng thái dựa trên current_points
# * In thông tin

# ---

# ### 2. redeem_rewards(records)

# Input:

# * records

# Output:

# * Không return

# Luồng xử lý:

# * Nhập mã học viên
# * Tìm học viên
# * Nhập số điểm cần tiêu
# * Kiểm tra hợp lệ
# * Trừ current_points
# * Cộng spent_points
# * In kết quả

# ---

# ### 3. appeal_score(records)

# Input:

# * records

# Output:

# * Không return

# Luồng xử lý:

# * Nhập mã học viên
# * Tìm học viên
# * Nhập số điểm cần hoàn
# * Kiểm tra không vượt spent_points
# * Cập nhật dữ liệu
# * In kết quả

# ---

# ### 4. activate_multiplier(records)

# Input:

# * records

# Output:

# * Không return

# Luồng xử lý:

# * Nhập mã học viên
# * Nhập hệ số mới
# * Kiểm tra từ 1.0 đến 3.0
# * Cập nhật multiplier
# * In kết quả

# ---

# ### 5. grade_assignment(records)

# Input:

# * records

# Output:

# * Không return

# Luồng xử lý:

# * Nhập mã học viên
# * Nhập điểm gốc
# * Tính điểm thực nhận
# * Cộng vào current_points
# * In kết quả

# ---

# ### 6. find_student(records, student_id)

# Input:

# * records
# * student_id

# Output:

# * dictionary hoặc None

# Luồng xử lý:

# * Duyệt danh sách
# * So sánh student_id
# * Nếu tìm thấy trả về học viên
# * Không tìm thấy trả về None

# ## Lợi ích của việc tách hàm find_student()

# * Tránh lặp code ở nhiều chức năng
# * Dễ bảo trì
# * Dễ sửa lỗi
# * Tăng khả năng tái sử dụng
# * Đúng nguyên tắc Single Responsibility

# ---

# # PSEUDOCODE

# ## Chức năng 2: redeem_rewards()

# Bắt đầu

# Nhập mã học viên

# Chuẩn hóa mã

# Tìm học viên

# Nếu không tìm thấy
# Báo lỗi
# Kết thúc

# Nhập số điểm cần tiêu

# Nếu <= 0
# Báo lỗi
# Nhập lại

# Nếu lớn hơn current_points
# Báo lỗi
# Kết thúc

# current_points -= điểm tiêu

# spent_points += điểm tiêu

# Thông báo thành công

# Kết thúc

# ---

# ## Chức năng 5: grade_assignment()

# Bắt đầu

# Nhập mã học viên

# Chuẩn hóa mã

# Tìm học viên

# Nếu không tồn tại
# Báo lỗi
# Kết thúc

# Nhập điểm gốc

# Nếu <= 0
# Báo lỗi
# Nhập lại

# Tính:

# reward = score * multiplier

# current_points += reward

# In điểm nhận được

# Thông báo thành công

# Kết thúc

# 2. SOURCE CODE

student_records = [
{
"student_id": "RA01",
"name": "Nguyễn Văn Code",
"current_points": 1500,
"spent_points": 500,
"refunded_points": 0,
"multiplier": 1.0
},
{
"student_id": "RA02",
"name": "Trần Thị Bug",
"current_points": 800,
"spent_points": 1200,
"refunded_points": 100,
"multiplier": 1.5
},
{
"student_id": "RA03",
"name": "Lê Văn Fix",
"current_points": 300,
"spent_points": 0,
"refunded_points": 0,
"multiplier": 2.0
}
]

def find_student(records, student_id):
    for student in records:
        if student["student_id"] == student_id:
            return student
    return None

def get_positive_int(message):
    while True:
        try:
            value = int(input(message))
            if value > 0:
                return value

            print("Vui lòng nhập số nguyên dương!")

        except ValueError:
            print("Vui lòng nhập số nguyên dương!")
            
def get_multiplier():
    while True:
        try:
            value = float(input("Nhập hệ số nhân mới (1.0 - 3.0): "))


            if 1.0 <= value <= 3.0:
                return value

            print("Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0")

        except ValueError:
            print("Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0")

def display_statements(records):
    print("--- SAO KÊ ĐIỂM SỐ ---")

    for index, student in enumerate(records, start=1):

        point = student["current_points"]

        if point < 500:
            status = "Cần tích lũy thêm"
        elif point <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"

    print(f"{index}. Mã: {student['student_id']} | Tên: {student['name']} | Hiện có: {student['current_points']} | Đã tiêu: {student['spent_points']} | Hoàn trả: {student['refunded_points']} | Hệ số: x{student['multiplier']} | Trạng thái: {status}")

print("----------------------")

def redeem_rewards(records):
    student_id = input("Nhập mã học viên đổi quà: ").strip().upper()

    student = find_student(records, student_id)

    if not student:
        print("Không tìm thấy hồ sơ học viên!")
        return

    point = get_positive_int("Nhập số điểm cần tiêu: ")

    if point > student["current_points"]:
        print("Số dư điểm không đủ để thực hiện giao dịch!")
        return

    student["current_points"] -= point
    student["spent_points"] += point

    print(f"Giao dịch thành công! '{student['name']}' đã tiêu {point} điểm. Số dư còn lại: {student['current_points']} điểm.")

def appeal_score(records):
    student_id = input("Nhập mã học viên cần phúc khảo: ").strip().upper()

    student = find_student(records, student_id)

    if not student:
        print("Không tìm thấy hồ sơ học viên!")
        return

    point = get_positive_int("Nhập số điểm hoàn lại: ")

    if point > student["spent_points"]:
        print("Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
        return

    student["spent_points"] -= point
    student["current_points"] += point
    student["refunded_points"] += point

    print(f"Hoàn điểm thành công! '{student['name']}' được cộng lại {point} điểm.")

def activate_multiplier(records):
    student_id = input("Nhập mã học viên nhận hệ số: ").strip().upper()

    student = find_student(records, student_id)

    if not student:
        print("Không tìm thấy hồ sơ học viên!")
        return

    multiplier = get_multiplier()

    student["multiplier"] = multiplier

    print(f"Đã kích hoạt hệ số x{multiplier} cho học viên '{student['name']}'.")

def grade_assignment(records):
    student_id = input("Nhập mã học viên vừa nộp bài: ").strip().upper()

    student = find_student(records, student_id)

    if not student:
        print("Không tìm thấy hồ sơ học viên!")
        return

    score = get_positive_int("Nhập số điểm gốc đạt được: ")

    reward = score * student["multiplier"]

    student["current_points"] += reward

    print(f"Hệ số hiện tại của '{student['name']}' là x{student['multiplier']}.")

    print(f"Điểm thực nhận: {reward}")

    print(f"Đã cộng {reward} điểm vào tài khoản!")

def validate_menu():
    while True:
        try:
            choice = int(input("Chọn chức năng (1-6): "))

            if 1 <= choice <= 6:
                return choice

            print("Vui lòng nhập từ 1 đến 6!")

        except ValueError:
            print("Vui lòng nhập từ 1 đến 6!")

def main():
    while True:

        print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
        print("1. Hiển thị sao kê điểm số")
        print("2. Đổi điểm lấy phần thưởng")
        print("3. Phúc khảo bài thi (Hoàn điểm)")
        print("4. Kích hoạt (Hệ số nhân điểm)")
        print("5. Chấm bài (thêm điểm)")
        print("6. Thoát chương trình")
        print("=====================================================")

        choice = validate_menu()

        match choice:

            case 1:
                display_statements(student_records)

            case 2:
                redeem_rewards(student_records)

            case 3:
                appeal_score(student_records)

            case 4:
                activate_multiplier(student_records)

            case 5:
                grade_assignment(student_records)

            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break

if __name__ == "__main__":
    main()
