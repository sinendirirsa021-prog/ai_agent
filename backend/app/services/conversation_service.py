from sqlalchemy.orm import Session

from app.repositories import form_session_repository


def answer_missing_field(
    db: Session,
    session_id: int,
    answer: str
):
    # Get the current session
    session = form_session_repository.get_session(
        db,
        session_id
    )

    if not session:
        raise Exception("Session not found")

    # Get missing fields
    missing = list(session.missing_fields or [])

    if len(missing) == 0:
        return {
            "message": "Form already completed.",
            "filled_data": session.filled_data,
            "status": session.status
        }

    # Current field to fill
    current_field = missing.pop(0)

    # Copy filled data
    filled = dict(session.filled_data or {})

    # Save user's answer
    filled[current_field] = answer

    # Update session
    session.filled_data = filled
    session.missing_fields = missing

    # If no more missing fields, complete session
    if len(missing) == 0:
        session.status = "completed"

    # Save to database
    form_session_repository.update_session(
        db,
        session
    )

    # Conversation finished
    if session.status == "completed":
        return {
            "message": "🎉 Your form has been completed successfully.",
            "filled_data": session.filled_data,
            "missing_fields": [],
            "status": session.status
        }

    # Ask next question
    next_field = missing[0]

    return {
        "message": "Thank you!",
        "question": f"What is your {next_field}?",
        "field": next_field,
        "filled_data": session.filled_data,
        "missing_fields": missing,
        "status": session.status
    }