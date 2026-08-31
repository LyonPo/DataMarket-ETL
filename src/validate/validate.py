import pandas as pd
from pathlib import Path


# =========================
# RUTAS
# =========================

PROCESSED_PATH = Path("data/processed")
QUARANTINE_PATH = Path("data/quarantine")

QUARANTINE_PATH.mkdir(
    parents=True,
    exist_ok=True
)


# =========================
# CARGAR DATOS
# =========================

clientes = pd.read_csv(
    PROCESSED_PATH / "clientes_clean.csv"
)

productos = pd.read_csv(
    PROCESSED_PATH / "productos_clean.csv"
)

ventas = pd.read_csv(
    PROCESSED_PATH / "ventas_clean.csv"
)


# =========================
# VALIDACIÓN DE CLIENTES
# =========================

clientes_rejected = clientes[
    clientes["cliente_id"].duplicated(keep=False)
    | clientes["nombre"].isna()
].copy()


clientes_valid = clientes[
    ~clientes.index.isin(clientes_rejected.index)
].copy()


# =========================
# VALIDACIÓN DE PRODUCTOS
# =========================

productos_rejected = productos[
    productos["producto_id"].duplicated(keep=False)
    | productos["precio"].isna()
    | (productos["precio"] <= 0)
].copy()


productos_valid = productos[
    ~productos.index.isin(productos_rejected.index)
].copy()


# =========================
# VALIDACIÓN DE VENTAS
# =========================

ventas_rejected = ventas[
    ventas["venta_id"].duplicated(keep=False)
    | ventas["fecha"].isna()
    | ventas["cantidad"].isna()
    | (ventas["cantidad"] <= 0)
].copy()


# =========================
# INTEGRIDAD REFERENCIAL
# =========================

# IDs existentes en las fuentes originales
clientes_existing_ids = set(
    clientes["cliente_id"].dropna()
)

productos_existing_ids = set(
    productos["producto_id"].dropna()
)


ventas_integridad_rejected = ventas[
    ~ventas["cliente_id"].isin(clientes_existing_ids)
    | ~ventas["producto_id"].isin(productos_existing_ids)
].copy()


# Combinar rechazos de ventas
ventas_rejected = pd.concat(
    [
        ventas_rejected,
        ventas_integridad_rejected
    ]
)


ventas_valid = ventas[
    ~ventas.index.isin(ventas_rejected.index)
].copy()


# =========================
# GUARDAR RECHAZADOS
# =========================

clientes_rejected.to_csv(
    QUARANTINE_PATH / "clientes_rejected.csv",
    index=False
)

productos_rejected.to_csv(
    QUARANTINE_PATH / "productos_rejected.csv",
    index=False
)

ventas_rejected.to_csv(
    QUARANTINE_PATH / "ventas_rejected.csv",
    index=False
)


# =========================
# REPORTE
# =========================

print()
print("=" * 50)
print("        DATA QUALITY REPORT")
print("=" * 50)

print()
print("CLIENTES")
print("-" * 50)

print(f"Registros totales:       {len(clientes)}")

print(
    f"IDs duplicados:          "
    f"{clientes['cliente_id'].duplicated().sum()}"
)

print(
    f"Nombres nulos:           "
    f"{clientes['nombre'].isna().sum()}"
)

print(
    f"Registros rechazados:    "
    f"{len(clientes_rejected)}"
)


print()
print("PRODUCTOS")
print("-" * 50)

print(f"Registros totales:       {len(productos)}")

print(
    f"IDs duplicados:          "
    f"{productos['producto_id'].duplicated().sum()}"
)

print(
    f"Precios nulos:            "
    f"{productos['precio'].isna().sum()}"
)

print(
    f"Precios inválidos:        "
    f"{(productos['precio'] <= 0).sum()}"
)

print(
    f"Registros rechazados:     "
    f"{len(productos_rejected)}"
)


print()
print("VENTAS")
print("-" * 50)

print(f"Registros totales:        {len(ventas)}")

print(
    f"IDs duplicados:           "
    f"{ventas['venta_id'].duplicated().sum()}"
)

print(
    f"Fechas nulas/inválidas:   "
    f"{ventas['fecha'].isna().sum()}"
)

print(
    f"Cantidades inválidas:     "
    f"{(ventas['cantidad'] <= 0).sum()}"
)

print(
    f"Clientes inexistentes:    "
    f"{(~ventas['cliente_id'].isin(clientes_existing_ids)).sum()}"
)

print(
    f"Productos inexistentes:   "
    f"{(~ventas['producto_id'].isin(productos_existing_ids)).sum()}"
)

print(
    f"Registros rechazados:     "
    f"{len(ventas_rejected)}"
)


print()
print("=" * 50)
print("Archivos de cuarentena generados correctamente.")
print("=" * 50)


print("\n=== VENTAS DUPLICADAS ===")

print(
    ventas[
        ventas["venta_id"].duplicated(keep=False)
    ]
)


print("\n=== VENTAS CON CLIENTE INEXISTENTE ===")

print(
    ventas[
        ~ventas["cliente_id"].isin(clientes_existing_ids)
    ]
)

print("\n=== VENTAS CON PRODUCTO INEXISTENTE ===")

print(
    ventas[
        ~ventas["producto_id"].isin(productos_existing_ids)
    ]
)