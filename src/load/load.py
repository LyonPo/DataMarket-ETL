import os
from pathlib import Path

import pandas as pd
import pyodbc
from dotenv import load_dotenv

# =========================================
# CONFIGURACIÓN
# =========================================

load_dotenv()

SQL_SERVER = os.getenv("SQL_SERVER")
SQL_DATABASE = os.getenv("SQL_DATABASE")

VALIDATED_PATH = Path("data/validated")


# =========================================
# CONEXIÓN SQL SERVER
# =========================================

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={SQL_SERVER};"
    f"DATABASE={SQL_DATABASE};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

def get_connection():
    return pyodbc.connect(connection_string)

# =========================================
# CARGAR CLIENTES
# =========================================


def load_clientes():

    archivo = VALIDATED_PATH / "clientes_valid.csv"

    clientes = pd.read_csv(archivo)

    print()
    print("=" * 50)
    print("LOAD DE CLIENTES")
    print("=" * 50)

    print(f"Archivo: {archivo}")
    print(f"Registros a cargar: {len(clientes)}")

    connection = pyodbc.connect(connection_string)

    cursor = connection.cursor()

    try:

        # Limpiar staging antes de una nueva carga
        cursor.execute("TRUNCATE TABLE staging_clientes")

        # Preparar registros
        registros = [
            (
                row["cliente_id"],
                row["nombre"] if pd.notna(row["nombre"]) else None,
                row["ciudad"] if pd.notna(row["ciudad"]) else None,
                row["fecha_registro"] if pd.notna(row["fecha_registro"]) else None,
            )
            for _, row in clientes.iterrows()
        ]

        # Insertar registros
        cursor.executemany(
            """
            INSERT INTO staging_clientes (
                cliente_id,
                nombre,
                ciudad,
                fecha_registro
            )
            VALUES (?, ?, ?, ?)
            """,
            registros,
        )

        connection.commit()

        print("Carga de clientes completada correctamente.")

        # Comprobar cantidad cargada
        cursor.execute("SELECT COUNT(*) FROM staging_clientes")

        total = cursor.fetchone()[0]

        print(f"Registros en staging_clientes: {total}")

    except Exception as error:

        connection.rollback()

        print("Error durante la carga de clientes.")
        print(error)

        raise

    finally:

        cursor.close()
        connection.close()


# =========================================
# CARGAR PRODUCTOS
# =========================================


def load_productos():

    archivo = VALIDATED_PATH / "productos_valid.csv"

    productos = pd.read_csv(archivo)

    print()
    print("=" * 50)
    print("LOAD DE PRODUCTOS")
    print("=" * 50)

    print(f"Archivo: {archivo}")
    print(f"Registros a cargar: {len(productos)}")

    connection = pyodbc.connect(connection_string)

    cursor = connection.cursor()

    try:

        # Limpiar staging antes de una nueva carga
        cursor.execute("TRUNCATE TABLE staging_productos")

        registros = [
            (
                row["producto_id"],
                row["nombre"] if pd.notna(row["nombre"]) else None,
                row["categoria"] if pd.notna(row["categoria"]) else None,
                row["precio"] if pd.notna(row["precio"]) else None,
            )
            for _, row in productos.iterrows()
        ]

        cursor.executemany(
            """
            INSERT INTO staging_productos (
                producto_id,
                nombre,
                categoria,
                precio
            )
            VALUES (?, ?, ?, ?)
            """,
            registros,
        )

        connection.commit()

        print("Carga de productos completada correctamente.")

        cursor.execute("SELECT COUNT(*) FROM staging_productos")

        total = cursor.fetchone()[0]

        print(f"Registros en staging_productos: {total}")

    except Exception as error:

        connection.rollback()

        print("Error durante la carga de productos.")
        print(error)

        raise

    finally:

        cursor.close()
        connection.close()





# =========================================
# CARGAR VENTAS
# =========================================


def load_ventas():

    archivo = VALIDATED_PATH / "ventas_valid.csv"

    ventas = pd.read_csv(archivo)

    print()
    print("=" * 50)
    print("LOAD DE VENTAS")
    print("=" * 50)

    print(f"Archivo: {archivo}")
    print(f"Registros a cargar: {len(ventas)}")

    connection = pyodbc.connect(connection_string)

    cursor = connection.cursor()

    try:

        # Limpiar staging antes de una nueva carga
        cursor.execute("TRUNCATE TABLE staging_ventas")

        registros = [
            (
                row["venta_id"],
                row["cliente_id"],
                row["producto_id"],
                row["fecha"] if pd.notna(row["fecha"]) else None,
                row["cantidad"] if pd.notna(row["cantidad"]) else None,
                row["precio"] if pd.notna(row["precio"]) else None,
                row["importe"] if pd.notna(row["importe"]) else None,
            )
            for _, row in ventas.iterrows()
        ]

        cursor.executemany(
            """
            INSERT INTO staging_ventas (
                venta_id,
                cliente_id,
                producto_id,
                fecha,
                cantidad,
                precio,
                importe
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            registros,
        )

        connection.commit()

        print("Carga de ventas completada correctamente.")

        cursor.execute("SELECT COUNT(*) FROM staging_ventas")

        total = cursor.fetchone()[0]

        print(f"Registros en staging_ventas: {total}")

    except Exception as error:

        connection.rollback()

        print("Error durante la carga de ventas.")
        print(error)

        raise

    finally:

        cursor.close()
        connection.close()


# =========================================
# CARGAR TABLAS FINALES
# =========================================


def load_final_tables():

    print()
    print("=" * 50)
    print("CARGA DE TABLAS FINALES")
    print("=" * 50)

    connection = get_connection()

    cursor = connection.cursor()

    try:

        # =========================================
        # INICIAR TRANSACCIÓN
        # =========================================

        cursor.execute("BEGIN TRANSACTION")

        # =========================================
        # LIMPIAR TABLAS FINALES
        # =========================================

        # Primero ventas porque tiene
        # claves foráneas hacia clientes y productos
        cursor.execute("DELETE FROM ventas")

        cursor.execute("DELETE FROM clientes")

        cursor.execute("DELETE FROM productos")

        # =========================================
        # CARGAR CLIENTES
        # =========================================

        cursor.execute("""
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
            FROM staging_clientes
        """)

        # =========================================
        # CARGAR PRODUCTOS
        # =========================================

        cursor.execute("""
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
            FROM staging_productos
        """)

        # =========================================
        # CARGAR VENTAS
        # =========================================

        cursor.execute("""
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
            FROM staging_ventas
        """)

        # =========================================
        # CONFIRMAR TRANSACCIÓN
        # =========================================

        connection.commit()

        print("Carga de tablas finales completada correctamente.")

        # =========================================
        # COMPROBAR CANTIDADES
        # =========================================

        cursor.execute("SELECT COUNT(*) FROM clientes")

        total_clientes = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM productos")

        total_productos = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM ventas")

        total_ventas = cursor.fetchone()[0]

        print()
        print("Registros en tablas finales:")
        print(f"Clientes:   {total_clientes}")
        print(f"Productos:  {total_productos}")
        print(f"Ventas:     {total_ventas}")

    except Exception as error:

        connection.rollback()

        print("Error durante la carga de tablas finales.")
        print(error)

        raise

    finally:

        cursor.close()
        connection.close()


# =========================================
# EJECUCIÓN
# =========================================

if __name__ == "__main__":
    load_clientes()
    load_productos()
    load_ventas()
    load_final_tables()