"""
Repository per User
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from models.user import User


class UserRepository:
    """Repository per User"""

    @staticmethod
    def get_all(db: Session) -> List[User]:
        """Ottiene tutti gli utenti"""
        return db.query(User).all()

    @staticmethod
    def get_by_id(db: Session, user_id: int) -> Optional[User]:
        """Ottiene un utente per ID"""
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def get_by_email(db: Session, email: str) -> Optional[User]:
        """Ottiene un utente per email"""
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def create(db: Session, user_data: dict) -> User:
        """Crea un nuovo utente"""
        user = User(**user_data)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
