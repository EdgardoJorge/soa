from ..repositories import persona_repository
from ..schemas.persona import Persona
class PersonaService:
    
    @classmethod
    def obtenerPersonas(cls):
        return persona_repository.obtenerPersonas()
    @classmethod
    def obtenerPersona(cls, id: int):
        return persona_repository.obtenerPersona(id)
    @classmethod
    def crearPersona(cls, persona: Persona):
        return persona_repository.crearPersona(persona)
    @classmethod
    def actualizarPersona(cls, id: int, persona_actualizada: Persona):
        return persona_repository.actualizarPersona(id, persona_actualizada)
    @classmethod
    def eliminarPersona(cls, id: int):
        return persona_repository.eliminarPersona(id) 