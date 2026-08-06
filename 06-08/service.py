from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from models import Student
from schemas import StudentUpdate

def update_student(db: Session, student_id: int, student_data: StudentUpdate):
    try:
        # Kiểm tra tồn tại
        db_student = db.query(Student).filter(Student.id == student_id).first()
        if not db_student:
            return None, "Không tìm thấy sinh viên"

        update_dict = student_data.model_dump(exclude_unset=True)

        # Chặn trùng mã sinh viên
        if "student_code" in update_dict:
            existing_code = db.query(Student).filter(
                Student.student_code == update_dict["student_code"], 
                Student.id != student_id
            ).first()
            if existing_code:
                return None, "Mã sinh viên đã tồn tại"

        # Chặn trùng email
        if "email" in update_dict:
            existing_email = db.query(Student).filter(
                Student.email == update_dict["email"], 
                Student.id != student_id
            ).first()
            if existing_email:
                return None, "Email đã tồn tại"

        # Cập nhật thông tin
        for key, value in update_dict.items():
            setattr(db_student, key, value)
            
        db.commit()
        db.refresh(db_student)
        return db_student, None
        
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Lỗi cơ sở dữ liệu: {str(e)}")


def delete_student(db: Session, student_id: int):
    try:
        # Kiểm tra tồn tại
        db_student = db.query(Student).filter(Student.id == student_id).first()
        if not db_student:
            return False

        # Thực hiện xóa
        db.delete(db_student)
        db.commit()
        return True
        
    except SQLAlchemyError as e:
        db.rollback()
        raise Exception(f"Lỗi cơ sở dữ liệu: {str(e)}")