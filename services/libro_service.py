#service del libro 
from sqlalchemy.orm import Session
from typing import List
from fastapi import HTTPException
from repositories.libro_repository import LibroRepository
from repositories.user_repository import UserRepository
from schemas.libro_schemas import LibroCreate
from models.libro import Libro


class LibroService:
    @staticmethod
    def get_all_libri(db: Session) -> List[Libro]:
        """Ottiene tutti i libri"""
        return LibroRepository.get_all(db)

    @staticmethod
    def get_libro_by_id(db: Session, libro_id: int) -> Libro:
        libro = LibroRepository.get_by_id(db, libro_id)
        if not libro:
            raise HTTPException(status_code=404, detail="Libro non trovato")
        return libro

    @staticmethod
    def create_libro(db: Session, libro_data: LibroCreate) -> Libro:
        """Crea un nuovo libro"""
        # Verifica se l'ISBN esiste già
        existing_libro = LibroRepository.get_by_isbn(db, libro_data.isbn)
        if existing_libro:
            raise HTTPException(status_code=400, detail="ISBN già esistente")
        
        return LibroRepository.create(db, libro_data.model_dump())
