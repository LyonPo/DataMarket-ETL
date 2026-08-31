import pandas as pd
from pathlib import Path


# =========================
# RUTAS
# =========================

PROCESSED_PATH = Path("data/processed")


# =========================
# CARGAR DATOS PROCESADOS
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


print("=== DATA QUALITY ===")
print()


# =========================
# VALIDAR CLIENTES
# =========================

print("CLIENTES")

print(
    f"Registros: {len(clientes)}"
)

print(
    f"Duplicados: {clientes.duplicated().sum()}"
)

print(
    f"Valores nulos: {clientes.isnull().sum().sum()}"
)

print()


# =========================
# VALIDAR PRODUCTOS
# =========================

print("PRODUCTOS")

print(
    f"Registros: {len(productos)}"
)

print(
    f"Duplicados: {productos.duplicated().sum()}"
)

print(
    f"Valores nulos: {productos.isnull().sum().sum()}"
)

print()


# =========================
# VALIDAR VENTAS
# =========================

print("VENTAS")

print(
    f"Registros: {len(ventas)}"
)

print(
    f"Duplicados: {ventas.duplicated().sum()}"
)

print(
    f"Valores nulos: {ventas.isnull().sum().sum()}"
)

print()


# =========================
# VALIDACIONES DE NEGOCIO
# =========================

ventas_invalidas = ventas[
    ventas["cantidad"] <= 0
]

print(
    f"Ventas con cantidad inválida: "
    f"{len(ventas_invalidas)}"
)


productos_invalidos = productos[
    productos["precio"] <= 0
]

print(
    f"Productos con precio inválido: "
    f"{len(productos_invalidos)}"
)