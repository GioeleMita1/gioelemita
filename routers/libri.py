"""
Router per gli endpoint dei libri
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from services.libro_service import LibroService
from schemas.libro_schemas import LibroCreate, LibroResponse, LibroPresta

router = APIRouter(prefix="/libri", tags=["libri"])


@router.get("/", response_model=List[LibroResponse])
def get_libri(db: Session = Depends(get_db)):
    """Ottiene tutti i libri"""
    return LibroService.get_all_libri(db)


@router.get("/{libro_id}", response_model=LibroResponse)
def get_libro(libro_id: int, db: Session = Depends(get_db)):
    """Ottiene un libro per ID"""
    return LibroService.get_libro_by_id(db, libro_id)


@router.post("/", response_model=LibroResponse, status_code=201)
def create_libro(libro_data: LibroCreate, db: Session = Depends(get_db)):
    """Crea un nuovo libro"""
    return LibroService.create_libro(db, libro_data)
