""" 
A. Các hàm phụ trợ (Helper Functions)
Hàm find_student_by_id
Tham số nhận vào (Input): student_list (Kiểu danh sách - List) và student_id (Kiểu chuỗi - String).
Dữ liệu trả về (Output): Trả về số nguyên i đại diện cho vị trí (Index) của học viên trong danh sách nếu tìm thấy. Trả về -1 nếu không tìm thấy.

Hàm validate_score
Tham số nhận vào (Input): score_input (Kiểu chuỗi - String, là dữ liệu thô nhập từ bàn phím).
Dữ liệu trả về (Output): Trả về số thực score (Kiểu Float) từ 0 đến 10 nếu chuỗi nhập vào là số hợp lệ. Trả về giá trị đặc biệt None nếu chuỗi chứa ký tự chữ, số âm hoặc số lớn hơn 10.

Hàm get_rank
Tham số nhận vào (Input): average_score (Kiểu số thực - Float).
Dữ liệu trả về (Output): Trả về một chuỗi chữ (Kiểu String) là kết quả xếp loại học lực ("Giỏi", "Khá", "Trung bình", "Yếu").

B. Các hàm nghiệp vụ chính
Hàm display_menu
Input: Không có.
Output: Không trả về dữ liệu (Chỉ in giao diện menu ra màn hình).

Hàm display_students
Input: student_list (List).
Output: Không trả về dữ liệu (In ra danh sách học viên hoặc thông báo danh sách trống).

Hàm add_student
Input: student_list (List).
Output: Không trả về dữ liệu bằng lệnh return, nhưng hàm này trực tiếp thêm (Append) một phần tử dictionary mới vào student_list sau khi đã gọi hàm find_student_by_id để kiểm tra trùng và validate_score để kiểm tra điểm.

Hàm update_score
Input: student_list (List).
Output: Không trả về dữ liệu, trực tiếp thay đổi giá trị điểm Toán và điểm Anh của học viên bên trong student_list dựa trên vị trí tìm được từ hàm find_student_by_id.

Hàm evaluate_students
Input: student_list (List).
Output: Không trả về dữ liệu (Thực hiện vòng lặp tính điểm trung bình, gọi hàm get_rank rồi in kết quả xếp loại).

Hàm main
Input: Không có.
Output: Không có (Chứa vòng lặp while chính để giữ chương trình chạy liên tục và điều hướng lựa chọn 1-5 từ người dùng).
"""

""" 
Bẫy 1 — Trùng mã học viên
Giải pháp: Trong hàm add_student, ngay sau khi người dùng nhập mã học viên, chúng ta truyền mã đó vào hàm find_student_by_id(student_list, student_id).

Bẫy 2 — Nhập điểm không hợp lệ (Chữ, số âm, số > 10)
Giải pháp: Viết một logic kiểm tra chuỗi số cơ bản trong hàm validate_score(score_input) bằng công cụ kiểm tra chuỗi đơn giản: .replace(".", "", 1).isdigit().

Bẫy 3 — Nhập sai lựa chọn menu
Giải pháp: Tại hàm main(), cấu trúc điều hướng được xây dựng hoàn toàn bằng các nhánh if - elif - else.

Bẫy 4 — Tên học viên rỗng hoặc toàn khoảng trắng
Giải pháp: Khi người dùng nhập tên, ta sử dụng phương thức .strip() để cắt bỏ toàn bộ khoảng trắng thừa ở hai đầu.
"""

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

def find_student_by_id(student_list, student_id):
    for i in range(len(student_list)):
        if student_list[i]["student_id"] == student_id:
            return i
    return -1

def validate_score(score_input):
    if score_input.replace(".", "", 1).isdigit():
        score = float(score_input)
        if score >= 0 and score <= 10:
            return score
    return None

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    print("====================================================")

def display_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return
    
    stt = 1
    for student in student_list:
        print(str(stt) + ". Mã: " + student["student_id"] + " | Tên: " + student["name"] + " | Toán: " + str(student["math_score"]) + " | Anh: " + str(student["english_score"]))
        stt = stt + 1

def add_student(student_list):
    print("\n--- THÊM HỌC VIÊN MỚI ---")
    
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if student_id == "":
            print("Mã học viên không được để trống!")
            continue
        
        if find_student_by_id(student_list, student_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name = input("Nhập tên học viên: ").strip()
        if name == "":
            print("Tên học viên không được để trống!")
        else:
            name = name.title()
            break

    while True:
        math_input = input("Nhập điểm Toán: ").strip()
        math_score = validate_score(math_input)
        if math_score != None:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    while True:
        english_input = input("Nhập điểm Tiếng Anh: ").strip()
        english_score = validate_score(english_input)
        if english_score != None:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print("Thêm học viên thành công!")

def update_score(student_list):
    print("\n--- CẬP NHẬT ĐIỂM THI ---")
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    
    index = find_student_by_id(student_list, student_id)
    if index == -1:
        print("Không tìm thấy học viên mang mã " + student_id + "!")
        return

    student = student_list[index]
    print("Tìm thấy học viên: " + student["name"])
    
    while True:
        math_input = input("Nhập điểm Toán mới: ").strip()
        math_score = validate_score(math_input)
        if math_score != None:
            student["math_score"] = math_score
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    while True:
        english_input = input("Nhập điểm Tiếng Anh mới: ").strip()
        english_score = validate_score(english_input)
        if english_score != None:
            student["english_score"] = english_score
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    print("Cập nhật điểm thi thành công!")

def evaluate_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên trống, không thể đánh giá.")
        return

    print("\n--- BẢNG ĐÁNH GIÁ HỌC LỰC ---")
    for student in student_list:
        avg_score = (student["math_score"] + student["english_score"]) / 2
        rank = get_rank(avg_score)
        print("Mã: " + student["student_id"] + " | Tên: " + student["name"] + " | ĐTB: " + str(avg_score) + " | Xếp loại: " + rank)

def main():
    while True:
        display_menu()
        choice = input("Mời bạn chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            update_score(students)
        elif choice == "4":
            evaluate_students(students)
        elif choice == "5":
            print("\nCảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

if __name__ == "__main__":
    main()