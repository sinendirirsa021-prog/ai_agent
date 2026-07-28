from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.conversation_service import answer_missing_field
from app.core.security import get_current_user
from app.models.user import User
from app.repositories.form_session_repository import get_session

router = APIRouter(
    prefix="/conversation",
    tags=["Conversation"]
)


@router.post("/{session_id}")
def continue_conversation(
    session_id: int,
    answer: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        session = get_session(db, session_id)
        if not session or session.user_id != current_user.id:
            raise HTTPException(status_code=404, detail="Session not found")
        return answer_missing_field(
            db,
            session_id,
            answer
        )

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
