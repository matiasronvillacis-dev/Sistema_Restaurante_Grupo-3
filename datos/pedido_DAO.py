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

from datos.conexion import Conexion


class PedidoDAO:
    """
    Acceso a datos (DAO) de la tabla única del proyecto: 'Pedidos'.
    En cada fila se guarda tanto el pedido como los datos del cliente
    (nombre, teléfono, correo). Aquí viven las operaciones CRUD que usa
    la GUI: insertar, buscar (consultar), actualizar y eliminar.
    """

    _INSERTAR = (
        "INSERT INTO Pedidos "
        "(codigo_pedido, nombre_cliente, telefono_cliente, correo_cliente, tipo_pedido, total_venta) "
        "VALUES (?, ?, ?, ?, ?, ?)"
    )

    _BUSCAR_POR_CODIGO = (
        "SELECT id_pedido, codigo_pedido, nombre_cliente, telefono_cliente, correo_cliente, "
        "       tipo_pedido, total_venta "
        "FROM Pedidos "
        "WHERE codigo_pedido = ?"
    )

    _ACTUALIZAR = (
        "UPDATE Pedidos SET "
        "nombre_cliente = ?, telefono_cliente = ?, correo_cliente = ?, tipo_pedido = ?, total_venta = ? "
        "WHERE id_pedido = ?"
    )

    _ELIMINAR = "DELETE FROM Pedidos WHERE id_pedido = ?"

    _CONTAR_POR_TIPO = "SELECT COUNT(*) FROM Pedidos WHERE tipo_pedido = ?"

    @classmethod
    def insertar(cls, pedido):
        """
        Inserta un nuevo pedido en la base de datos.
        'pedido' es un diccionario con las llaves:
        codigo_pedido, nombre_cliente, telefono_cliente, correo_cliente, tipo_pedido, total_venta.
        Retorna la cantidad de filas insertadas (1 si tuvo éxito, 0 si falló).
        """
        try:
            cursor = Conexion.obtener_cursor()
            datos = (
                pedido["codigo_pedido"], pedido["nombre_cliente"], pedido["telefono_cliente"],
                pedido["correo_cliente"], pedido["tipo_pedido"], pedido["total_venta"],
            )
            cursor.execute(cls._INSERTAR, datos)
            filas_afectadas = cursor.rowcount
        except Exception as e:
            print(f"Error al insertar el pedido: {e}")
            filas_afectadas = 0
        return filas_afectadas

    @classmethod
    def buscar_por_codigo(cls, codigo_pedido):
        """
        Busca (consulta) un pedido por su código, ej. 'DOM-001'.
        Retorna la fila encontrada, o None si no existe.
        """
        try:
            cursor = Conexion.obtener_cursor()
            cursor.execute(cls._BUSCAR_POR_CODIGO, (codigo_pedido,))
            fila = cursor.fetchone()
        except Exception as e:
            print(f"Error al buscar el pedido: {e}")
            fila = None
        return fila

    @classmethod
    def actualizar(cls, id_pedido, pedido):
        """
        Actualiza un pedido existente identificado por 'id_pedido'.
        Retorna la cantidad de filas modificadas (1 si tuvo éxito, 0 si no existía).
        """
        try:
            cursor = Conexion.obtener_cursor()
            datos = (
                pedido["nombre_cliente"], pedido["telefono_cliente"], pedido["correo_cliente"],
                pedido["tipo_pedido"], pedido["total_venta"], id_pedido,
            )
            cursor.execute(cls._ACTUALIZAR, datos)
            filas_afectadas = cursor.rowcount
        except Exception as e:
            print(f"Error al actualizar el pedido: {e}")
            filas_afectadas = 0
        return filas_afectadas

    @classmethod
    def eliminar(cls, id_pedido):
        """
        Elimina el pedido identificado por 'id_pedido'.
        Retorna la cantidad de filas eliminadas (1 si tuvo éxito, 0 si no existía).
        """
        try:
            cursor = Conexion.obtener_cursor()
            cursor.execute(cls._ELIMINAR, (id_pedido,))
            filas_afectadas = cursor.rowcount
        except Exception as e:
            print(f"Error al eliminar el pedido: {e}")
            filas_afectadas = 0
        return filas_afectadas

    @classmethod
    def contar_por_tipo(cls, tipo_pedido):
        """
        Cuenta cuántos pedidos existen de un tipo ('Domicilio' o 'Mesa'),
        usado para generar el siguiente código consecutivo (ej. DOM-004).
        """
        try:
            cursor = Conexion.obtener_cursor()
            cursor.execute(cls._CONTAR_POR_TIPO, (tipo_pedido,))
            total = cursor.fetchone()[0]
        except Exception as e:
            print(f"Error al contar los pedidos: {e}")
            total = 0
        return total
