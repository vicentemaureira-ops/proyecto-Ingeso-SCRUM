######################################################################
#############################  LIBRERIAS  ############################
######################################################################

import streamlit as st

from src.backend.controlador import PersonaController
from src.backend.modelo import PersonaRepositorio
from src.simuladorCredencial import LectorSimulado
from src.frontend.vista import VistaPersonas


######################################################################
#############################  INSTANCIAS  ###########################
######################################################################

lector = LectorSimulado("04A1B2C3")  # usar None para probar los 10 segundos
#Esta variable es la única que se tiene que cambiar en el futuro cuando se tenga
#El sensor físico. Todo lo demás se mantiene.

controlador = PersonaController(PersonaRepositorio(), lector)
vista = VistaPersonas(controlador)

if st.session_state.get("pantalla", "menu") == "menu":
    st.title("Menú principal")
    if "mensaje" in st.session_state:
        st.info(st.session_state.pop("mensaje"))
    if st.button("Agregar credencial"):
        st.session_state["pantalla"] = "agregar"
        st.rerun()
else:
    vista.mostrar()