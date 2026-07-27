from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.conversation_service import answer_missing_field

router = APIRouter(
    prefix="/conversation",
    tags=["Conversation"]
)


@router.post("/{session_id}")
def continue_conversation(
    session_id: int,
    answer: str,
    db: Session = Depends(get_db)
):
    try:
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