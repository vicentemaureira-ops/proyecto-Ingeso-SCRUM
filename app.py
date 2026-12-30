"""Punto de entrada de la aplicación web de control de acceso."""

######################################################################
#############################  LIBRERIAS  ############################
######################################################################

import streamlit as st

from src.backend.controlador import PersonaController, RegistroController
from src.backend.modelo import PersonaRepositorio, AsistenciaRepositorio
from src.simuladorCredencial import LectorSimulado  #Simulación de lector
from src.lectorArduino import LectorArduino         #Lector físico real
from src.frontend.vista import EstadoMenu, VistaPersonas, VistaPrincipal, VistaRegistros




@st.cache_resource
def obtener_lector():
    return LectorArduino("COM5")    #Verificar el puerto al que está conectado Arduino.

def main() -> None:
    """Inicializa el estado de sesión y renderiza la vista principal."""
    if "estado_menu" not in st.session_state:
        st.session_state["estado_menu"] = EstadoMenu()

    #################################################################################
    #lector = LectorSimulado(None)  #Escribir un str para probar lectura de ID. Usar None para probar los 10 segundos de timeout.
    #Cuando se tenga el sensor físico listo se debe comentar la línea de arriba y descomentar la de abajo.
    lector = obtener_lector()
    #################################################################################

    repo_personas = PersonaRepositorio()
    repo_asistencia = AsistenciaRepositorio()

    controlador = PersonaController(repo_personas, lector, repo_asistencia)
    vista_personas = VistaPersonas(controlador)
    vista_registros = VistaRegistros(RegistroController(repo_asistencia))

    vista = VistaPrincipal(
        st.session_state["estado_menu"],
        vista_personas,
        controlador,
        vista_registros,


    )
    vista.renderizar()


if __name__ == "__main__":
    main()