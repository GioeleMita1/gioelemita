# entità user
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from config.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relazione con i libri prestati
    libri = relationship("Libro", back_populates="utente")
    
    # Relazione con le prenotazioni
    prenotazioni = relationship("Prenotazione", back_populates="utente")