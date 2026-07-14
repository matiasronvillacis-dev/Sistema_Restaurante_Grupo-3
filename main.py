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
import os

from PySide6.QtWidgets import QApplication, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

from dominio.cliente import Cliente, PATRON_CORREO
from dominio.pedido_domicilio import PedidoDomicilio
from dominio.pedido_mesa import PedidoMesa
from datos.pedido_DAO import PedidoDAO


class VentanaPrincipal:
    """
    Ventana principal (y única) del sistema de restaurante.
    Cada pedido (con los datos del cliente incluidos) se guarda en una
    única tabla de la base de datos: 'Pedidos'. No se guarda nada solo
    en memoria: toda la información que se ve en pantalla proviene de,
    o se envía directamente a, la base de datos.

    Campos que se almacenan: nombre, teléfono, correo, código de pedido,
    total de venta (ya con el recargo de domicilio o el servicio de mesa
    incluido) y tipo de pedido.
    """

    def __init__(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        loader = QUiLoader()
        ui_path = os.path.join(base_dir, "GUI/ventana_principal.ui")
        archivo_ui = QFile(ui_path)
        archivo_ui.open(QFile.ReadOnly)
        self.ui = loader.load(archivo_ui)
        archivo_ui.close()

        # id_pedido (llave primaria en la BD) del pedido cargado en el
        # formulario. None cuando no hay ningún pedido cargado para editar.
        self._id_seleccionado = None

        self._conectar_senales()
        self._actualizar_preview_codigo()

    def _conectar_senales(self):
        self.ui.btnAgregar.clicked.connect(self._agregar_pedido)
        self.ui.btnBuscar.clicked.connect(self._buscar_pedido)
        self.ui.btnActualizar.clicked.connect(self._actualizar_pedido)
        self.ui.btnEliminar.clicked.connect(self._eliminar_pedido)
        self.ui.btnLimpiar.clicked.connect(self._limpiar_formulario)
        self.ui.radioDomicilio.toggled.connect(self._cambiar_tipo)

    def show(self):
        self.ui.show()

    # ── Tipo de pedido y código sugerido ────────────────────────────────────────

    def _cambiar_tipo(self, domicilio_activo):
        self.ui.stackedWidget.setCurrentIndex(0 if domicilio_activo else 1)
        self._actualizar_preview_codigo()

    def _actualizar_preview_codigo(self):
        """Muestra el próximo código disponible (ej. DOM-004) según lo que ya hay en la BD."""
        if self.ui.radioDomicilio.isChecked():
            siguiente = PedidoDAO.contar_por_tipo("Domicilio") + 1
            self.ui.lineCodigo.setText(f"DOM-{siguiente:03d}")
        else:
            siguiente = PedidoDAO.contar_por_tipo("Mesa") + 1
            self.ui.lineCodigo.setText(f"MESA-{siguiente:03d}")

    # ── Validación de formulario (reutilizada por Agregar y Actualizar) ────────

    def _validar_formulario(self):
        """
        Valida los campos obligatorios del formulario.
        Retorna (nombre, telefono, correo, total_base) si todo es válido,
        o None si hay algún error (ya se muestra el mensaje correspondiente).
        """
        nombre = self.ui.lineNombre.text().strip()
        telefono = self.ui.lineTelefono.text().strip()
        correo = self.ui.lineCorreo.text().strip()
        total_base = self.ui.spinTotalIVA.value()

        if not nombre or not telefono or not correo:
            QMessageBox.warning(self.ui, "Campos vacíos",
                                 "Completa nombre, teléfono y correo antes de continuar.")
            return None
        if not telefono.isdigit() or len(telefono) != 10:
            QMessageBox.warning(self.ui, "Teléfono inválido",
                                 "El teléfono debe contener exactamente 10 dígitos numéricos.")
            return None
        if not PATRON_CORREO.match(correo):
            QMessageBox.warning(self.ui, "Correo inválido",
                                 "El correo electrónico ingresado no tiene un formato válido.\n"
                                 "Ejemplo correcto: usuario@dominio.com")
            self.ui.lineCorreo.setFocus()
            return None
        if total_base <= 0:
            QMessageBox.warning(self.ui, "Total inválido",
                                 "El total del pedido debe ser mayor a cero.")
            return None

        return nombre, telefono, correo, total_base

    # ── Insertar ────────────────────────────────────────────────────────────────

    def _agregar_pedido(self):
        datos_formulario = self._validar_formulario()
        if datos_formulario is None:
            return
        nombre, telefono, correo, total_base = datos_formulario
        tipo_pedido = "Domicilio" if self.ui.radioDomicilio.isChecked() else "Mesa"

        # Se arman los objetos de dominio: validan reglas de negocio propias
        # (teléfono, correo) y calculan el total con polimorfismo.
        try:
            cliente = Cliente(nombre, telefono, correo)
            if tipo_pedido == "Domicilio":
                recargo = self.ui.spinRecargo.value()
                pedido_dominio = PedidoDomicilio(self.ui.lineCodigo.text(), cliente, total_base, recargo)
            else:
                servicio = self.ui.spinServicio.value()
                pedido_dominio = PedidoMesa(self.ui.lineCodigo.text(), cliente, total_base, servicio)
        except ValueError as e:
            QMessageBox.warning(self.ui, "Datos inválidos", str(e))
            return

        pedido = {
            "codigo_pedido": pedido_dominio.codigo,
            "nombre_cliente": cliente.nombre,
            "telefono_cliente": cliente.telefono,
            "correo_cliente": cliente.correo,
            "tipo_pedido": tipo_pedido,
            # El total de venta ya incluye el recargo de domicilio o el servicio de mesa.
            "total_venta": pedido_dominio.calcular_total(),
        }

        if PedidoDAO.insertar(pedido) == 1:
            QMessageBox.information(self.ui, "Pedido registrado",
                                     f"Pedido {pedido['codigo_pedido']} guardado correctamente "
                                     f"en la base de datos.")
            self._limpiar_formulario()
        else:
            QMessageBox.critical(self.ui, "Error al guardar",
                                  "No se pudo guardar el pedido en la base de datos.")

    # ── Consultar / Buscar ───────────────────────────────────────────────────────

    def _buscar_pedido(self):
        """Busca un pedido por código y lo trae al formulario (consulta contra la BD)."""
        codigo = self.ui.lineBuscarCodigo.text().strip().upper()
        if not codigo:
            QMessageBox.warning(self.ui, "Código vacío",
                                 "Escribe el código del pedido que quieres buscar (ej. DOM-001).")
            return

        fila = PedidoDAO.buscar_por_codigo(codigo)
        if fila is None:
            QMessageBox.information(self.ui, "Sin resultados",
                                     f"No se encontró ningún pedido con el código {codigo}.")
            self._id_seleccionado = None
            return

        (id_pedido, codigo_pedido, nombre_cliente, telefono_cliente, correo_cliente,
         tipo_pedido, total_venta) = fila

        self._id_seleccionado = id_pedido
        self.ui.lineNombre.setText(nombre_cliente)
        self.ui.lineTelefono.setText(telefono_cliente)
        self.ui.lineCorreo.setText(correo_cliente)
        self.ui.lineCodigo.setText(codigo_pedido)

        # El total guardado ya incluye recargo/servicio; al editar se muestra
        # como total base y el recargo/servicio se reinicia en 0 para que el
        # usuario lo vuelva a indicar solo si quiere cambiarlo.
        self.ui.spinTotalIVA.setValue(float(total_venta))
        self.ui.spinRecargo.setValue(0.0)
        self.ui.spinServicio.setValue(0.0)

        if tipo_pedido == "Domicilio":
            self.ui.radioDomicilio.setChecked(True)
        else:
            self.ui.radioMesa.setChecked(True)

        self.ui.statusbar.showMessage(
            f"Pedido {codigo_pedido} encontrado. Puedes actualizarlo o eliminarlo.", 4000)

    # ── Actualizar ────────────────────────────────────────────────────────────────

    def _actualizar_pedido(self):
        if self._id_seleccionado is None:
            QMessageBox.warning(self.ui, "Ningún pedido seleccionado",
                                 "Busca un pedido por código antes de actualizar.")
            return

        datos_formulario = self._validar_formulario()
        if datos_formulario is None:
            return
        nombre, telefono, correo, total_base = datos_formulario
        tipo_pedido = "Domicilio" if self.ui.radioDomicilio.isChecked() else "Mesa"

        try:
            cliente = Cliente(nombre, telefono, correo)
        except ValueError as e:
            QMessageBox.warning(self.ui, "Datos inválidos", str(e))
            return

        if tipo_pedido == "Domicilio":
            total_venta = total_base + self.ui.spinRecargo.value()
        else:
            total_venta = total_base + self.ui.spinServicio.value()

        pedido = {
            "nombre_cliente": cliente.nombre,
            "telefono_cliente": cliente.telefono,
            "correo_cliente": cliente.correo,
            "tipo_pedido": tipo_pedido,
            "total_venta": total_venta,
        }

        if PedidoDAO.actualizar(self._id_seleccionado, pedido) == 1:
            QMessageBox.information(self.ui, "Pedido actualizado",
                                     "El pedido se actualizó correctamente en la base de datos.")
            self._limpiar_formulario()
        else:
            QMessageBox.critical(self.ui, "Error al actualizar",
                                  "No se pudo actualizar el pedido (puede que ya no exista).")

    # ── Eliminar ──────────────────────────────────────────────────────────────────

    def _eliminar_pedido(self):
        if self._id_seleccionado is None:
            QMessageBox.warning(self.ui, "Ningún pedido seleccionado",
                                 "Busca un pedido por código antes de eliminar.")
            return

        respuesta = QMessageBox.question(
            self.ui, "Confirmar eliminación",
            "¿Seguro que deseas eliminar el pedido seleccionado?\nEsta acción no se puede deshacer.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if respuesta != QMessageBox.StandardButton.Yes:
            return

        if PedidoDAO.eliminar(self._id_seleccionado) == 1:
            QMessageBox.information(self.ui, "Pedido eliminado",
                                     "El pedido fue eliminado correctamente de la base de datos.")
            self._limpiar_formulario()
        else:
            QMessageBox.critical(self.ui, "Error al eliminar",
                                  "No se pudo eliminar el pedido (puede que ya no exista).")

    # ── Limpiar formulario ─────────────────────────────────────────────────────────

    def _limpiar_formulario(self):
        self.ui.lineNombre.clear()
        self.ui.lineTelefono.clear()
        self.ui.lineCorreo.clear()
        self.ui.lineBuscarCodigo.clear()
        self.ui.spinTotalIVA.setValue(0.0)
        self.ui.spinRecargo.setValue(0.0)
        self.ui.spinServicio.setValue(0.0)
        self._id_seleccionado = None
        self._actualizar_preview_codigo()
        self.ui.lineNombre.setFocus()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())
