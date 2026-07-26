from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from database import Base


class SchoolDB(Base):

    __tablename__ = "school"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(50)
    )

    city = Column(
        String(50)
    )

    student_count = Column(
        Integer
    )