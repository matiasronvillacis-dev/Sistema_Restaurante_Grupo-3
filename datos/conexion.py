# Proyecto Segundo Parcial - GUI con Base de Datos
# Asignatura: Programación Orientada a Objetos
# Jornada: Matutina
# Grupo: Grupo 3
# Integrantes:
# - Barrera Ambar
# - Valencia Jesus
# - Reyes Mayerly
# - Ron Matías
# - Jacome Cecilia

import sys

import pyodbc as bd


class Conexion:
    """
    Clase que permite abrir la conexión a la base de datos y obtener un
    cursor reutilizable para ejecutar las operaciones CRUD.
    """

    # Parámetros de conexión (servidor local, autenticación de Windows).
    _SERVIDOR = 'localhost'
    _BASE_DATOS = 'GIGRESTAURANTE'
    _conexion = None
    _cursor = None

    _DRIVERS_PREFERIDOS = [
        "ODBC Driver 18 for SQL Server",
        "ODBC Driver 17 for SQL Server",
        "SQL Server Native Client 11.0",
        "SQL Server",
    ]

    @classmethod
    def _obtener_driver_odbc(cls):
        """
        Busca, entre los drivers ODBC instalados en la máquina, el mejor
        disponible para conectarse a SQL Server.
        """
        instalados = bd.drivers()
        for driver in cls._DRIVERS_PREFERIDOS:
            if driver in instalados:
                return driver
        raise RuntimeError(
            "No se encontró ningún driver ODBC de SQL Server instalado en este equipo. "
            "Instala 'ODBC Driver 17 for SQL Server' (Microsoft) e inténtalo de nuevo."
        )

    @classmethod
    def obtener_conexion(cls):

        if cls._conexion is None:
            try:
                driver = cls._obtener_driver_odbc()
                cadena_conexion = (
                    f"DRIVER={{{driver}}};"
                    f"SERVER={cls._SERVIDOR};"
                    f"DATABASE={cls._BASE_DATOS};"
                    "Trusted_Connection=yes;"
                    "TrustServerCertificate=yes;"
                )
                # autocommit=True: cada operación (insertar/actualizar/eliminar)
                # queda guardada en la base de datos de inmediato.
                cls._conexion = bd.connect(cadena_conexion, autocommit=True)
                return cls._conexion
            except Exception as e:
                print(f'Ocurrió una excepción al obtener la conexión: {e}')
                sys.exit()
        else:
            return cls._conexion

    @classmethod
    def obtener_cursor(cls):
        """
        Obtiene el cursor asociado a la conexión abierta con la base de datos.
        """
        if cls._cursor is None:
            try:
                cls._cursor = cls.obtener_conexion().cursor()
                return cls._cursor
            except Exception as e:
                print(f'Ocurrió una excepción al obtener el cursor: {e}')
                sys.exit()
        else:
            return cls._cursor


if __name__ == '__main__':
    print(Conexion.obtener_conexion())
    print(Conexion.obtener_cursor())
