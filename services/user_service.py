"""
Service per User
"""
from sqlalchemy.orm import Session
from typing import List
from fastapi import HTTPException
from repositories.user_repository import UserRepository
from schemas.user_schemas import UserCreate
from models.user import User


class UserService:
    """Service per User"""

    @staticmethod
    def get_all_users(db: Session) -> List[User]:
        """Ottiene tutti gli utenti"""
        return UserRepository.get_all(db)

    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> User:
        """Ottiene un utente per ID"""
        user = UserRepository.get_by_id(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Utente non trovato")
        return user

    @staticmethod
    def create_user(db: Session, user_data: UserCreate) -> User:
        """Crea un nuovo utente"""
        # Verifica se l'email esiste già
        existing_user = UserRepository.get_by_email(db, user_data.email)
        if existing_user:
            raise HTTPException(status_code=400, detail="Email già esistente")
        
        return UserRepository.create(db, user_data.model_dump())
