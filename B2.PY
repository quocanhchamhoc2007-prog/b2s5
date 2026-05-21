# branch_count = int(input("Nhập số lượng chi nhánh: "))
# class_count = int(input("Nhập sô lớp học của môi chi nhánh: "))

# total_students = 0

# for branch in range(1, branch_count + 1):
#     print(f"\nChi nhánh {branch}")

#     for classroom in range(1, class_count + 1):
#         student_count = int(input(f"Nhập sô học viên lớp {classroom}: "))
#         total_students += student_count

#     print(f"Chi nhánh {branch}: {total_students} học viên")

    # code này bị cộng dồn như thế là do code đang khai báo biến tổng bên ngoài nên sau mỗi lần lặp nó k rest lại mà cộng dồn
    # vào bên trong biên 
    # cách khắc phục la khai báo biến bên trong vòng for để mỗi lần lặp thì biến sẽ rest về  0 
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập sô lớp học của môi chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    
    total_students = 0
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập sô học viên lớp {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")