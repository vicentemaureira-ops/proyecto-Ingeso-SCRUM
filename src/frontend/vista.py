"""Módulo de vista principal para el sistema de control de acceso.

Implementa el menú de trabajo de la encargada y los mensajes de estado
asociados a la lectura de credenciales (HU-06 / RF-02).
"""

######################################################################
#############################  LIBRERIAS  ############################
######################################################################

from calendar import monthrange #agregamos cuantos dias tiene un mes y date para dar la fecha de hoy.
from datetime import date
from enum import Enum
from typing import Optional, Tuple

import streamlit as st


######################################################################
#########################  VARIABLES GLOBALES  #######################
######################################################################

CARGOS = ["Académico", "Profesor por hora", "Ayudante"]
MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio","Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",]

OPCIONES_MENU: Tuple[str, ...] = (
    "Ver registros",
    "Agregar credencial",
    "Préstamo",
)
MENSAJE_CREDENCIAL_INVALIDA: str = "Credencial no válida/registrada"
MENSAJE_ESPERA: str = "Acerque una credencial al lector para comenzar."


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


class VistaRegistros:
    def __init__(self, controlador):
        self._controlador = controlador

    def mostrar(self) -> None:
        st.header("Ver registros")

        anio = st.number_input("Año", min_value=2000, max_value=2100, value=date.today().year)

        opcion = st.selectbox("Mes", ["Todos", *MESES])
        mes = None if opcion == "Todos" else MESES.index(opcion) + 1

        cantidad = monthrange(anio, mes)[1] if mes is not None else 0
        opcion = st.selectbox("Día", ["Todos", *range(1, cantidad + 1)], disabled=mes is None)
        dia = None if opcion == "Todos" else opcion

        nombre = st.text_input("Nombre")

        opcion = st.selectbox("Cargo", ["Todos", *CARGOS])
        cargo = None if opcion == "Todos" else opcion

        registros = self._controlador.buscar(anio, mes, dia, nombre, cargo)
        if not registros:
            st.info("No hay registros para esta búsqueda.")
            return

        st.dataframe(
            [
                {
                    "Nombre completo": registro.nombre_completo,
                    "Cargo": registro.cargo,
                    "Correo": registro.correo,
                    "Fecha": registro.fecha_hora.split(" ")[0],
                    "Hora": registro.fecha_hora.split(" ")[1],
                }
                for registro in registros
            ],
            hide_index=True,
        )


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

    def __init__(
        self,
        estado: EstadoMenu,
        vista_personas: Optional[VistaPersonas] = None,
        controlador=None,
        vista_registros: Optional[VistaRegistros] = None,
    ) -> None:
        """Inicializa la vista con una instancia del estado del menú.

        Args:
            estado (EstadoMenu): Gestor de estado compartido en la sesión.
            vista_personas (Optional[VistaPersonas]): Pantalla de HU-01.
        """
        self.estado: EstadoMenu = estado
        self.vista_personas: Optional[VistaPersonas] = vista_personas
        self.controlador = controlador
        self.vista_registros = vista_registros

    def _recibir_aviso(self) -> None:
        """Cierra la pantalla de HU-01 y muestra una vez el aviso que dejó."""
        if st.session_state.pop("pantalla", None) == "menu":
            self.estado.vista_activa = None
        if "mensaje" in st.session_state:
            st.info(st.session_state.pop("mensaje"))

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
                # Descarta una credencial leída antes y no guardada.
                st.session_state.pop("id_nuevo", None)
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
            if self.vista_registros is not None:
                self.vista_registros.mostrar()
        elif self.estado.vista_activa == "Agregar credencial":
            if self.vista_personas is not None:
                self.vista_personas.mostrar()
        elif self.estado.vista_activa == "Préstamo":
            persona: str = self.estado.usuario_activo or "usuario registrado"
            st.info(
                f"Sección 'Préstamo' habilitada para {persona} "
                "(lista para integrar HU-07)."
            )

    def _escuchar_asistencia(self) -> None:
        """Revisa el lector cada 1 segundo sin bloquear los botones de la pantalla."""
        @st.fragment(run_every=1)
        def revisar_sensor():
            if self.controlador is None:
                return

            resultado = self.controlador.registrar_asistencia_si_hay_lectura()

            if resultado is None:
                return  # Nadie acercó una credencial
            elif resultado is False:
                self.estado.registrar_resultado_lectura(EstadoLectura.NO_REGISTRADA)
                st.rerun(scope="app")
            else:
                self.estado.registrar_resultado_lectura(
                    EstadoLectura.VALIDA,
                    resultado.nombre_completo,
                )
                st.rerun(scope="app")

        revisar_sensor()

    def renderizar(self) -> None:
        """Construye y despliega la página principal completa."""
        st.set_page_config(
            page_title="Control de Acceso - Sector de Procesos",
            layout="centered",
        )
        st.title("Control de Acceso - Sector de Procesos")
        self.mostrar_mensaje()
        self._recibir_aviso()
        st.divider()
        self.mostrar_menu()
        self.mostrar_panel_activo()

        # Escucha tarjetas en el menú principal, en "Ver registros" y en "Préstamo",
        # pero se apaga al entrar a "Agregar credencial" para no interferir.
        if self.estado.vista_activa != "Agregar credencial":
            self._escuchar_asistencia()