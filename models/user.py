from sqlalchemy import Column, Integer, String
from database import Base


class UserDB(Base):

    __tablename__ = "user"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    username = Column(
        String(50),
        unique=True,
        index=True
    )

    password = Column(
        String(255)
    )

    role = Column(
        String(20),
        default="user"
    )