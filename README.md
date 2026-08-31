# DataMarket ETL

Pipeline ETL desarrollado con Python y Pandas para la extracción,
transformación y validación de datos de una empresa comercial ficticia.

## Versión

**v1.1.0**

## Objetivo

Desarrollar un pipeline de Data Engineering capaz de procesar
información de clientes, productos y ventas provenientes de
archivos CSV.

El proyecto simula un escenario de integración y procesamiento
de datos, aplicando procesos de extracción, transformación,
validación y control de calidad.

## Arquitectura

```text
CSV
 │
 ▼
Extract
 │
 ▼
Transform
 │
 ▼
Data Quality
 │
 ├───────────────┐
 ▼               ▼
Valid           Invalid
 │               │
 ▼               ▼
Processed     Quarantine
```

## Tecnologías

- Python
- Pandas
- Pytest
- SQL
- SQL Server
- Git
- GitHub

## Procesamiento ETL

### Extract

Los datos son extraídos desde archivos CSV utilizando
Python y Pandas.

Fuentes utilizadas:

- `clientes.csv`
- `productos.csv`
- `ventas.csv`

### Transform

Los datos son limpiados y transformados mediante Pandas.

Procesos implementados:

- Normalización de nombres.
- Normalización de ciudades.
- Conversión de fechas.
- Conversión de valores numéricos.
- Cálculo del importe de las ventas.
- Integración de información de productos con las ventas.
- Prevención de multiplicación de registros durante los procesos de integración.

### Data Quality

La versión `v1.1.0` incorpora controles avanzados de calidad de datos.

Validaciones implementadas:

- Detección de IDs duplicados.
- Detección de valores nulos.
- Validación de precios.
- Validación de cantidades.
- Detección de fechas inválidas.
- Integridad referencial entre clientes y ventas.
- Integridad referencial entre productos y ventas.
- Identificación de registros rechazados.

Los registros que no cumplen las reglas de calidad son enviados
a una zona de cuarentena para su posterior análisis.

## Quarantine

Los registros rechazados se almacenan en:

```text
data/quarantine/
```

Archivos generados:

- `clientes_rejected.csv`
- `productos_rejected.csv`
- `ventas_rejected.csv`

Esto permite conservar los registros problemáticos sin eliminarlos
de forma definitiva.

## Pruebas automáticas

El proyecto utiliza **Pytest** para comprobar el comportamiento
del proceso de Data Quality.

Las pruebas verifican, entre otros aspectos, que los registros
rechazados sean identificados correctamente.

Ejecutar las pruebas:

```bash
pytest
```

Resultado esperado:

```text
4 passed
```

## Estructura del proyecto

```text
DataMarket-ETL/
│
├── data/
│   ├── raw/
│   │   ├── clientes.csv
│   │   ├── productos.csv
│   │   └── ventas.csv
│   │
│   ├── processed/
│   │   ├── clientes_clean.csv
│   │   ├── productos_clean.csv
│   │   └── ventas_clean.csv
│   │
│   └── quarantine/
│       ├── clientes_rejected.csv
│       ├── productos_rejected.csv
│       └── ventas_rejected.csv
│
├── src/
│   ├── extract/
│   │   └── extract.py
│   │
│   ├── transform/
│   │   └── transform.py
│   │
│   └── validate/
│       └── validate.py
│
├── sql/
├── tests/
│   └── test_data_quality.py
│
├── logs/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Ejecución

### 1. Crear entorno virtual

```bash
python -m venv .venv
```

### 2. Activar entorno virtual

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar Extract

```bash
python src/extract/extract.py
```

### 5. Ejecutar Transform

```bash
python src/transform/transform.py
```

### 6. Ejecutar Data Quality

```bash
python src/validate/validate.py
```

### 7. Ejecutar pruebas

```bash
pytest
```

## Datos

Los datos utilizados en este proyecto son ficticios y fueron
creados exclusivamente con fines de demostración.

Los archivos de `data/raw/` contienen datos originales,
incluyendo errores de calidad introducidos intencionalmente
para probar el sistema de validación.

Los archivos de `data/processed/` contienen los datos resultantes
del proceso de transformación.

Los registros que no cumplen las reglas de calidad son almacenados
en `data/quarantine/`.

## SQL Server

SQL Server forma parte del entorno tecnológico del proyecto.

La carga de datos hacia SQL Server será implementada en una
versión posterior del pipeline.

## Evolución del proyecto

| Versión | Funcionalidad |
|---|---|
| **v1.0.0** | Extract + Transform + Validate básico |
| **v1.1.0** | Data Quality + Quarantine + Tests |
| **v2.0.0** | Carga de datos a SQL Server |

## Próximas versiones

- [ ] Sistema de logging.
- [ ] Carga de datos a SQL Server.
- [ ] Tablas de staging.
- [ ] Tablas dimensionales.
- [ ] Data Warehouse.
- [ ] Data Mart.
- [ ] Pentaho Data Integration.
- [ ] Power BI.
- [ ] Automatización del pipeline.


## Autor

Royer Michael Villegas Flores