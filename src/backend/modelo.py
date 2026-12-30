######################################################################
#############################  LIBRERIAS  ############################
######################################################################

import sqlite3
from datetime import datetime


######################################################################
#########################  VARIABLES GLOBALES  #######################
######################################################################

# Nombres oficiales de las bases de datos del proyecto
RUTA_BD_PERSONAS = "acceso.db"
RUTA_BD_ASISTENCIA = "asistencia.db"


######################################################################
###############################  CLASES  #############################
######################################################################

"""
Función: Representa a una persona con su respectiva credencial.
"""
class Persona:
    """
    Atributo 1: ID propia de la credencial de la persona.
    Atributo 2: Nombre completo de la persona
    Atributo 3: Cargo de la persona (académico, profesor por hora, ayudante)
    Atributo 4: correo usach de la persona
    """
    def __init__(self, id_credencial: str, nombre_completo: str, cargo: str, correo: str):
        self.id_credencial = id_credencial
        self.nombre_completo = nombre_completo.strip()  #El método strip() elimina los espacios vacíos al inicio y final de un string
        self.cargo = cargo.strip()
        self.correo = correo.strip()

    """
    Método 1: Verifica que una credencial tenga asociada toda su información (sin campos vacíos).
    Entrada: None
    Salida: Si no hay campos vacíos -> True, si hay campos vacíos -> False.
    """
    def es_valida(self) -> bool:
        return all([self.id_credencial, self.nombre_completo, self.cargo, self.correo])
        #Python asigna un booleano a los strings; si tiene texto -> True, si está vacío -> False
        #De esta forma, el método all() recibe una lista y si todos los elementos son True devuelve
        #un true. De lo contrario devuelve un False.


"""
Función: Encargada del archivo donde se guardan las personas (base de datos).
"""
class PersonaRepositorio:
    """
    Atributo 1: Nombre del archivo que guarda los datos de las personas (si no se ingresa se aplica por defecto "acceso.db")
    Atributo 2: Método que crea la base de datos si es que no existe
    """
    def __init__(self, ruta_bd: str = "acceso.db"):
        self._ruta_bd = ruta_bd
        self._ejecutar(
            "CREATE TABLE IF NOT EXISTS personas ("
            "id_credencial TEXT PRIMARY KEY, nombre_completo TEXT, cargo TEXT, correo TEXT)"
        )

    """
    Método 1: Ejecuta una acción tipo SQL (como seleccionar, insertar, según la instrucción que se escriba)
    Entrada 1: Comando de la librería SQL.
    Entrada 2: Valores con los que trabajará el comando de la librería SQL.
            Por cada ? se debe ingresar un dato.
    Salida: Una lista de tuplas con los datos de las personas.
    """
    def _ejecutar(self, sql: str, datos: tuple = ()) -> list:
        conexion = sqlite3.connect(self._ruta_bd)
        try:
            filas = conexion.execute(sql, datos).fetchall()
            conexion.commit()
            return filas
        finally:
            conexion.close()

    """
    Método 2: Agregar a una persona a la base de datos.
    Entrada: Un objeto persona.
    Salida: None.
    """
    def guardar(self, persona: Persona) -> None:
        self._ejecutar(
            "INSERT INTO personas VALUES (?, ?, ?, ?)",
            (persona.id_credencial, persona.nombre_completo, persona.cargo, persona.correo),
        )

    """
    Método 3: Busca a la persona asociada a la ID ingresada.
    Entrada: ID de la credencial de la persona a buscar.
    Salida: Si existe -> objeto Persona, si no existe -> None.
    """
    def buscar_por_id(self, id_credencial: str) -> Persona | None:
        filas = self._ejecutar(
            "SELECT id_credencial, nombre_completo, cargo, correo "
            "FROM personas WHERE id_credencial = ?",
            (id_credencial,),
        )
        return Persona(*filas[0]) if filas else None


"""
Función: Representa un registro individual de asistencia cuando una persona pasa su credencial.
"""
class RegistroAsistencia:
    def __init__(self, nombre_completo: str, cargo: str, correo: str, fecha_hora: str = None):
        self.nombre_completo = nombre_completo
        self.cargo = cargo
        self.correo = correo
        # Si no se entrega fecha_hora, toma automáticamente la fecha y hora actual
        if fecha_hora is None:
            self.fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            self.fecha_hora = fecha_hora


"""
Función: Encargada del archivo donde se guardan las asistencias (base de datos asistencia.db).
"""
class AsistenciaRepositorio:
    def __init__(self, ruta_bd: str = RUTA_BD_ASISTENCIA):
        self._ruta_bd = ruta_bd
        self._ejecutar(
            "CREATE TABLE IF NOT EXISTS asistencia ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "nombre_completo TEXT, "
            "cargo TEXT, "
            "correo TEXT, "
            "fecha_hora TEXT)"
        )

    def _ejecutar(self, sql: str, datos: tuple = ()) -> list:
        conexion = sqlite3.connect(self._ruta_bd)
        try:
            filas = conexion.execute(sql, datos).fetchall()
            conexion.commit()
            return filas
        finally:
            conexion.close()


    """
    Función: Guarda un nuevo registro de asistencia en la base de datos asistencia.db.
    """
    def guardar(self, registro: RegistroAsistencia) -> None:
        self._ejecutar(
            "INSERT INTO asistencia (nombre_completo, cargo, correo, fecha_hora) "
            "VALUES (?, ?, ?, ?)",
            (registro.nombre_completo, registro.cargo, registro.correo, registro.fecha_hora),
        )

    """
    Función: Devuelve todos los registros de asistencia (del más reciente al más antiguo).
    """
    def obtener_todos(self) -> list:
        filas = self._ejecutar(
            "SELECT nombre_completo, cargo, correo, fecha_hora "
            "FROM asistencia ORDER BY id DESC"
        )
        registros = []
        for fila in filas:
            registros.append(RegistroAsistencia(*fila))
        return registros

    def buscar(self, anio: int, mes: int | None = None, dia: int | None = None, nombre: str = "", cargo: str | None = None) -> list[RegistroAsistencia]:
        """Busca en la tabla según los filtros seleccionados y devuelve los registros acordes
        a los filtros establecidos, ordenados por fecha y hora de creación del registro.
        """
        # El :02d agrega un cero adelante, porque en la base marzo está como 03.
        fecha_consultada = f"{anio}-"
        if mes is not None:
            fecha_consultada += f"{mes:02d}-"
            if dia is not None:
                fecha_consultada += f"{dia:02d}"

        # Los ? evitan que lo escrito en los filtros se ejecute como código SQL.
        consulta_sql = (
            "SELECT nombre_completo, cargo, correo, fecha_hora "
            "FROM asistencia WHERE fecha_hora LIKE ?"
        )
        datos_consultados = [fecha_consultada + "%"]

        # Los % nos ayudan a que, al buscar con solo una parte del nombre, ya se encuentre el
        # nombre buscado. Por ejemplo, busco "Cristóbal Calixto", pero ingreso solo "Cris" y ya
        # me da el resultado que busco.
        if nombre:
            consulta_sql += " AND nombre_completo LIKE ?"
            datos_consultados.append(f"%{nombre}%")
        if cargo is not None:
            consulta_sql += " AND cargo = ?"
            datos_consultados.append(cargo)

        consulta_sql += " ORDER BY fecha_hora"
        filas = self._ejecutar(consulta_sql, tuple(datos_consultados))
        return [RegistroAsistencia(*fila) for fila in filas]