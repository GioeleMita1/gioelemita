# service per prenotazione
from sqlalchemy.orm import Session
from typing import List
from fastapi import HTTPException
from repositories.prenotazione_repository import PrenotazioneRepository
from repositories.libro_repository import LibroRepository
from repositories.user_repository import UserRepository
from schemas.prenotazione_schemas import PrenotazioneCreate
from models.prenotazione import Prenotazione


class PrenotazioneService:

    @staticmethod
    def get_all_prenotazioni(db: Session) -> List[Prenotazione]:
        return PrenotazioneRepository.get_all(db)

    @staticmethod
    def get_prenotazione_by_id(db: Session, prenotazione_id: int) -> Prenotazione:
        prenotazione = PrenotazioneRepository.get_by_id(db, prenotazione_id)
        if not prenotazione:
            raise HTTPException(status_code=404, detail="Prenotazione non trovata")
        return prenotazione

    @staticmethod
    def create_prenotazione(db: Session, prenotazione_data: PrenotazioneCreate) -> Prenotazione:
        if not UserRepository.get_by_id(db, prenotazione_data.user_id):
            raise HTTPException(status_code=404, detail="Utente non trovato")
        
        if not LibroRepository.get_by_id(db, prenotazione_data.libro_id):
            raise HTTPException(status_code=404, detail="Libro non trovato")
        
        if not PrenotazioneRepository.check_libro_disponibile(
            db, prenotazione_data.libro_id, 
            prenotazione_data.data_inizio, prenotazione_data.data_fine
        ):
            raise HTTPException(status_code=400, detail="Libro già prenotato per questo periodo")
        
        return PrenotazioneRepository.create(db, prenotazione_data.model_dump())

    @staticmethod
    def delete_prenotazione(db: Session, prenotazione_id: int) -> None:
        prenotazione = PrenotazioneRepository.get_by_id(db, prenotazione_id)
        if not prenotazione:
            raise HTTPException(status_code=404, detail="Prenotazione non trovata")
        PrenotazioneRepository.delete(db, prenotazione)
