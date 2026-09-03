USE DataMarket;
GO

-- =========================================
-- CARGAR CLIENTES
-- =========================================

INSERT INTO clientes (
    cliente_id,
    nombre,
    ciudad,
    fecha_registro
)
SELECT
    cliente_id,
    nombre,
    ciudad,
    fecha_registro
FROM (
    SELECT
        cliente_id,
        nombre,
        ciudad,
        fecha_registro,
        ROW_NUMBER() OVER (
            PARTITION BY cliente_id
            ORDER BY cliente_id
        ) AS rn
    FROM staging_clientes
    WHERE cliente_id IS NOT NULL
      AND nombre IS NOT NULL
      AND ciudad IS NOT NULL
      AND fecha_registro IS NOT NULL
) AS clientes_validos
WHERE rn = 1;
GO


-- =========================================
-- CARGAR PRODUCTOS
-- =========================================

INSERT INTO productos (
    producto_id,
    nombre,
    categoria,
    precio
)
SELECT
    producto_id,
    nombre,
    categoria,
    precio
FROM (
    SELECT
        producto_id,
        nombre,
        categoria,
        precio,
        ROW_NUMBER() OVER (
            PARTITION BY producto_id
            ORDER BY producto_id
        ) AS rn
    FROM staging_productos
    WHERE producto_id IS NOT NULL
      AND nombre IS NOT NULL
      AND categoria IS NOT NULL
      AND precio IS NOT NULL
      AND precio > 0
) AS productos_validos
WHERE rn = 1;
GO

-- =========================================
-- CARGAR VENTAS
-- =========================================

INSERT INTO ventas (
    venta_id,
    cliente_id,
    producto_id,
    fecha,
    cantidad,
    precio,
    importe
)
SELECT
    venta_id,
    cliente_id,
    producto_id,
    fecha,
    cantidad,
    precio,
    importe
FROM (
    SELECT
        sv.venta_id,
        sv.cliente_id,
        sv.producto_id,
        sv.fecha,
        sv.cantidad,
        sv.precio,
        sv.importe,
        ROW_NUMBER() OVER (
            PARTITION BY sv.venta_id
            ORDER BY sv.venta_id
        ) AS rn
    FROM staging_ventas sv

    INNER JOIN clientes c
        ON sv.cliente_id = c.cliente_id

    INNER JOIN productos p
        ON sv.producto_id = p.producto_id

    WHERE sv.venta_id IS NOT NULL
      AND sv.cliente_id IS NOT NULL
      AND sv.producto_id IS NOT NULL
      AND sv.fecha IS NOT NULL
      AND sv.cantidad > 0
      AND sv.precio > 0
      AND sv.importe >= 0
) AS ventas_validas
WHERE rn = 1;
GO