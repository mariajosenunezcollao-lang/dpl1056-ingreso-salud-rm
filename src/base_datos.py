"""Genera la base de datos SQLite del análisis a partir de los respaldos de data/.

Uso (desde la raíz del repositorio):
    python src/base_datos.py

Crea data/analisis.db con cuatro tablas:
    paises             Indicadores 2023 del Banco Mundial por país.
    puntos_salud       Puntos de salud de OpenStreetMap en la Región Metropolitana.
    resumen_ingreso    Esperanza de vida por grupo de ingreso (P1).
    puntos_por_comuna  Puntos de salud por comuna y tipo (P2).

Cada tabla se reemplaza completa en cada ejecución: correrlo dos veces no duplica filas.
"""
import sqlite3
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
DATA = RAIZ / "data"
BASE = DATA / "analisis.db"

ORDEN_INGRESO = ["Bajo", "Medio bajo", "Medio alto", "Alto"]

# Mismas correcciones de nombres de comuna que el notebook (sección 2)
CORRECCIONES = {
    "Peñalolen": "Peñalolén", "San Joaquin": "San Joaquín", "San Jaoquín": "San Joaquín",
    "Conchali": "Conchalí", "Curacavi": "Curacaví", "Maipu": "Maipú",
    "IsLa De Maipo": "Isla de Maipo", "Isla De Maipo": "Isla de Maipo",
    "renca": "Renca", "santiago": "Santiago",
    "Avenida Presidente Balmaceda": None,  # es una calle, no una comuna
    "Hospital": None,                      # es un tipo de lugar, no una comuna
}


def cargar_paises(ruta=DATA / "wdi_global_respaldo.csv"):
    """Lee el respaldo WDI y deja solo países con los tres indicadores y grupo de ingreso."""
    wdi = pd.read_csv(ruta)
    completos = wdi.dropna(subset=["esperanza_vida", "pib_pc_ppa", "poblacion"])
    return completos[completos["ingreso"].isin(ORDEN_INGRESO)].reset_index(drop=True)


def cargar_puntos(ruta=DATA / "osm_rm_respaldo.csv"):
    """Lee el respaldo OSM, quita repetidos por ID y normaliza el nombre de la comuna."""
    osm = pd.read_csv(ruta).dropna(subset=["lat", "lon"])
    osm = osm.drop_duplicates(subset=["osm_tipo", "osm_id"]).copy()
    osm["comuna"] = osm["comuna_dir"].str.strip().replace(CORRECCIONES)
    return osm.reset_index(drop=True)


def resumir_ingreso(paises):
    """Cantidad de países y esperanza de vida (mediana, mínimo, máximo) por grupo de ingreso."""
    resumen = (paises.groupby("ingreso")["esperanza_vida"]
                     .agg(paises="count", mediana="median", minimo="min", maximo="max")
                     .reindex(ORDEN_INGRESO).round(1).reset_index())
    return resumen


def resumir_comunas(puntos):
    """Puntos de salud por comuna y tipo (solo registros que declaran comuna)."""
    return (puntos.dropna(subset=["comuna"])
                  .groupby(["comuna", "tipo"]).size().reset_index(name="puntos")
                  .sort_values(["puntos", "comuna"], ascending=[False, True]))


def guardar(tablas, ruta=BASE):
    """Escribe cada DataFrame como tabla; if_exists='replace' evita duplicar al repetir."""
    with sqlite3.connect(ruta) as conexion:
        for nombre, df in tablas.items():
            df.to_sql(nombre, conexion, if_exists="replace", index=False)


def main():
    paises = cargar_paises()
    puntos = cargar_puntos()
    tablas = {
        "paises": paises,
        "puntos_salud": puntos,
        "resumen_ingreso": resumir_ingreso(paises),
        "puntos_por_comuna": resumir_comunas(puntos),
    }
    guardar(tablas)
    for nombre, df in tablas.items():
        print(f"{nombre}: {len(df)} filas")
    print(f"Base de datos lista: {BASE.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
