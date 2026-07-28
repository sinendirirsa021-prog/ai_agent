from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.services.ai_service import generate_form

from app.services.form_service import create_ai_form
from app.core.security import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)


@router.post("/generate-form")
def generate(
    prompt: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Generate form from Gemini
    form_data = generate_form(prompt)


    # Save generated form into database
    saved_form = create_ai_form(
        db=db,
        form_data=form_data
    )


    return {

        "message": "AI form created successfully",

        "form": {

            "id": saved_form.id,

            "title": saved_form.title,

            "description": saved_form.description,

            "fields": [

                {
                    "label": field.label,
                    "field_type": field.field_type,
                    "required": field.required
                }

                for field in saved_form.fields

            ]

        }

    }
