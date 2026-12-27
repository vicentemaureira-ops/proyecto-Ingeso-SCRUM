######################################################################
#############################  LIBRERIAS  ############################
######################################################################

import streamlit as st


######################################################################
#########################  VARIABLES GLOBALES  #######################
######################################################################

CARGOS = ["Académico", "Profesor por hora", "Ayudante"]


######################################################################
###############################  CLASES  #############################
######################################################################

"""
Función: Crea una pantalla para agregar una credencial nueva (solicitando los datos).
"""
class VistaPersonas:
    """Atributo: Un objeto Controlador para hacer uso de él (Asociación)"""
    def __init__(self, controlador):
        self._controlador = controlador

    """
    Método 1: Agrega un botón para agregar una nueva credencial.
    """
    def mostrar(self) -> None:
        st.header("Agregar credencial")
        if "id_nuevo" in st.session_state:
            self._mostrar_formulario(st.session_state["id_nuevo"])
        else:
            self._esperar_credencial()

    """ 
    Método 2: Espera la detección de una credencial (por un tiempo máximo de 10 segundos)
    Salida: None si no se acercó ninguna credencial, una ID si se acercó y detectó una credencial
    """
    def _esperar_credencial(self) -> None:
        with st.spinner("Acerque la credencial al sensor (10 segundos)..."):
            id_credencial = self._controlador.esperar_credencial()

        if id_credencial is None:
            self._volver_al_menu("No se registró ninguna credencial.")
        elif self._controlador.esta_registrada(id_credencial):
            self._volver_al_menu("Esta credencial ya está registrada.")
        else:
            st.session_state["id_nuevo"] = id_credencial
            st.rerun()

    """
    Método 3: Despliega un menú para rellenar los datos de la persona nueva
    Entrada: La ID de la credencial de la persona nueva.
    """
    def _mostrar_formulario(self, id_credencial: str) -> None:
        with st.form("datos_persona"):
            nombre = st.text_input("Nombre completo")
            cargo = st.selectbox("Cargo", CARGOS)
            correo = st.text_input("Correo")
            guardar = st.form_submit_button("Guardar")

        if guardar:
            if self._controlador.agregar_persona(id_credencial, nombre, cargo, correo):
                self._volver_al_menu("Credencial agregada correctamente.")
            else:
                st.error("Complete todos los campos.")

    """
    Método 4: Volver al menú principal.
    Entrada: Aviso que indica la razón por la cual se volvió al menú principal
    """
    def _volver_al_menu(self, mensaje: str) -> None:
        st.session_state.pop("id_nuevo", None)
        st.session_state["mensaje"] = mensaje
        st.session_state["pantalla"] = "menu"
        st.rerun()