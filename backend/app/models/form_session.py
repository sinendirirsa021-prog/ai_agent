from sqlalchemy import Column, Integer, ForeignKey, JSON, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.mutable import MutableDict, MutableList

from app.core.database import Base


class FormSession(Base):

    __tablename__ = "form_sessions"

    id = Column(Integer, primary_key=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    form_id = Column(
        Integer,
        ForeignKey("forms.id")
    )

    filled_data = Column(
        MutableDict.as_mutable(JSON),
        default=dict
    )

    missing_fields = Column(
        MutableList.as_mutable(JSON),
        default=list
    )

    status = Column(
        String,
        default="pending"
    )

    user = relationship(
        "User",
        back_populates="sessions"
    )

    form = relationship(
        "Form",
        back_populates="sessions"
    )