# DataMarket ETL

Pipeline ETL desarrollado con Python y Pandas para la extracción,
transformación y validación de datos de una empresa comercial ficticia.

## Versión

**v1.0.0**

## Objetivo

Desarrollar un pipeline de Data Engineering capaz de procesar
información de clientes, productos y ventas provenientes de
archivos CSV.

El proyecto busca simular un escenario básico de integración
y procesamiento de datos, aplicando buenas prácticas de
extracción, transformación y validación.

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
Validate
 │
 ▼
Processed Data
```

## Tecnologías

- Python
- Pandas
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
- Validación básica de cantidades.
- Cálculo del importe de las ventas.
- Integración de información de productos con las ventas.

### Validate

Se realizan validaciones básicas de calidad de datos:

- Detección de registros duplicados.
- Detección de valores nulos.
- Validación de cantidades.
- Validación de precios.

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
│   └── processed/
│       ├── clientes_clean.csv
│       ├── productos_clean.csv
│       └── ventas_clean.csv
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

### 6. Ejecutar Validate

```bash
python src/validate/validate.py
```

## Datos

Los datos utilizados en este proyecto son ficticios y fueron
creados exclusivamente con fines educativos y de demostración.

El directorio `data/raw/` contiene los datos originales.

El directorio `data/processed/` contiene los datos generados
después del proceso de transformación.

## SQL Server

SQL Server se encuentra configurado como parte del entorno
de desarrollo del proyecto.

La integración del pipeline con SQL Server será implementada
en una versión posterior.

## Próximas versiones

- [ ] Validaciones avanzadas de calidad de datos.
- [ ] Integridad referencial.
- [ ] Sistema de logging.
- [ ] Reporte de registros rechazados.
- [ ] Carga de datos a SQL Server.
- [ ] Data Warehouse.
- [ ] Data Mart.
- [ ] Pentaho Data Integration.
- [ ] Power BI.
- [ ] Automatización del pipeline.

## Autor

Royer Michael Villegas Flores