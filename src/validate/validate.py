import pandas as pd
from pathlib import Path


# =========================
# RUTAS
# =========================

PROCESSED_PATH = Path("data/processed")
QUARANTINE_PATH = Path("data/quarantine")
VALIDATED_PATH = Path("data/validated")

QUARANTINE_PATH.mkdir(
    parents=True,
    exist_ok=True
)

VALIDATED_PATH.mkdir(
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

# Detectar IDs duplicados
clientes_duplicate_mask = clientes["cliente_id"].duplicated(
    keep="first"
)

clientes_duplicate_ids = clientes.loc[
    clientes["cliente_id"].duplicated(keep=False),
    "cliente_id"
].nunique()

clientes_duplicates = clientes[
    clientes_duplicate_mask
].copy()


# Advertencia de duplicados
if clientes_duplicate_ids > 0:

    print(
        f"⚠️ ADVERTENCIA: Se detectaron "
        f"{clientes_duplicate_ids} ID(s) de cliente duplicado(s)."
    )

    print(
        f"Se conservará la primera ocurrencia y "
        f"{len(clientes_duplicates)} registro(s) "
        f"será(n) enviado(s) a cuarentena."
    )


# Validación de nombres
clientes_nombre_invalid_mask = clientes["nombre"].isna()


# Combinar reglas
clientes_rejected_mask = (
    clientes_duplicate_mask
    | clientes_nombre_invalid_mask
)


clientes_rejected = clientes[
    clientes_rejected_mask
].copy()


clientes_valid = clientes[
    ~clientes_rejected_mask
].copy()

# =========================
# VALIDACIÓN DE PRODUCTOS
# =========================

# Detectar IDs duplicados
productos_duplicate_mask = productos["producto_id"].duplicated(
    keep="first"
)

productos_duplicate_ids = productos.loc[
    productos["producto_id"].duplicated(keep=False),
    "producto_id"
].nunique()

productos_duplicates = productos[
    productos_duplicate_mask
].copy()


# Advertencia de duplicados
if productos_duplicate_ids > 0:

    print(
        f"⚠️ ADVERTENCIA: Se detectaron "
        f"{productos_duplicate_ids} ID(s) de producto duplicado(s)."
    )

    print(
        f"Se conservará la primera ocurrencia y "
        f"{len(productos_duplicates)} registro(s) "
        f"será(n) enviado(s) a cuarentena."
    )


# Validación de precios
productos_precio_invalid_mask = (
    productos["precio"].isna()
    | (productos["precio"] <= 0)
)


# Combinar reglas
productos_rejected_mask = (
    productos_duplicate_mask
    | productos_precio_invalid_mask
)


productos_rejected = productos[
    productos_rejected_mask
].copy()


productos_valid = productos[
    ~productos_rejected_mask
].copy()


# =========================
# VALIDACIÓN DE VENTAS
# =========================

# Detectar IDs duplicados
ventas_duplicate_mask = ventas["venta_id"].duplicated(
    keep="first"
)

ventas_duplicate_ids = ventas.loc[
    ventas["venta_id"].duplicated(keep=False),
    "venta_id"
].nunique()

ventas_duplicates = ventas[
    ventas_duplicate_mask
].copy()


# Advertencia de duplicados
if ventas_duplicate_ids > 0:

    print(
        f"⚠️ ADVERTENCIA: Se detectaron "
        f"{ventas_duplicate_ids} ID(s) de venta duplicado(s)."
    )

    print(
        f"Se conservará la primera ocurrencia y "
        f"{len(ventas_duplicates)} registro(s) "
        f"será(n) enviado(s) a cuarentena."
    )


# Validación de fechas
ventas_fecha_invalid_mask = ventas["fecha"].isna()


# Validación de cantidades
ventas_cantidad_invalid_mask = (
    ventas["cantidad"].isna()
    | (ventas["cantidad"] <= 0)
)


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


ventas_cliente_invalid_mask = ~ventas[
    "cliente_id"
].isin(clientes_existing_ids)


ventas_producto_invalid_mask = ~ventas[
    "producto_id"
].isin(productos_existing_ids)


# =========================
# COMBINAR REGLAS DE RECHAZO
# =========================

ventas_rejected_mask = (
    ventas_duplicate_mask
    | ventas_fecha_invalid_mask
    | ventas_cantidad_invalid_mask
    | ventas_cliente_invalid_mask
    | ventas_producto_invalid_mask
)


ventas_rejected = ventas[
    ventas_rejected_mask
].copy()


# =========================
# VENTAS VÁLIDAS
# =========================

ventas_valid = ventas[
    ~ventas_rejected_mask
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
# GUARDAR REGISTROS VÁLIDOS
# =========================

clientes_valid.to_csv(
    VALIDATED_PATH / "clientes_valid.csv",
    index=False
)

productos_valid.to_csv(
    VALIDATED_PATH / "productos_valid.csv",
    index=False
)

ventas_valid.to_csv(
    VALIDATED_PATH / "ventas_valid.csv",
    index=False
)


# =========================
# REPORTE
# =========================

print()
print("=" * 50)
print("        DATA QUALITY REPORT")
print("=" * 50)


# =========================
# CLIENTES
# =========================

print()
print("CLIENTES")
print("-" * 50)

print(
    f"Registros totales:       "
    f"{len(clientes)}"
)

print(
    f"IDs duplicados:           "
    f"{clientes['cliente_id'].duplicated().sum()}"
)

print(
    f"Registros duplicados en "
    f"cuarentena:               "
    f"{len(clientes_duplicates)}"
)

print(
    f"Nombres nulos:            "
    f"{clientes['nombre'].isna().sum()}"
)

print(
    f"Registros rechazados:     "
    f"{len(clientes_rejected)}"
)


# =========================
# PRODUCTOS
# =========================

print()
print("PRODUCTOS")
print("-" * 50)

print(
    f"Registros totales:       "
    f"{len(productos)}"
)

print(
    f"IDs duplicados:           "
    f"{productos['producto_id'].duplicated().sum()}"
)

print(
    f"Registros duplicados en "
    f"cuarentena:                 "
    f"{len(productos_duplicates)}" 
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


# =========================
# VENTAS
# =========================

print()
print("VENTAS")
print("-" * 50)

print(
    f"Registros totales:        "
    f"{len(ventas)}"
)

print(
    f"IDs duplicados:            "
    f"{ventas_duplicate_ids}"
)

print(
    f"Registros duplicados en "
    f"\ncuarentena:                "
    f"{len(ventas_duplicates)}"
)

print(
    f"Fechas nulas/inválidas:    "
    f"{ventas_fecha_invalid_mask.sum()}"
)

print(
    f"Cantidades inválidas:      "
    f"{ventas_cantidad_invalid_mask.sum()}"
)

print(
    f"Clientes inexistentes:     "
    f"{ventas_cliente_invalid_mask.sum()}"
)

print(
    f"Productos inexistentes:    "
    f"{ventas_producto_invalid_mask.sum()}"
)

print(
    f"Registros rechazados:      "
    f"{len(ventas_rejected)}"
)


# =========================
# FINAL
# =========================

print()
print("=" * 50)
print("Archivos de cuarentena generados correctamente.")
print("=" * 50)