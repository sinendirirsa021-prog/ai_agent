from sqlalchemy import create_engine

from app.core.database import Base, engine

from app.models.user import User
from app.models.form import Form, FormField


def create_tables():

    print("\nModels SQLAlchemy knows:")
    for table in Base.metadata.tables:
        print("-", table)

    print("\nCreating tables...\n")

    Base.metadata.create_all(
        bind=engine
    )


if __name__ == "__main__":
    create_tables()
    print("\nDatabase tables created successfully!")