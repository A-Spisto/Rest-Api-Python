from pydantic import BaseModel

# Cosa l'utente ci invia (POST)
class UserCreate(BaseModel):
    username: str

# Cosa noi inviamo all'utente (GET/Response)
class UserResponse(BaseModel):
    username: str # NOTA: L'id è volutamente escluso qui

    class Config:
        from_attributes = True # Fondamentale: permette di leggere dal modello SQLAlchemy