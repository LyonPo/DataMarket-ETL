import pandas as pd

# Rutas de los archivos RAW
clientes_path = "data/raw/clientes.csv"
productos_path = "data/raw/productos.csv"
ventas_path = "data/raw/ventas.csv"

# Extracción de datos
clientes = pd.read_csv(clientes_path)
productos = pd.read_csv(productos_path)
ventas = pd.read_csv(ventas_path)

# Mostrar información
print("=== CLIENTES ===")
print(clientes)

print("\n=== PRODUCTOS ===")
print(productos)

print("\n=== VENTAS ===")
print(ventas)