import pandas as pd
from pathlib import Path


# =========================
# RUTAS
# =========================

RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")


# Crear carpeta processed si no existe
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)


# =========================
# CARGAR DATOS RAW
# =========================

clientes = pd.read_csv(RAW_PATH / "clientes.csv")
productos = pd.read_csv(RAW_PATH / "productos.csv")
ventas = pd.read_csv(RAW_PATH / "ventas.csv")


print("Datos RAW cargados correctamente.")


# =========================
# TRANSFORMAR CLIENTES
# =========================

clientes["nombre"] = (
    clientes["nombre"]
    .str.strip()
    .str.title()
)

clientes["ciudad"] = (
    clientes["ciudad"]
    .str.strip()
    .str.title()
)

clientes["fecha_registro"] = pd.to_datetime(
    clientes["fecha_registro"],
    errors="coerce"
)


# =========================
# TRANSFORMAR PRODUCTOS
# =========================

productos["nombre"] = (
    productos["nombre"]
    .str.strip()
    .str.title()
)

productos["categoria"] = (
    productos["categoria"]
    .str.strip()
    .str.title()
)

productos["precio"] = pd.to_numeric(
    productos["precio"],
    errors="coerce"
)


# =========================
# TRANSFORMAR VENTAS
# =========================

ventas["fecha"] = pd.to_datetime(
    ventas["fecha"],
    errors="coerce"
)

ventas["cantidad"] = pd.to_numeric(
    ventas["cantidad"],
    errors="coerce"
)


# =========================
# VALIDACIONES
# =========================

# Eliminar ventas sin fecha
# ventas = ventas.dropna(subset=["fecha"])

# Eliminar ventas con cantidad inválida
# ventas = ventas[ventas["cantidad"] > 0]


# =========================
# ENRIQUECER VENTAS
# =========================

# Crear tabla de referencia para el precio.
# Se utiliza un único registro por producto
# para evitar multiplicación de filas durante el merge.

productos_lookup = productos[
    ["producto_id", "precio"]
].drop_duplicates(
    subset=["producto_id"]
)

ventas = ventas.merge(
    productos_lookup,
    on="producto_id",
    how="left"
)

# Calcular importe de la venta
ventas["importe"] = ventas["cantidad"] * ventas["precio"]


# =========================
# GUARDAR DATOS PROCESADOS
# =========================

clientes.to_csv(
    PROCESSED_PATH / "clientes_clean.csv",
    index=False
)

productos.to_csv(
    PROCESSED_PATH / "productos_clean.csv",
    index=False
)

ventas.to_csv(
    PROCESSED_PATH / "ventas_clean.csv",
    index=False
)


print("Transformación completada correctamente.")
print()
print(f"Clientes procesados: {len(clientes)}")
print(f"Productos procesados: {len(productos)}")
print(f"Ventas procesadas: {len(ventas)}")

print("\n=== INFORMACIÓN DE CLIENTES ===")
print(clientes.info())

print("\n=== INFORMACIÓN DE PRODUCTOS ===")
print(productos.info())

print("\n=== INFORMACIÓN DE VENTAS ===")
print(ventas.info())