# Sistema de Restaurante — Segundo Parcial


## Integrantes — Grupo 3 (Jornada Matutina)

- Barrera Ambar
- Valencia Jesus
- Reyes Mayerly
- Ron Matías
- Jacome Cecilia

## Descripción

La aplicación permite registrar los pedidos de un restaurante, ya sea para **domicilio** o para **mesa**, guardando en una única tabla de la base de datos tanto los datos del cliente (nombre, teléfono, correo) como los del pedido (código, tipo y total de venta).

Es una sola ventana: contiene el formulario de registro y un buscador por código de pedido, que permite traer un pedido ya guardado al formulario para poder actualizarlo o eliminarlo. No hay ventanas ni tablas adicionales: toda la información mostrada proviene directamente de la base de datos o se guarda directamente en ella.

## Funcionalidades (CRUD)

- **Insertar**: registra un nuevo pedido (datos del cliente + datos del pedido) en la base de datos.
- **Consultar**: busca un pedido existente por su código (ej. `DOM-001`, `MESA-001`) y carga sus datos en el formulario.
- **Actualizar**: modifica un pedido previamente encontrado con el buscador.
- **Eliminar**: borra de la base de datos el pedido cargado en el formulario, con confirmación previa.



**Ventana principal (formulario vacío)**

![Ventana principal](Capturas/gui%20sin%20datos.png)

**Insertar un pedido**

![Insertar pedido](Capturas/gui%20con%20datos%20ingresados.png)

**Consultar / buscar un pedido por código**

![Buscar pedido](Capturas/busqueda%20del%20cliente.png)

**Actualizar un pedido**

![Actualizar pedido](Capturas/actualizacion%20de%20informacion.png)

**Eliminar un pedido**

![Eliminar pedido](Capturas/eliminacion%20de%20pedido.png)

![Confirmación de eliminación](Capturas/comprobacion%20de%20eliminacion.png)

## Evidencia de conexión a la base de datos

Consulta ejecutada en SQL Server Management Studio, mostrando los pedidos guardados por la aplicación en la tabla `Pedidos` de la base de datos `GIGRESTAURANTE`:

![Tabla en SQL Server](Capturas/tabla%20en%20sql.png)

## Enlace al video demostrativo

[Ver video demostrativo](https://drive.google.com/file/d/14i8iS_dLzzBjVZOJeDOOQg09fLo5bEXJ/view?usp=drivesdk)

## Estado final del proyecto

El proyecto está terminado y funcional: las cuatro operaciones CRUD (insertar, consultar, actualizar, eliminar) fueron probadas contra la base de datos real y quedaron registradas en las capturas de pantalla de este documento. No quedan funcionalidades pendientes por implementar.
