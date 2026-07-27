from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class Form(Base):
    __tablename__ = "forms"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    description = Column(String)

    fields = relationship(
        "FormField",
        back_populates="form",
        cascade="all, delete-orphan"
    )

    sessions = relationship(
        "FormSession",
        back_populates="form"
    )


class FormField(Base):
    __tablename__ = "form_fields"

    id = Column(Integer, primary_key=True, index=True)

    label = Column(String, nullable=False)

    field_type = Column(String, nullable=False)

    required = Column(Boolean, default=False)

    form_id = Column(
        Integer,
        ForeignKey("forms.id")
    )

    form = relationship(
        "Form",
        back_populates="fields"
    )