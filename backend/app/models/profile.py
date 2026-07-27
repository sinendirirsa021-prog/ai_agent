from sqlalchemy import Column, Integer, String, JSON

from app.core.database import Base


class Profile(Base):

    __tablename__ = "profiles"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    user_id = Column(
        Integer,
        nullable=False
    )


    name = Column(
        String,
        nullable=True
    )


    email = Column(
        String,
        nullable=True
    )


    phone = Column(
        String,
        nullable=True
    )


    location = Column(
        String,
        nullable=True
    )


    data = Column(
        JSON,
        nullable=True
    )