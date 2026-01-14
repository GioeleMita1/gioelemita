# Repository per Prenotazione

from sqlalchemy.orm import Session
from typing import List, Optional
from models.prenotazione import Prenotazione
from datetime import datetime


class PrenotazioneRepository:

    @staticmethod
    def get_all(db: Session) -> List[Prenotazione]:
        return db.query(Prenotazione).all()

    @staticmethod
    def get_by_id(db: Session, prenotazione_id: int) -> Optional[Prenotazione]:
        return db.query(Prenotazione).filter(Prenotazione.id == prenotazione_id).first()

    @staticmethod
    def check_libro_disponibile(db: Session, libro_id: int, data_inizio: datetime, data_fine: datetime) -> bool:
        prenotazioni = db.query(Prenotazione).filter(
            Prenotazione.libro_id == libro_id,
            Prenotazione.stato == "attiva",
            Prenotazione.data_inizio < data_fine,
            Prenotazione.data_fine > data_inizio
        ).all()
        return len(prenotazioni) == 0

    @staticmethod
    def create(db: Session, prenotazione_data: dict) -> Prenotazione:
        prenotazione = Prenotazione(**prenotazione_data)
        db.add(prenotazione)
        db.commit()
        db.refresh(prenotazione)
        return prenotazione

    @staticmethod
    def delete(db: Session, prenotazione: Prenotazione) -> None:
        """Elimina una prenotazione"""
        db.delete(prenotazione)
        db.commit()
