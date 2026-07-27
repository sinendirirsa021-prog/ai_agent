from sqlalchemy.orm import Session

from app.repositories import profile_repository
from app.repositories import form_repository
from app.repositories import form_session_repository

from app.services.fill_service import fill_form


def fill_user_form(
    db: Session,
    user_id: int,
    form_id: int
):
    profile = profile_repository.get_profile_by_user(
        db,
        user_id
    )

    if not profile:
        raise Exception("Profile not found")

    form = form_repository.get_form_by_id(
        db,
        form_id
    )

    if not form:
        raise Exception("Form not found")

    profile_data = {
        "name": profile.name,
        "email": profile.email,
        "phone": profile.phone,
        "location": profile.location,
        "data": profile.data
    }

    form_data = {
        "title": form.title,
        "fields": [
            {
                "label": field.label,
                "field_type": field.field_type,
                "required": field.required
            }
            for field in form.fields
        ]
    }

    result = fill_form(
        profile_data,
        form_data
    )

    session = form_session_repository.create_session(
        db=db,
        user_id=user_id,
        form_id=form_id,
        filled_data=result["filled_fields"],
        missing_fields=result["missing_fields"]
    )

    if result["missing_fields"]:
      return {
        "session_id": session.id,
        "filled_fields": result["filled_fields"],
        "question": f"What is your {result['missing_fields'][0]}?",
        "field": result["missing_fields"][0],
        "status": session.status
    }

    return {
    "session_id": session.id,
    "filled_fields": result["filled_fields"],
    "status": "completed"
}