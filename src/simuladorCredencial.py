######################################################################
#############################  LIBRERIAS  ############################
######################################################################

import time


######################################################################
###############################  CLASES  #############################
######################################################################

"""
Función: Reemplaza el sensor RFID/NFC mientras no se dispone.
"""
class LectorSimulado:
    """Atributo: Simula la información entregada por el Sensor
            Manualmente se agrega un string simulando una lectura de credencial.
            Si se escribe None se simula que no se detectó ninguna credencial.
    """
    def __init__(self, id_credencial: str | None):
        self._id_credencial = id_credencial

    """
    Método 1: Simula una lectura de credencial.
    Entrada 1: Los segundos de espera para recibir una credencial.
    Salida 1: Devuelve una ID si es que se detectó una credencial o None si no se detectó nada después de x segundos.
    """
    def leer_id(self, segundos: int) -> str | None:
        if self._id_credencial is None:
            time.sleep(segundos)
        return self._id_credencial

    def leer_si_hay(self):
        return None
