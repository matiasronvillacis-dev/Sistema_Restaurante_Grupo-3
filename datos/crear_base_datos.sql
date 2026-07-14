-- Proyecto Segundo Parcial - GUI con Base de Datos
-- Asignatura: Programación Orientada a Objetos
-- Jornada: Matutina
-- Grupo: Grupo 3
-- Integrantes:
-- - Barrera Ambar
-- - Valencia Jesus
-- - Reyes Mayerly
-- - Ron Matías
-- - Jacome Cecilia
--

IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = 'GIGRESTAURANTE')
BEGIN
    CREATE DATABASE GIGRESTAURANTE;
END
GO

USE GIGRESTAURANTE;
GO

IF OBJECT_ID('dbo.Pedidos', 'U') IS NOT NULL
BEGIN
    DROP TABLE dbo.Pedidos;
END
GO

CREATE TABLE Pedidos (
    id_pedido           INT IDENTITY(1,1) PRIMARY KEY,      -- identificador único del registro
    codigo_pedido       VARCHAR(20)   NOT NULL,             -- código visible, ej. DOM-001 / MESA-001
    nombre_cliente      VARCHAR(100)  NOT NULL,             -- nombre del cliente
    telefono_cliente    VARCHAR(10)   NOT NULL,             -- teléfono del cliente (10 dígitos)
    correo_cliente      VARCHAR(100)  NOT NULL,             -- correo del cliente
    tipo_pedido         VARCHAR(20)   NOT NULL,             -- 'Domicilio' o 'Mesa'
    total_venta         DECIMAL(10,2) NOT NULL,             -- total del pedido (incluye recargo o servicio)

    CONSTRAINT UQ_Pedidos_codigo UNIQUE (codigo_pedido),
    CONSTRAINT CK_Pedidos_tipo CHECK (tipo_pedido IN ('Domicilio', 'Mesa')),
    CONSTRAINT CK_Pedidos_total_venta CHECK (total_venta >= 0),
    CONSTRAINT CK_Pedidos_telefono CHECK (LEN(telefono_cliente) = 10)
);x
GO

SELECT * FROM Pedidos;
