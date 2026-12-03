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
