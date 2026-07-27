from sqlalchemy.orm import Session

from app.models.user import User


def get_users(db: Session):
    """
    Return all users.
    """
    return db.query(User).all()


def get_user_by_email(db: Session, email: str):
    """
    Find a user using their email address.
    """
    return db.query(User).filter(User.email == email).first()


def create_user(
    db: Session,
    email: str,
    hashed_password: str
):
    """
    Create and save a new user.
    """

    user = User(
        email=email,
        hashed_password=hashed_password
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user