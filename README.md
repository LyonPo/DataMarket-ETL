# DataMarket ETL

Pipeline ETL desarrollado con Python, Pandas y SQL Server para la extracción, transformación, validación y carga de datos de una empresa comercial ficticia.

El proyecto simula un escenario de integración y procesamiento de datos de clientes, productos y ventas, aplicando principios de Data Engineering y controles de calidad de datos.

---

## Versión

**v2.0.0**

---

## Objetivo

Desarrollar un pipeline de Data Engineering capaz de procesar información comercial proveniente de archivos CSV y cargar los datos validados en SQL Server.

En esta versión el pipeline implementa las siguientes etapas:

- Extracción de datos.
- Transformación y limpieza.
- Validación y Data Quality.
- Separación de registros válidos y rechazados.
- Cuarentena de datos problemáticos.
- Carga de datos validados hacia SQL Server.
- Uso de tablas de staging.
- Carga hacia tablas finales.
- Manejo de transacciones.
- Re-ejecución segura del proceso.

---

## Arquitectura

```text
                         DATA MARKET ETL
                                │
                                ▼
                         CSV / RAW DATA
                                │
                                ▼
                             EXTRACT
                                │
                                ▼
                            TRANSFORM
                                │
                                ▼
                          DATA QUALITY
                         /             \
                        /               \
                       ▼                 ▼
                 VALIDATED          QUARANTINE
                 10 + 10 + 10        Rechazados
                       │
                       ▼
                      LOAD
                       │
                       ▼
                  SQL SERVER
                       │
                       ▼
                    STAGING
                 /      |      \
                /       |       \
               ▼        ▼        ▼
          clientes  productos  ventas
               │        │        │
               └────────┼────────┘
                        ▼
                  TABLAS FINALES

## Tecnologías

- Python
- Pandas
- Pytest
- pyodbc
- SQL Server
- SQL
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

Los archivos originales se encuentran en:

```text
data/raw/
```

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

Los resultados de la transformación se almacenan en:

```text
data/processed/
```

### Data Quality

La versión `v2.0.0` incorpora controles de calidad de datos antes de realizar la carga hacia SQL Server.

Clientes
Se validan:

- IDs duplicados.
- Nombres nulos.
- Campos obligatorios.

Productos
Se validan:

- IDs duplicados.
- Precios nulos.
- Precios menores o iguales a cero.
- Campos obligatorios.

Ventas
Se validan:

- IDs duplicados.
- Fechas inválidas.
- Cantidades menores o iguales a cero.
- Clientes inexistentes.
- Productos inexistentes.

### Política de duplicados

Cuando se detecta un ID duplicado:

Se conserva la primera ocurrencia.
Las ocurrencias adicionales son enviadas a cuarentena.
Se genera una advertencia durante la ejecución del proceso.

Ejemplo:

ID duplicado detectado
        │
        ├── Primera ocurrencia → VALIDATED
        │
        └── Ocurrencia adicional → QUARANTINE

Esta estrategia permite conservar un registro válido sin eliminar silenciosamente información duplicada.

### Validated

Los registros que cumplen todas las reglas de calidad son almacenados en:

data/validated/

Archivos generados:

- `clientes_valid.csv`
- `productos_valid.csv`
- `ventas_valid.csv`

Resultado actual:

```text
Clientes validados:    10
Productos validados:   10
Ventas validadas:      10
```

## Quarantine

Los registros que no cumplen las reglas de calidad se almacenan en:

```text
data/quarantine/
```

Archivos generados:

- `clientes_rejected.csv`
- `productos_rejected.csv`
- `ventas_rejected.csv`

Esto permite conservar los registros problemáticos sin eliminarlos
de forma definitiva.

Resultado actual:

```text
Clientes rechazados:    2
Productos rechazados:   3
Ventas rechazadas:      6
```

## Pruebas automáticas

El proyecto utiliza **Pytest** para comprobar el comportamiento
del proceso de Data Quality.

Las pruebas verifican, entre otros aspectos:

- Cantidad de registros rechazados.
- Detección de clientes inexistentes.
- Comportamiento de las reglas de validación.

Ejecutar las pruebas:

```bash
pytest
```

Resultado esperado:

```text
4 passed
```

## SQL Server

A partir de esta **versión v2.0.0**, el pipeline incorpora SQL Server como sistema de almacenamiento.

La base de datos utilizada es:

```text
DataMarket
```

Tablas finales

```text
clientes
productos
ventas
```

Tablas de staging

```text
staging_clientes
staging_productos
staging_ventas
```

### Modelo de datos

clientes
   │
   │ cliente_id
   ▼
ventas
   ▲
   │ producto_id
   │
productos

La tabla ventas utiliza claves foráneas para mantener la integridad referencial con:

- clientes
- productos

### Proceso de carga

La carga hacia SQL Server se realiza mediante Python y pyodbc.

El proceso utiliza los archivos de:

```text
data/validated/
```

y los carga inicialmente a las tablas de staging:

```text
clientes_valid.csv
        ↓
staging_clientes

productos_valid.csv
        ↓
staging_productos

ventas_valid.csv
        ↓
staging_ventas
```

Posteriormente los datos son cargados desde staging hacia las tablas finales.

```text
STAGING
   ↓
TABLAS FINALES
```

### Transacciones

La carga hacia las tablas finales utiliza transacciones SQL.

Si todas las operaciones son correctas:

```text
COMMIT
```

Si ocurre un error:

```text
ROLLBACK
```

Esto evita dejar la base de datos en un estado parcialmente cargado.

### Re-ejecución

El pipeline utiliza una estrategia de full refresh controlado.

Las tablas finales son limpiadas antes de realizar una nueva carga.

Esto permite ejecutar nuevamente:

```text
python src/load/load.py
```

sin generar duplicados por ejecuciones anteriores.

Resultado comprobado:

```text
Primera ejecución:
Clientes:   10
Productos:  10
Ventas:     10

Segunda ejecución:
Clientes:   10
Productos:  10
Ventas:     10
```

## Estructura del proyecto

```text
DataMarket-ETL/
│
├── data/
│   │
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
│   ├── validated/
│   │   ├── clientes_valid.csv
│   │   ├── productos_valid.csv
│   │   └── ventas_valid.csv
│   │
│   └── quarantine/
│       ├── clientes_rejected.csv
│       ├── productos_rejected.csv
│       └── ventas_rejected.csv
│
├── src/
│   │
│   ├── extract/
│   │   └── extract.py
│   │
│   ├── transform/
│   │   └── transform.py
│   │
│   ├── validate/
│   │   └── validate.py
│   │
│   └── load/
│       └── load.py
│
├── sql/
│   ├── 01_create_database.sql
│   ├── 02_create_tables.sql
│   ├── 03_create_staging.sql
│   └── 04_load_final_tables.sql
│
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

Este proceso genera:

```text
data/validated/
data/quarantine/
```

### 7. Ejecutar pruebas

```bash
pytest
```

8. Ejecutar carga hacia SQL Server

```text
python src/load/load.py
```

El proceso realiza:

```text
Validated
    ↓
Staging
    ↓
Tablas finales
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


## Evolución del proyecto

| Versión | Funcionalidad |
|---|---|
| **v1.0.0** | Extract + Transform + Validate básico |
| **v1.1.0** | Data Quality + Quarantine + Tests |
| **Post v1.1.0** | Mejora del manejo de duplicados y advertencias |
| **v2.0.0** | Integración con SQL Server + Staging + Carga final |

## Próximas versiones

- [ ] Sistema de logging.
- [ ] Sistema de logging.
- [ ] Pipeline maestro automatizado.
- [ ] Métricas del pipeline.
- [ ] Tests adicionales para el proceso de carga.
- [ ] Tablas dimensionales.
- [ ] Data Warehouse.
- [ ] Data Mart.
- [ ] Pentaho Data Integration.
- [ ] Power BI.
- [ ] Automatización del pipeline.
- [ ] Orquestación del ETL.


## Autor

Royer Michael Villegas Flores