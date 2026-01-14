"""
Schemi Pydantic per Prenotazione
(come fa vedere i dati all'esterno)
"""
from pydantic import BaseModel, field_validator
from datetime import datetime


class PrenotazioneBase(BaseModel):
    user_id: int
    libro_id: int
    data_inizio: datetime
    data_fine: datetime


class PrenotazioneCreate(PrenotazioneBase):
    @field_validator('data_fine')
    @classmethod
    def validate_date_range(cls, v, info):
        if 'data_inizio' in info.data and v <= info.data['data_inizio']:
            raise ValueError('La data di fine deve essere successiva alla data di inizio')
        return v


class PrenotazioneResponse(PrenotazioneBase):
    id: int
    stato: str
    created_at: datetime

    class Config:
        from_attributes = True
