USE DataMarket;
GO


-- =========================================
-- TABLA STAGING: CLIENTES
-- =========================================

CREATE TABLE staging_clientes (
    cliente_id INT NULL,
    nombre VARCHAR(100) NULL,
    ciudad VARCHAR(100) NULL,
    fecha_registro DATE NULL
);
GO


-- =========================================
-- TABLA STAGING: PRODUCTOS
-- =========================================

CREATE TABLE staging_productos (
    producto_id INT NULL,
    nombre VARCHAR(100) NULL,
    categoria VARCHAR(100) NULL,
    precio DECIMAL(12,2) NULL
);
GO


-- =========================================
-- TABLA STAGING: VENTAS
-- =========================================

CREATE TABLE staging_ventas (
    venta_id INT NULL,
    cliente_id INT NULL,
    producto_id INT NULL,
    fecha DATE NULL,
    cantidad INT NULL,
    precio DECIMAL(12,2) NULL,
    importe DECIMAL(14,2) NULL
);
GO