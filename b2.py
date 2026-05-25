# 1
# transaction.strip() ko làm thay đổi trực tiếp chuỗi vì chuỗi trong python ko thể thay đổi đc, strip() tạo chuỗi mới.
# chuỗi giao dịch được phân tách bằng ký tự |.=
# transaction.split("-") sai vì - ko phải dấu phân tách chính của dữ liệu
# sau khi tách sai delimiter, dữ liệu trong parts bị lệch và ko lấy đúng các dữ liệu (tên, mã khóa học, số tiền, trạng thái)
# cần sd .strip() từng phần sau split() để xóa khoảng trắng thừa ở đầu và cuối từng dữ liệu
# cần chuyển amount sang số bằng int() để định dạng tiền bằng dấu phẩy

# 2
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
transaction = transaction.strip()
# dùng delimiter để phân tách chuỗi 
parts = transaction.split("|")

student_name = parts[0]
student_name = student_name.strip()
student_name = student_name.title()
course_code = parts[1]
course_code = course_code.strip()
amount = parts[2]
amount = amount.strip()
amount = int(amount)
status = parts[3]
status = status.strip()
status = status.upper()

print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {amount:,} VND")
print(f"Trạng thái: {status}")