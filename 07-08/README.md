# Cấu Trúc Dự Án: Student API (Layered Architecture)

Dự án được thiết kế theo mô hình kiến trúc phân lớp (Layered Architecture / Separation of Concerns). Việc tách biệt này giúp mã nguồn dễ bảo trì, dễ viết test, không bị lặp lại logic và sẵn sàng để mở rộng trong tương lai. 

Dưới đây là chi tiết trách nhiệm của từng module tập trung vào nghiệp vụ quản lý Sinh viên (Student).

---

## Chi tiết các Module

### 1. `database.py` (Cơ Sở Dữ Liệu & Connection)
* **Trách nhiệm:** Điểm duy nhất quản lý việc kết nối với MySQL.
* **Nhiệm vụ cụ thể:**
  * Khởi tạo `engine` kết nối thông qua SQLAlchemy.
  * Tự động tạo database nếu chưa tồn tại.
  * Định nghĩa `get_db()` làm Dependency Injection, giúp cấp phát một session cơ sở dữ liệu mới cho mỗi HTTP Request và tự động đóng lại khi xử lý xong, ngăn ngừa rò rỉ bộ nhớ (memory leak).

### 2. `models.py` (Data Access Layer - Entities)
* **Trách nhiệm:** Định nghĩa cấu trúc vật lý của các bảng trong cơ sở dữ liệu.
* **Nhiệm vụ cụ thể:**
  * Khai báo class `Student` kế thừa từ `Base`.
  * Ánh xạ các thuộc tính của Python thành các cột trong bảng MySQL `students` (`student_code`, `full_name`, `email`, `password`, v.v.).
  * Định nghĩa các index, constraints (ví dụ: `unique=True` cho email hoặc mã sinh viên) ngay tại tầng Database.

### 3. `schemas.py` (Data Transfer Objects & Validation)
* **Trách nhiệm:** Cầu nối trung gian để hứng dữ liệu từ Client gửi lên (Request) và định dạng dữ liệu trả về (Response).
* **Nhiệm vụ cụ thể:**
  * Sử dụng Pydantic để **Validate dữ liệu nghiêm ngặt** trước khi hệ thống kịp xử lý (ví dụ: email phải đúng định dạng, `student_code` từ 3-20 ký tự, `age` không được âm).
  * Chuẩn hóa cấu trúc JSON trả về với `ResponseAPI` để front-end dễ dàng tích hợp.
  * Ẩn các thông tin nhạy cảm: `StudentResponse` sẽ không chứa field `password` để bảo mật dữ liệu trả về.

### 4. `services.py` (Business Logic Layer)
* **Trách nhiệm:** Chứa toàn bộ nghiệp vụ cốt lõi (Core Logic) của Student.
* **Nhiệm vụ cụ thể:**
  * Trực tiếp thực thi các câu lệnh truy vấn SQLAlchemy (CRUD: Tạo, Đọc, Cập nhật, Xóa).
  * Xử lý logic phức tạp như: Xây dựng bộ lọc tìm kiếm linh hoạt (`search_students`), kiểm tra trùng lặp mã sinh viên hoặc email trước khi lưu (`create_student`).
  * **Đặc điểm:** Hoàn toàn tách biệt khỏi HTTP, không biết gì về Request hay Response. Nó chỉ nhận dữ liệu thuần (dict/object) và trả về dữ liệu thuần (Model Entities).

### 5. `routers.py` (Presentation Layer - Controllers)
* **Trách nhiệm:** Lắng nghe và điều hướng các HTTP Requests (GET, POST, PUT, DELETE).
* **Nhiệm vụ cụ thể:**
  * Định nghĩa các Endpoints (`/students`, `/students/search`, `/students/{id}`).
  * Gọi Dependency `get_db` để lấy session.
  * Gọi hàm tương ứng trong `services.py` để xử lý nghiệp vụ.
  * Bắt các exception (nếu có) và bọc dữ liệu trả về cuối cùng vào cấu trúc chung `ResponseAPI` kèm theo status code phù hợp (200 OK, 201 Created).

### 6. `main.py` (Application Entry Point)
* **Trách nhiệm:** Tập tin khởi chạy của toàn bộ ứng dụng FastAPI.
* **Nhiệm vụ cụ thể:**
  * Khởi tạo đối tượng `app = FastAPI()`.
  * Nhúng (include) `student_router` vào ứng dụng chính để kích hoạt các API.
  * Cung cấp một root endpoint (`/`) đơn giản để kiểm tra sức khỏe của server (Health check).