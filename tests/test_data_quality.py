import pandas as pd
from pathlib import Path


PROCESSED_PATH = Path("data/processed")
QUARANTINE_PATH = Path("data/quarantine")


def test_clientes_rechazados():
    clientes_rejected = pd.read_csv(
        QUARANTINE_PATH / "clientes_rejected.csv"
    )

    assert len(clientes_rejected) == 3


def test_productos_rechazados():
    productos_rejected = pd.read_csv(
        QUARANTINE_PATH / "productos_rejected.csv"
    )

    assert len(productos_rejected) == 4


def test_ventas_rechazadas():
    ventas_rejected = pd.read_csv(
        QUARANTINE_PATH / "ventas_rejected.csv"
    )

    assert len(ventas_rejected) == 7


def test_cliente_inexistente():
    ventas = pd.read_csv(
        PROCESSED_PATH / "ventas_clean.csv"
    )

    assert (
        (~ventas["cliente_id"].isin(
            [1, 2, 3, 4, 5, 6, 7, 8, 9, 10
            ]
        )).sum()
        >= 1
    )