students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


def display_menu():
    """Hiển thị menu"""
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi")
    print("4. Đánh giá học lực")
    print("5. Thoát")


def display_students(student_list):
    """Hiển thị danh sách học viên"""
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for i in range(len(student_list)):
        student = student_list[i]
        print(
            f"{i + 1}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Toán: {student['math_score']} | "
            f"Anh: {student['english_score']}"
        )


def validate_score(score_input):
    """Kiểm tra điểm hợp lệ"""
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True
        return False
    except:
        return False


def input_score(subject):
    """Nhập điểm có kiểm tra"""
    while True:
        score = input(f"Nhập điểm {subject}: ")

        if validate_score(score):
            return float(score)

        print("Điểm không hợp lệ, phải là số từ 0 đến 10.")


def find_student_by_id(student_list, student_id):
    """Tìm học viên theo mã"""
    for student in student_list:
        if student["student_id"] == student_id:
            return student
    return None


def add_student(student_list):
    """Thêm học viên"""

    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()

        if find_student_by_id(student_list, student_id):
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name = input("Nhập tên học viên: ").strip().title()

        if name == "":
            print("Tên học viên không được để trống.")
        else:
            break

    math_score = input_score("Toán")
    english_score = input_score("Anh")

    student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }

    student_list.append(student)

    print("Thêm học viên thành công!")


def update_score(student_list):
    """Cập nhật điểm"""

    student_id = input("Nhập mã học viên: ").strip().upper()

    student = find_student_by_id(student_list, student_id)

    if student is None:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    student["math_score"] = input_score("Toán")
    student["english_score"] = input_score("Anh")

    print("Cập nhật điểm thành công!")


def get_rank(average_score):
    """Xếp loại"""

    if average_score >= 8:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def evaluate_students(student_list):
    """Đánh giá học lực"""

    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for student in student_list:
        average = (student["math_score"] + student["english_score"]) / 2

        print(
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"ĐTB: {average:.2f} | "
            f"Xếp loại: {get_rank(average)}"
        )


while True:

    display_menu()

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        display_students(students)

    elif choice == "2":
        add_student(students)

    elif choice == "3":
        update_score(students)

    elif choice == "4":
        evaluate_students(students)

    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")