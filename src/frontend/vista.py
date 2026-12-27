"""Módulo de vista principal para el sistema de control de acceso.

Implementa el menú de trabajo de la encargada y los mensajes de estado
asociados a la lectura de credenciales (HU-06 / RF-02).
"""

from enum import Enum
from typing import Optional, Tuple

import streamlit as st

OPCIONES_MENU: Tuple[str, ...] = (
    "Ver registros",
    "Agregar credencial",
    "Préstamo",
)
MENSAJE_CREDENCIAL_INVALIDA: str = "Credencial no válida"
MENSAJE_ESPERA: str = "Acerque una credencial al lector para comenzar."


class EstadoLectura(Enum):
    """Estados posibles al procesar la lectura de una credencial."""

    PENDIENTE = "pendiente"
    VALIDA = "valida"
    NO_REGISTRADA = "no_registrada"
    FALLO_LECTURA = "fallo_lectura"


class EstadoMenu:
    """Gestiona el estado lógico del menú y los mensajes de la vista.

    Mantiene desacoplada la lógica de estado respecto a Streamlit para
    facilitar las pruebas unitarias bajo el patrón MVC.
    """

    def __init__(self) -> None:
        """Inicializa el menú en espera y con el botón de préstamo inactivo."""
        self.estado_lectura: EstadoLectura = EstadoLectura.PENDIENTE
        self.tipo_mensaje: str = "info"
        self.mensaje_actual: str = MENSAJE_ESPERA
        self.usuario_activo: Optional[str] = None
        self.vista_activa: Optional[str] = None

    def obtener_opciones_menu(self) -> Tuple[str, ...]:
        """Retorna las opciones visibles en el menú principal.

        Returns:
            Tuple[str, ...]: Tupla con los nombres de los botones del menú.
        """
        return OPCIONES_MENU

    def prestamo_habilitado(self) -> bool:
        """Indica si el botón 'Préstamo' debe estar habilitado.

        Returns:
            bool: True solo cuando la última lectura corresponde a una
            credencial registrada; False en cualquier otro caso.
        """
        return self.estado_lectura == EstadoLectura.VALIDA

    def registrar_resultado_lectura(
        self,
        estado: EstadoLectura,
        nombre_usuario: Optional[str] = None,
    ) -> Tuple[str, str]:
        """Actualiza el estado y mensaje según el resultado de una lectura.

        Args:
            estado (EstadoLectura): Resultado devuelto por el lector/backend.
            nombre_usuario (Optional[str]): Nombre de la persona si la
                credencial está registrada.

        Returns:
            Tuple[str, str]: Par (tipo_mensaje, texto_mensaje) donde el tipo
            puede ser 'exito', 'error' o 'info'.
        """
        self.estado_lectura = estado

        if estado == EstadoLectura.VALIDA:
            self.usuario_activo = nombre_usuario
            self.tipo_mensaje = "exito"
            if nombre_usuario:
                self.mensaje_actual = (
                    f"Lectura correcta. Registro confirmado para "
                    f"{nombre_usuario}."
                )
            else:
                self.mensaje_actual = "Lectura correcta. Registro confirmado."
        elif estado in (
            EstadoLectura.NO_REGISTRADA,
            EstadoLectura.FALLO_LECTURA,
        ):
            # Ante credencial desconocida o fallo, se desactiva 'Préstamo'.
            self.usuario_activo = None
            self.tipo_mensaje = "error"
            self.mensaje_actual = MENSAJE_CREDENCIAL_INVALIDA
        else:
            self.usuario_activo = None
            self.tipo_mensaje = "info"
            self.mensaje_actual = MENSAJE_ESPERA

        return self.tipo_mensaje, self.mensaje_actual

    def seleccionar_opcion(self, opcion: str) -> None:
        """Registra la opción del menú elegida por el encargado.

        Args:
            opcion (str): Nombre del botón seleccionado.
        """
        if opcion in OPCIONES_MENU:
            self.vista_activa = opcion


class VistaPrincipal:
    """Interfaz web principal en Streamlit para el encargado del sector."""

    def __init__(self, estado: EstadoMenu) -> None:
        """Inicializa la vista con una instancia del estado del menú.

        Args:
            estado (EstadoMenu): Gestor de estado compartido en la sesión.
        """
        self.estado: EstadoMenu = estado

    def mostrar_mensaje(self) -> None:
        """Despliega en pantalla el mensaje actual con formato claro."""
        tipo: str = self.estado.tipo_mensaje
        texto: str = self.estado.mensaje_actual

        if tipo == "exito":
            st.success(texto)
        elif tipo == "error":
            st.error(texto)
        else:
            st.info(texto)

    def mostrar_menu(self) -> None:
        """Renderiza los tres botones principales del sistema."""
        st.subheader("Menú principal")
        col_reg, col_add, col_prest = st.columns(3)

        with col_reg:
            if st.button("Ver registros", use_container_width=True):
                self.estado.seleccionar_opcion("Ver registros")

        with col_add:
            if st.button("Agregar credencial", use_container_width=True):
                self.estado.seleccionar_opcion("Agregar credencial")

        with col_prest:
            # 'Préstamo' permanece desactivado hasta leer una tarjeta válida.
            habilitado: bool = self.estado.prestamo_habilitado()
            if st.button(
                "Préstamo",
                disabled=not habilitado,
                use_container_width=True,
            ):
                self.estado.seleccionar_opcion("Préstamo")

    def mostrar_panel_activo(self) -> None:
        """Muestra la sección correspondiente a la opción seleccionada."""
        if self.estado.vista_activa == "Ver registros":
            st.info("Sección 'Ver registros' lista para integrar HU-04.")
        elif self.estado.vista_activa == "Agregar credencial":
            st.info("Sección 'Agregar credencial' lista para integrar HU-01.")
        elif self.estado.vista_activa == "Préstamo":
            persona: str = self.estado.usuario_activo or "usuario registrado"
            st.info(
                f"Sección 'Préstamo' habilitada para {persona} "
                "(lista para integrar HU-07)."
            )

    def mostrar_simulador_lectura(self) -> None:
        """Ofrece botones de prueba mientras se integra el lector PN532."""
        with st.expander("Simular lectura de credencial (pruebas Sprint 1)"):
            col_ok, col_no, col_err = st.columns(3)

            with col_ok:
                if st.button("Credencial registrada", use_container_width=True):
                    self.estado.registrar_resultado_lectura(
                        EstadoLectura.VALIDA,
                        "Profesor Ejemplo",
                    )
                    st.rerun()

            with col_no:
                if st.button("No registrada", use_container_width=True):
                    self.estado.registrar_resultado_lectura(
                        EstadoLectura.NO_REGISTRADA,
                    )
                    st.rerun()

            with col_err:
                if st.button("Fallo de lectura", use_container_width=True):
                    self.estado.registrar_resultado_lectura(
                        EstadoLectura.FALLO_LECTURA,
                    )
                    st.rerun()

    def renderizar(self) -> None:
        """Construye y despliega la página principal completa."""
        st.set_page_config(
            page_title="Control de Acceso - Sector de Procesos",
            layout="centered",
        )
        st.title("Control de Acceso - Sector de Procesos")
        self.mostrar_mensaje()
        st.divider()
        self.mostrar_menu()
        self.mostrar_panel_activo()
        st.divider()
        self.mostrar_simulador_lectura()