# Ý tưởng giải thuật
Đọc toàn bộ dữ liệu từ file input.txt.
Sử dụng split() để tách dữ liệu dựa trên khoảng trắng.
Chuyển đổi các giá trị từ kiểu string sang kiểu int để dễ dàng xử lí cho việc tính toán hơn.
Tạo danh sách a để lưu trữ các số nguyên cần xét.
Cắt danh sách dữ liệu từ vị trí thứ 2 để lấy các số cần xét, sau đó lưu chúng vào danh sách a. 

Khởi tạo Dictionary da_gap = {} để lưu những số đã duyệt cùng vị trí tương ứng.
Sử dụng vòng lặp for để duyệt từng phần tử trong danh sách.
Với mỗi số hiện tại, tính số còn thiếu bằng công thức K - so_hien_tai.
Kiểm tra số còn thiếu có tồn tại trong Dictionary hay không.
Nếu tồn tại, lấy vị trí của hai số và trả về kết quả.
Nếu chưa tồn tại, lưu số hiện tại cùng vị trí vào Dictionary.
Nếu duyệt hết danh sách mà không tìm được cặp số phù hợp, trả về -1

# Độ phức tạp thời gian và bộ nhớ
Về thời gian :e thấy nó sẽ xử lí khá nhanh, bởi vì chương trình chỉ duyệt qua danh sách một lượt.
Bộ nhớ :chương trình lưu danh sách các số và những số đã duyệt. Vì vậy, danh sách càng nhiều số thì bộ nhớ sử dụng càng tăng.