######################################################################
#############################  LIBRERIAS  ############################
######################################################################

from src.backend.modelo import Persona


######################################################################
###############################  CLASES  #############################
######################################################################

"""
Función: Aplica las reglas para agregar credenciales y conecta la vista con el modelo.
"""
class PersonaController:
    SEGUNDOS_ESPERA = 10    #Segundos

    """
    Atributo 1: Un objeto PersonaRepositorio para trabajar con los datos de una persona (Agregación).
    Atributo 2: Un método para leer una id.
    """
    def __init__(self, repositorio, lector):
        self._repositorio = repositorio
        self._lector = lector

    """
    Método 1: Espera a leer una credencial.
    Salida: None si no se lee ninguna credencial, un string si se lee e identifica una.
    """
    def esperar_credencial(self) -> str | None:
        return self._lector.leer_id(self.SEGUNDOS_ESPERA)

    """
    Método 2: Verifica si una nueva credencial ya estaba registrada o no.
    Entrada: La ID de una credencial
    Salida: True si la credencial ya estaba registrada, False si no.
    """
    def esta_registrada(self, id_credencial: str) -> bool:
        return self._repositorio.buscar_por_id(id_credencial) is not None

    """
    Método 3: Sirve para registrar a una nueva persona solo si es que cumple con las reglas (ID no repetida y campos no vacios)
    Entrada 1: ID recibida de la credencial.
    Entrada 2: Nombre de la persona a agregar
    Entrada 3: Cargo de la persona a agregar
    Entrada 4: Correo usach de la persona a agregar
    Salida: True si la persona fue registrada con éxito, False si ya estaba registrada o faltan datos.
    """
    def agregar_persona(self, id_credencial: str, nombre: str, cargo: str, correo: str) -> bool:
        persona = Persona(id_credencial, nombre, cargo, correo)
        if not persona.es_valida() or self.esta_registrada(id_credencial):
            return False
        self._repositorio.guardar(persona)
        return True
