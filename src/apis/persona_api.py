from fastapi import APIRouter, HTTPException
from ..services.Personas_services import PersonaService
from ..schemas.persona import Persona
from fastapi import APIRouter, status

router = APIRouter(prefix="/persona", tags=["APIS DE PERSONA"])

@router.get("/personas")
def obtenerPersonas():
    return PersonaService.obtenerPersonas()
@router.get("/persona/{id}")
def obtenerPersona(id: int):
    result = PersonaService.obtenerPersona(id)
    if result is None:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    return result
@router.post("/CrearPersona", status_code=status.HTTP_201_CREATED)
def crearPersona(persona: Persona):
    return PersonaService.crearPersona(persona) 
@router.put("/ActualizarPersona/{id}")
def actualizarPersona(id: int, persona_actualizada: Persona):
    result = PersonaService.actualizarPersona(id, persona_actualizada)
    if result is None:
        raise HTTPException(status_code=404, detail="Persona no encontrada para actualizar")
    return result
@router.delete("/EliminarPersona/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminarPersona(id: int):
    success = PersonaService.eliminarPersona(id)
    if not success:
        raise HTTPException(status_code=404, detail="Persona no encontrada para eliminar")
    return