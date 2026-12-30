from src.backend.modelo import (
    AsistenciaRepositorio,
    Persona,
    RegistroAsistencia,
)


class PersonaController:
    SEGUNDOS_ESPERA = 10    # Segundos

    def __init__(self, repositorio, lector, repo_asistencia=None):
        self._repositorio = repositorio
        self._lector = lector
        # Si no se pasa un repositorio de asistencia (ej. en tests antiguos), crea uno por defecto
        if repo_asistencia is None:
            self._repo_asistencia = AsistenciaRepositorio()
        else:
            self._repo_asistencia = repo_asistencia

    def esperar_credencial(self) -> str | None:
        return self._lector.leer_id(self.SEGUNDOS_ESPERA)

    def esta_registrada(self, id_credencial: str) -> bool:
        return self._repositorio.buscar_por_id(id_credencial) is not None

    def agregar_persona(self, id_credencial: str, nombre: str, cargo: str, correo: str) -> bool:
        persona = Persona(id_credencial, nombre, cargo, correo)
        if not persona.es_valida() or self.esta_registrada(id_credencial):
            return False
        self._repositorio.guardar(persona)
        return True

    """
    Método 4: Revisa si se acercó una credencial para registrar asistencia.
    Salidas posibles:
      - None: no se acercó ninguna credencial.
      - False: se acercó una credencial, pero NO está registrada en acceso.db.
      - Persona: estaba registrada y su asistencia ya quedó guardada en asistencia.db.
    """
    def registrar_asistencia_si_hay_lectura(self):
        id_credencial = self._lector.leer_si_hay()
        if id_credencial is None:
            return None

        persona = self._repositorio.buscar_por_id(id_credencial)
        if persona is None:
            return False

        registro = RegistroAsistencia(
            persona.nombre_completo,
            persona.cargo,
            persona.correo,
        )
        self._repo_asistencia.guardar(registro)
        return persona

    """
    Método 5: Entrega la lista completa de asistencias guardadas en asistencia.db.
    (Este es el método que puede usar la vista de "Ver registros").
    """
    def obtener_asistencias(self) -> list:
        return self._repo_asistencia.obtener_todos()


class RegistroController:
    """Esta clase del RegistroController se encarga de revisar los filtros de la búsqueda
    antes de pedirla al repositorio.
    """

    def __init__(self, repositorio):
        self._repositorio = repositorio

    def buscar(self, anio: int, mes: int | None = None, dia: int | None = None, nombre: str = "", cargo: str | None = None) -> list[RegistroAsistencia]:
        """Devuelve los registros que cumplen con los filtros."""
        # Esta parte es la que rechaza la búsqueda de un día que no especifica el mes, como
        # segunda protección de paso, porque la pantalla ya lo hace.
        if dia is not None and mes is None:
            raise ValueError("Debe seleccionar un mes para filtrar por día.")
        return self._repositorio.buscar(anio, mes, dia, nombre, cargo)