from ..schemas.persona import Persona
personas: list = []

def obtenerPersonas():
    return personas
def obtenerPersona(id: int):
    for p in personas:
        if p.id == id:
            return p
    return None
def crearPersona(persona: Persona):
    personas.append(persona)
    return personas
def actualizarPersona(id: int, persona_actualizada: Persona):
    for index, p in enumerate(personas):
        if p.id == id:
            personas[index] = persona_actualizada
            return persona_actualizada
    return None
def eliminarPersona(id: int):
    for index, p in enumerate(personas):
        if p.id == id:
            del personas[index]
            return True
    return False