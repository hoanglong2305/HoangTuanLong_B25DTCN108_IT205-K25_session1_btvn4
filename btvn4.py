# Dữ liệu đầu vào: mã bệnh nhân, nhiệt độ cơ thể, tốc độ nhịp tim
# Dữ liệu đầu ra: in ra mã bệnh nhân, kiểu dữ liệu của mã bệnh nhân; nhiệt độ cơ thể, kiểu dữ liệ của mã bệnh nhân; tốc độ nhịp tim, kiểu dữ liệu của tốc độ nhịp tim

# 2 giải pháp ép kiểu dữ liệu
# Cách 1 ép kiểu trung gian: đặt 1 tên biến tạm xong mới ép kiểu dữ liệu
# Cách 2 ép trực tiếp vào input

# Giải pháp hợp lí nhất : ép trực tiếp vào input vì hệ thống bệnh viện cần phải xử lí nhanh, việc ép trực tiếp có thể tiết kiệm tài nguyên cho máy tính

# Triển khai


# thu thập dữ liệu + xử lí ép kiểu
id = input("Vui lòng nhập mã bệnh nhân: ")
temperature = float(input("Vui lòng nhập nhiệt độ: "))
heart_rate = int(input("Vui lòng nhập nhịp tim: "))


# In ra thông tin dữ liệu vừa nhập
print('--- Kết quả chuẩn hóa dữ liệu --- ')
print(f'Mã bệnh nhân: {id}')
print('Nhiệt độ cơ thể: ',temperature)
print('=> Kiểu dữ liệu hệ thống ghi nhận: ',type(temperature))
print(f'Nhịp tim: {heart_rate} nhịp/phút')
print('=> Kiểu dữ liệu hệ thống ghi nhận: ',type(heart_rate))
print('----------------------------------')
print('Thông báo: Kiểu dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!')

