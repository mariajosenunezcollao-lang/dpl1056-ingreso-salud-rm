# Datos de respaldo

El notebook consulta primero las APIs. Si no responden, usa estos archivos, que se leen desde su URL «raw» de GitHub para que funcionen también en Colab.

| Archivo | Contenido | Fuente | Licencia | Fecha de descarga |
|---|---|---|---|---|
| `wdi_global_respaldo.csv` | Esperanza de vida, PIB per cápita (PPA) y población, 2023, por país | Banco Mundial, World Development Indicators (API v2) | CC BY 4.0 | 03-12-2026 |
| `osm_rm_respaldo.csv` | Farmacias, hospitales, clínicas y consultas médicas de la Región Metropolitana | © colaboradores de OpenStreetMap, vía API Overpass | ODbL 1.0 | 03-12-2026 |

## Cómo regenerarlos

Ejecute el notebook `notebooks/e1_analisis.ipynb` con conexión a internet: las funciones `wdi_desde_api()` y `osm_desde_api()` descargan los datos actualizados. Para guardarlos como nuevo respaldo:

```python
wdi.to_csv("data/wdi_global_respaldo.csv", index=False)
osm.to_csv("data/osm_rm_respaldo.csv", index=False)
```

Los nombres de lugares de OSM son establecimientos, no personas: los archivos no contienen datos personales.

## Base de datos `analisis.db` (SQLite)

Se genera desde la raíz del repositorio con un solo comando:

```bash
python src/base_datos.py
```

Lee los dos respaldos y reemplaza cada tabla completa, por lo que ejecutarlo varias veces no duplica filas.

| Tabla | Filas | Contenido |
|---|---|---|
| `paises` | 197 | Países con esperanza de vida, PIB per cápita (PPA), población y grupo de ingreso, 2023 |
| `puntos_salud` | 2.232 | Puntos de salud de OSM en la RM, con comuna normalizada |
| `resumen_ingreso` | 4 | Esperanza de vida (mediana, mínimo, máximo) por grupo de ingreso (P1) |
| `puntos_por_comuna` | 183 | Puntos de salud por comuna y tipo, solo registros con comuna (P2) |

Ejemplo de consulta:

```python
import sqlite3, pandas as pd
con = sqlite3.connect("data/analisis.db")
pd.read_sql("SELECT comuna, SUM(puntos) AS total FROM puntos_por_comuna GROUP BY comuna ORDER BY total DESC LIMIT 5", con)
```
