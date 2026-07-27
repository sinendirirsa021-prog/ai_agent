from sqlalchemy.orm import Session

from app.repositories import form_repository


def create_new_form(
    db: Session,
    title: str,
    description: str,
    fields: list
):
    if not title:
        raise Exception("Form title is required")

    return form_repository.create_form(
        db=db,
        title=title,
        description=description,
        fields=fields
    )


def create_ai_form(
    db: Session,
    form_data: dict
):
    if "title" not in form_data:
        raise Exception("AI generated form has no title")

    if "fields" not in form_data:
        raise Exception("AI generated form has no fields")

    return create_new_form(
        db=db,
        title=form_data["title"],
        description=form_data.get("description", ""),
        fields=form_data["fields"]
    )


def get_all_forms(db: Session):
    return form_repository.get_forms(db)


def get_single_form(
    db: Session,
    form_id: int
):
    form = form_repository.get_form_by_id(
        db,
        form_id
    )

    if not form:
        raise Exception("Form not found")

    return form


def remove_form(
    db: Session,
    form_id: int
):
    form = form_repository.get_form_by_id(
        db,
        form_id
    )

    if not form:
        raise Exception("Form not found")

    form_repository.delete_form(
        db,
        form
    )

    return {
        "message": "Form deleted successfully"
    }