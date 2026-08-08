CREATE DATABASE IF NOT EXISTS student_db DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE student_db;

CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_code VARCHAR(20) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    age INT NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);

INSERT INTO students (student_code, full_name, email, age, is_active) VALUES 
('B20DCCN001', 'Nguyễn Văn A', 'nva@gmail.com', 20, TRUE),
('B20DCCN002', 'Trần Thị B', 'ttb@gmail.com', 21, TRUE),
('B20DCCN003', 'Lê Văn C', 'lvc@gmail.com', 22, FALSE),
('B20DCCN004', 'Phạm Thị D', 'ptd@gmail.com', 20, TRUE),
('B20DCCN005', 'Hoàng Văn E', 'hve@gmail.com', 23, TRUE);