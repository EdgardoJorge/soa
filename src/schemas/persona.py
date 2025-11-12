from pydantic import BaseModel

class Persona(BaseModel):
    id: int
    nombre: str
    edad: int