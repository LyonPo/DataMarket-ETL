USE DataMarket;
GO


-- =========================================
-- TABLA: CLIENTES
-- =========================================

CREATE TABLE clientes (
    cliente_id INT NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    ciudad VARCHAR(100) NOT NULL,
    fecha_registro DATE NOT NULL,

    CONSTRAINT PK_clientes
        PRIMARY KEY (cliente_id)
);
GO


-- =========================================
-- TABLA: PRODUCTOS
-- =========================================

CREATE TABLE productos (
    producto_id INT NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    precio DECIMAL(12,2) NOT NULL,

    CONSTRAINT PK_productos
        PRIMARY KEY (producto_id)
);
GO


-- =========================================
-- TABLA: VENTAS
-- =========================================

CREATE TABLE ventas (
    venta_id INT NOT NULL,
    cliente_id INT NOT NULL,
    producto_id INT NOT NULL,
    fecha DATE NOT NULL,
    cantidad INT NOT NULL,
    precio DECIMAL(12,2) NOT NULL,
    importe DECIMAL(14,2) NOT NULL,

    CONSTRAINT PK_ventas
        PRIMARY KEY (venta_id),

    CONSTRAINT FK_ventas_clientes
        FOREIGN KEY (cliente_id)
        REFERENCES clientes(cliente_id),

    CONSTRAINT FK_ventas_productos
        FOREIGN KEY (producto_id)
        REFERENCES productos(producto_id)
);
GO