# (1) Phân Tích Lỗi (Code Review)
# Nguyên nhân cốt lõi khiến đoạn code legacy không chạy đúng yêu cầu nằm ở đặc tính Immutability (Tính bất biến) của kiểu dữ liệu chuỗi trong Python.

# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# Trong Python, chuỗi ký tự là một đối tượng không thể sửa đổi sau khi đã tạo ra. Khi bạn gọi student_name.strip(), Python sẽ tạo ra một vùng ô nhớ mới, xử lý cắt bỏ khoảng trắng và trả về chuỗi mới đó, chứ hoàn toàn không tác động hay chỉnh sửa gì vào giá trị đang lưu trong biến student_name. Do bạn bỏ lửng kết quả trả về, chuỗi mới bị biến mất ngay sau đó.

# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A"?
# Tương tự như trên, phương thức .title() chỉ sinh ra một chuỗi mới đã được định dạng viết hoa chữ cái đầu. Hơn nữa, vì lệnh student_name.strip() ở dòng trước không được lưu lại, nên chuỗi gốc khi đi vào hàm .title() vẫn còn nguyên khoảng trắng ở hai đầu.

# Vì sao student_code.upper() không chuyển thành chữ hoa và email.lower() không chuyển thành chữ thường?
# Cả hai phương thức này đều hoạt động theo cơ chế trả về một giá trị mới (Return a new value). Việc chỉ viết student_code.upper() hay email.lower() một cách độc lập mà không bắt lấy giá trị trả về của chúng khiến kết quả tính toán bị giải phóng khỏi bộ nhớ ngay lập tức. Biến gốc vẫn trỏ về giá trị thô ban đầu.

student_name = 'nguYEn vAn a'
student_code = 'rk-001-python'
email = 'student01@gmail.com'

student_name = student_name.strip().title()

student_code = student_code.strip().upper()
email = email.strip().lower()

print ("Họ và tên :",student_name)
print ("Mã học viên :",student_code)
print ("Email :",email)
