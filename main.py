"""
App fast api 
"""
from fastapi import FastAPI
from routers import users, libri, prenotazioni
from config.database import engine, Base

# Crea le tabelle nel database
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Biblioteca")

# Include i router
app.include_router(users.router)
app.include_router(libri.router)
app.include_router(prenotazioni.router)


@app.get("/")
def root():
    """Endpoint root"""
    return {"message": "Benvenuto alla Biblioteca API"}
