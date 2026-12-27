"""Punto de entrada de la aplicación web de control de acceso."""

import streamlit as st

from src.frontend.vista import EstadoMenu, VistaPrincipal


def main() -> None:
    """Inicializa el estado de sesión y renderiza la vista principal."""
    if "estado_menu" not in st.session_state:
        st.session_state["estado_menu"] = EstadoMenu()

    vista = VistaPrincipal(st.session_state["estado_menu"])
    vista.renderizar()


if __name__ == "__main__":
    main()