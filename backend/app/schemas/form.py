from pydantic import BaseModel
from typing import List


class FormFieldCreate(BaseModel):
    label: str
    field_type: str
    required: bool


class FormCreate(BaseModel):
    title: str
    description: str
    fields: List[FormFieldCreate]


class FormFieldResponse(BaseModel):
    id: int
    label: str
    field_type: str
    required: bool

    class Config:
        from_attributes = True



class FormResponse(BaseModel):
    id: int
    title: str
    description: str
    fields: List[FormFieldResponse]

    class Config:
        from_attributes = True