# Simple Notes
Ứng dụng quản lý ghi chú đơn giản bằng Django 5.2. Ghi chú được lưu tạm trong session của trình duyệt; ứng dụng không dùng database và không cần deploy lên server.
## Cài đặt và chạy trên máy
Mở terminal tại thư mục có manage.py, sau đó chạy:
# powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install "Django>=5.2,<5.3"
python manage.py runserver

Mở http://127.0.0.1:8000/ trong trình duyệt. 
# Chức năng
- Khởi tạo danh sách với hai ghi chú mẫu.
- Thêm ghi chú khi tiêu đề và nội dung đều được nhập.
- Xóa từng ghi chú bằng nút Delete.
- Lưu tạm dữ liệu theo session trình duyệt; dữ liệu không được lưu lâu dài.
# Cấu trúc chính
- `manage.py`: lệnh quản lý Django.
- `notes/`: view, URL và template của ứng dụng.
- `notes_project/`: cấu hình project Django.
