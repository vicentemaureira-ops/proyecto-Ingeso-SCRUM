######################################################################
#############################  LIBRERIAS  ############################
######################################################################

import time
import serial


######################################################################
##############################  CLASES  ##############################
######################################################################

class LectorArduino:
    def __init__(self, puerto, baudios=115200):
        self.puerto = puerto
        self.baudios = baudios
        self.conexion = None
        self._conectar()

    def _conectar(self):
        try:
            self.conexion = serial.Serial(self.puerto, self.baudios, timeout=1)
            time.sleep(2)  # Tiempo para que el Arduino termine de reiniciarse
            self.conexion.reset_input_buffer()
        except serial.SerialException as error:
            print("Error al conectar con el Arduino:", error)
            self.conexion = None

    def _limpiar_id(self, linea):
        texto = linea.decode("utf-8", errors="ignore").strip()
        if texto == "":
            return None
        return texto.replace("0x", "").replace("0X", "").replace(" ", "")

    # Usado en "Agregar credencial" (espera hasta 'segundos')
    def leer_id(self, segundos):
        if self.conexion is None:
            return None

        self.conexion.reset_input_buffer()
        self.conexion.timeout = segundos
        linea = self.conexion.readline()
        return self._limpiar_id(linea)

    # Usado para registrar asistencia en segundo plano (no bloquea la pantalla)
    def leer_si_hay(self):
        if self.conexion is None:
            return None

        # in_waiting dice si hay datos esperando en el cable USB
        if self.conexion.in_waiting == 0:
            return None

        self.conexion.timeout = 1
        linea = self.conexion.readline()
        return self._limpiar_id(linea)