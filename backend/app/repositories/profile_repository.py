from sqlalchemy.orm import Session

from app.models.profile import Profile



def get_profile_by_user(
    db: Session,
    user_id: int
):

    return (
        db.query(Profile)
        .filter(Profile.user_id == user_id)
        .first()
    )