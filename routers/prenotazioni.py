"""
Router per gli endpoint delle prenotazioni
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from services.prenotazione_service import PrenotazioneService
from schemas.prenotazione_schemas import PrenotazioneCreate, PrenotazioneResponse

router = APIRouter(prefix="/prenotazioni", tags=["prenotazioni"])


@router.get("/", response_model=List[PrenotazioneResponse])
def get_prenotazioni(db: Session = Depends(get_db)):
    """Ottiene tutte le prenotazioni"""
    return PrenotazioneService.get_all_prenotazioni(db)


@router.get("/{prenotazione_id}", response_model=PrenotazioneResponse)
def get_prenotazione(prenotazione_id: int, db: Session = Depends(get_db)):
    """Ottiene una prenotazione per ID"""
    return PrenotazioneService.get_prenotazione_by_id(db, prenotazione_id)


@router.post("/", response_model=PrenotazioneResponse, status_code=201)
def create_prenotazione(prenotazione_data: PrenotazioneCreate, db: Session = Depends(get_db)):
    """Crea una nuova prenotazione"""
    return PrenotazioneService.create_prenotazione(db, prenotazione_data)


@router.delete("/{prenotazione_id}", status_code=204)
def delete_prenotazione(prenotazione_id: int, db: Session = Depends(get_db)):
    """Elimina una prenotazione"""
    PrenotazioneService.delete_prenotazione(db, prenotazione_id)
    return None
