from pydantic import BaseModel

# Cosa l'utente ci invia (POST)
class OrderCreate(BaseModel):
    product_name: str

# Cosa noi inviamo all'utente (GET/Response)
class OrderResponse(BaseModel):
    product_name : str
    amount : float

    class Config:
        from_attributes = True # Fondamentale: permette di leggere dal modello SQLAlchemy