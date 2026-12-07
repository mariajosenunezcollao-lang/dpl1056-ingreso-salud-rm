# Ingreso, esperanza de vida y puntos de salud en la RM

**Big Idea:** los países con mayor ingreso viven más años, pero el ingreso no lo explica todo; y en la Región Metropolitana los puntos de salud registrados se concentran en pocas comunas, lo que no equivale a mejor acceso.

## Preguntas

1. ¿Cómo se relacionan el ingreso de un país y su esperanza de vida (2023)? (Banco Mundial)
2. ¿Dónde se concentran los puntos de salud registrados en OpenStreetMap en la Región Metropolitana? (OpenStreetMap)

## Hallazgos

### 1. A mayor grupo de ingreso, más años de vida: 17,7 años separan a los países de ingreso alto y bajo

![Curvas de densidad de la esperanza de vida por grupo de ingreso: las curvas se desplazan a la derecha a medida que sube el ingreso, con superposición entre grupos](figures/b1_esperanza_vida_por_ingreso.png)

La mediana sube en cada grupo (63,6 → 67,5 → 74,0 → 81,3 años), pero los grupos se superponen: algunos países de ingreso medio superan a otros de ingreso alto.

### 2. El PIB per cápita y la esperanza de vida se asocian fuertemente (r = 0,86 en escala logarítmica)

![Dispersión del PIB per cápita en escala logarítmica contra la esperanza de vida, 197 países en 2023: los puntos forman una nube creciente](figures/b2_pib_esperanza_vida.png)

Las diferencias de ingreso pesan más entre países pobres. Es una correlación: no demuestra que el PIB cause por sí solo una vida más larga. Chile: 81,2 años con un PIB per cápita de 29.600 USD PPA.

### 3. Tres comunas concentran casi un tercio de los puntos de salud registrados en OSM

![Barras horizontales con las 10 comunas con más puntos de salud registrados: Providencia, Las Condes y Santiago encabezan, con predominio de farmacias](figures/b4_ranking_comunas.png)

Providencia, Las Condes y Santiago suman el 31,8 % de los registros que declaran comuna. Más puntos registrados no equivale a mejor acceso: el 47 % de los registros no informa comuna y faltan población y distancias.

## Cómo reproducir

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mariajosenunezcollao-lang/dpl1056-ingreso-salud-rm/blob/main/notebooks/e1_analisis.ipynb)

**En Colab:** abra la insignia y ejecute *Entorno de ejecución → Reiniciar y ejecutar todo*. El notebook consulta las APIs; si no responden, lee los respaldos de `data/` desde GitHub. La última celda descarga `figures.zip`.

**En su computador:**

```bash
git clone https://github.com/mariajosenunezcollao-lang/dpl1056-ingreso-salud-rm.git
cd dpl1056-ingreso-salud-rm
pip install -r requirements.txt
jupyter notebook notebooks/e1_analisis.ipynb   # análisis y figuras
python src/base_datos.py                       # base SQLite data/analisis.db
```

Dependencias (versiones en `requirements.txt`): requests, pandas, numpy, matplotlib, seaborn y plotly; `kaleido` es opcional para exportar el ranking en PNG.

## Estructura

| Carpeta o archivo | Contenido |
|---|---|
| `notebooks/` | `e1_analisis.ipynb`: análisis completo, sin salidas |
| `figures/` | Figuras exportadas por el notebook (PNG y HTML interactivos) |
| `data/` | Respaldos CSV, base SQLite `analisis.db` y `README.md` con fuente, licencia y fecha |
| `src/` | `base_datos.py`: genera la base SQLite desde los respaldos |
| `requirements.txt` | Bibliotecas con versión fija |
| `LICENSE` | Licencia MIT del código |

## Fuentes y licencias

| Fuente | Datos | Licencia |
|---|---|---|
| Banco Mundial, World Development Indicators (API v2) | Esperanza de vida, PIB per cápita PPA, población y grupo de ingreso, 2023 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| © colaboradores de OpenStreetMap, vía API Overpass | Farmacias, hospitales, clínicas y consultas médicas de la RM | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/) |

El código del repositorio se publica bajo licencia MIT (`LICENSE`); los datos conservan la licencia de su fuente.

## Equipo, contribuciones y uso de IA

| Integrante | Usuario GitHub | Rol | Pull requests principales |
|---|---|---|---|
| María José Núñez Collao | [@mariajosenunezcollao-lang](https://github.com/mariajosenunezcollao-lang) | Estructura del repositorio, reproducibilidad y base de datos | #4 notebook reproducible y figuras · #6 base SQLite · #7 README |
| _(integrante 2 completa su fila)_ | | | |
| _(integrante 3 completa su fila)_ | | | |

**Uso de IA generativa.** Se usó Claude (Anthropic), en Claude Code, como asistente para: configurar Git y GitHub CLI, proponer la estructura del repositorio, adaptar el notebook para leer los respaldos desde GitHub y exportar las figuras, escribir el script de la base SQLite y redactar borradores del README y de las descripciones de issues y pull requests. Los commits que tuvieron esa asistencia lo indican con `Co-Authored-By`. El análisis, las preguntas y las conclusiones provienen de la Entrega 1 del equipo; cada integrante revisó y puede explicar el código que integró.
