from sqlalchemy.orm import Session

from app.models.form import Form, FormField


def create_form(
    db: Session,
    title: str,
    description: str,
    fields: list
):
    form = Form(
        title=title,
        description=description
    )

    db.add(form)
    db.flush()

    for field in fields:

        # Support both Pydantic objects and dictionaries
        if hasattr(field, "label"):
            label = field.label
            field_type = field.field_type
            required = field.required
        else:
            label = field["label"]
            field_type = field["field_type"]
            required = field.get("required", False)

        form_field = FormField(
            label=label,
            field_type=field_type,
            required=required,
            form_id=form.id
        )

        db.add(form_field)

    db.commit()
    db.refresh(form)

    return form


def get_forms(db: Session):
    return db.query(Form).all()


def get_form_by_id(
    db: Session,
    form_id: int
):
    return (
        db.query(Form)
        .filter(Form.id == form_id)
        .first()
    )


def delete_form(
    db: Session,
    form: Form
):
    db.delete(form)
    db.commit()