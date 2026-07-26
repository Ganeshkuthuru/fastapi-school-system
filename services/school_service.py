from sqlalchemy.orm import Session
from models.school import SchoolDB
from schemas.school import SchoolCreate, SchoolUpdate


# 查询全部
def get_school_list(
        db,
        page,
        size
):

    return db.query(
        SchoolDB
    ).offset(
        (page-1)*size
    ).limit(
        size
    ).all()


# 新增
def create_school(
        db:Session,
        school:SchoolCreate
):
    data = SchoolDB(
        name=school.name,
        city=school.city,
        student_count=school.student_count
    )

    db.add(data)
    db.commit()
    db.refresh(data)
    return data


# 删除
def delete_school(
        db,
        school_id
):

    school = db.query(
        SchoolDB
    ).filter(
        SchoolDB.id == school_id
    ).first()

    if not school:
        return False

    db.delete(school)
    db.commit()

    return True


def get_school_by_id(db: Session, school_id: int):
    return db.query(SchoolDB).filter(
        SchoolDB.id == school_id
    ).first()


def update_school(
    db: Session,
    school_id: int,
    school: SchoolUpdate
):
    data = db.query(SchoolDB).filter(
        SchoolDB.id == school_id
    ).first()

    if not data:
        return None

    data.name = school.name
    data.city = school.city
    data.student_count = school.student_count

    db.commit()
    db.refresh(data)

    return data