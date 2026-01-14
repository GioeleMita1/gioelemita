
#Repository per Libro

from sqlalchemy.orm import Session
from typing import List, Optional
from models.libro import Libro


class LibroRepository:

    @staticmethod
    def get_all(db: Session) -> List[Libro]:
        """Ottiene tutti i libri"""
        return db.query(Libro).all()

    @staticmethod
    def get_by_id(db: Session, libro_id: int) -> Optional[Libro]:
        return db.query(Libro).filter(Libro.id == libro_id).first()

    @staticmethod
    def get_by_isbn(db: Session, isbn: str) -> Optional[Libro]:
        """Ottiene un libro per codice di isbn"""
        #codice che identifica il libro (spiegato in azienda l'altro giorno)
        return db.query(Libro).filter(Libro.isbn == isbn).first()

    @staticmethod
    def create(db: Session, libro_data: dict) -> Libro:
        libro = Libro(**libro_data)
        db.add(libro)
        db.commit()
        db.refresh(libro)
        return libro

    @staticmethod
    def update(db: Session, libro: Libro) -> Libro:
        db.commit()
        db.refresh(libro)
        return libro
