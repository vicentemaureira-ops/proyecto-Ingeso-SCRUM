######################################################################
#############################  LIBRERIAS  ############################
######################################################################

import sqlite3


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
    Función: Agregar a una persona a la base de datos.
    Entrada: Un objeto persona.
    Salida: None.
    """
    def guardar(self, persona: Persona) -> None:
        self._ejecutar(
            "INSERT INTO personas VALUES (?, ?, ?, ?)",
            (persona.id_credencial, persona.nombre_completo, persona.cargo, persona.correo),
        )

    """
    Función: Busca a la persona asociada a la ID ingresada.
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