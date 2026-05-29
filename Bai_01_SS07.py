'''
    Phân tích lỗi:
            - student_name.strip() không làm thay đổi trực tiếp biến student_name vì 
            kết quả trả về không được gán lại cho biến.
            - student_name.title() không tạo ra "Nguyen Van A" vì sau khi gọi, 
            kết quả không được gán lại cho student_name.
            - student_code.upper() không chuyển thành chữ hoa vì kết quả trả về bị bỏ qua.
            - email.lower() không làm email thành chữ thường vì không gán lại cho biến email. 
            - Muốn các phương thức có hiệu lực: Phải gán lại kết quả cho biến
'''

# Sửa code
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

new_student_name = student_name.strip().title()
new_student_code = student_code.strip().upper()
new_email = email.strip().lower()

print("Họ tên:", new_student_name)
print("Mã học viên:", new_student_code)
print("Email:", new_email)

