from sqlalchemy.orm import Session

from app.models.form_session import FormSession


def create_session(
    db: Session,
    user_id: int,
    form_id: int,
    filled_data: dict,
    missing_fields: list
):
    session = FormSession(
        user_id=user_id,
        form_id=form_id,
        filled_data=filled_data,
        missing_fields=missing_fields,
        status="pending"
    )

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


def get_session(
    db: Session,
    session_id: int
):
    return (
        db.query(FormSession)
        .filter(FormSession.id == session_id)
        .first()
    )


def update_session(
    db: Session,
    session: FormSession
):
    db.add(session)
    db.commit()
    db.refresh(session)

    return session