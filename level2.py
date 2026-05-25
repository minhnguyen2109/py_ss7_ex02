"""
    #Code cũ:
        transaction = "  nguynv vAn a | PYTHON-01 | 15000000 | paid  "

        transaction.strip()

        parts = transaction.split("-")

        student_name = parts[0].title()
        course_code = parts[1]
        amount = parts[2]
        status = parts[3].upper()

        print("Học viên:", student_name)
        print("Khóa học:", course_code)
        print("Số tiền:", amount, "VND")
        print("Trạng thái:", status)
        
    Phân tích lỗi:
        + transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu vì strip() trả về chuỗi mới đã xóa khoảng trắng đầu cuối, nhưng không gán lại cho biến transaction => dữ liệu gốc vẫn giữ nguyên
        + Chuỗi giao dịch thực tế được phân tách bằng ký tự dấu " | " 
        + transaction.split("-") là sai vì trong chuỗi " nguynv vAn a | PYTHON-01 | 15000000 | paid " không có dấu - làm delimiter. Kết quả là split("-") trả về list chỉ có một phần tử, không thể tách thành các trường riêng
        + Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch khi truy cập parts[1], parts[2], parts[3] => lỗi IndexError: list index out of range
        + Cần .strip() lại từng phần sau khi split() vì mỗi trường sau khi tách có thể còn khoảng trắng đầu cuối
        + Cần chuyển amount từ chuỗi sang số trước khi định dạng tiền vì để thực hiện các thao tác tính toán hoặc định dạng theo tiền tệ. Làm việc với số giúp tránh lỗi khi xử lý chuỗi có dấu phân cách
"""
#Code đúng:
transaction = "  nguynv vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split(" | ")  

student_name = parts[0].title()     
course_code = parts[1].upper()    
amount_str = parts[2]            
status = parts[3].upper()       

amount = int(amount_str)          

formatted_amount = f"{amount:,}"

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", formatted_amount, "VND")
print("Trạng thái:", status)