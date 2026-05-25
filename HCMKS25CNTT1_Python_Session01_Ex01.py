print('-- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --');
name_patinent = input ('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bệnh: ');


print('-- PHIẾU KHÁM BỆNH ---');
print('Tên bệnh nhân:', symptom);
print('Tuổi:',name_patinent);
print('Triệu chứng:', age);


# Nguyên nhân chính:

# Lập trình viên gán sai biến khi hiển thị thông tin.
# Không kiểm tra đối chiếu dữ liệu đầu vào và đầu ra.
# Tên biến chưa được sử dụng nhất quán.


# Viết lại mã nguồn chuẩn 
print('-- PHIẾU KHÁM BỆNH ---');
print('Tên bệnh nhân:', name_patinent);
print('Tuổi:',age);
print('Triệu chứng:', symptom);