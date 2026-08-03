CREATE DATABASE IF NOT EXISTS ontap;
USE ontap;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    sdt VARCHAR(20) NOT NULL UNIQUE
);

-- Thêm dữ liệu mẫu
INSERT INTO students (name, email, password, sdt) 
VALUES ('Nguyen Van A', 'a@gmail.com', 'hashed_pass', '0901234567');