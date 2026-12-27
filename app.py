"""Punto de entrada de la aplicación web de control de acceso."""

######################################################################
#############################  LIBRERIAS  ############################
######################################################################

import streamlit as st

from src.backend.controlador import PersonaController
from src.backend.modelo import PersonaRepositorio
from src.simuladorCredencial import LectorSimulado
from src.frontend.vista import EstadoMenu, VistaPersonas, VistaPrincipal


def main() -> None:
    """Inicializa el estado de sesión y renderiza la vista principal."""
    if "estado_menu" not in st.session_state:
        st.session_state["estado_menu"] = EstadoMenu()

    #################################################################################
    lector = LectorSimulado(None)  # usar None para probar los 10 segundos
    #Esta variable es la única que se tiene que cambiar en el futuro cuando se tenga
    #El sensor físico. Todo lo demás se mantiene.
    #################################################################################

    controlador = PersonaController(PersonaRepositorio(), lector)
    vista_personas = VistaPersonas(controlador)

    vista = VistaPrincipal(st.session_state["estado_menu"], vista_personas)
    vista.renderizar()


if __name__ == "__main__":
    main()
