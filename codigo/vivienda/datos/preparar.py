"""Descarga la EPF 2024 y 2025 y deja una fila por hogar en data/processed/hogares.parquet.

La descarga la hace la librería datos_publicos. Los microdatos no se suben al repositorio.
"""
import numpy as np
import pandas as pd
from datos_publicos import INE

from ajustes import ANYOS, HOGARES, TABLAS

TENENCIAS = {"1": "Propiedad sin hipoteca", "2": "Propiedad con hipoteca", "3": "Alquiler",
             "4": "Alquiler reducido", "5": "Cesión semigratuita", "6": "Cesión gratuita"}
# Para las regresiones, los tres regímenes pequeños van juntos
GRUPOS = {"1": "Propiedad sin hipoteca", "2": "Propiedad con hipoteca", "3": "Alquiler",
          "4": "Alquiler reducido o cesión", "5": "Alquiler reducido o cesión",
          "6": "Alquiler reducido o cesión"}

# Punto medio de los intervalos de ingresos (INTERIN). El último es abierto
INGRESOS = {1: 350, 2: 750, 3: 1250, 4: 1750, 5: 2250, 6: 2750, 7: 4000, 8: 6000, 9: 8000, 10: 11000}

COLUMNAS = ["NUMERO", "FACTOR", "REGTEN", "CCAA", "TAMAMU", "NMIEMB", "NMIEM2", "UC2", "EDADSP",
            "SEXOSP", "ESTUDREDSP", "SITUREDSP", "SUPERF", "NUMOCUP", "GASTOT", "GASTMON",
            "GASTOTGR04", "IMPEXAC", "INTERIN", "VALOREST", "ZONARES", "TIPOEDIF", "NHABIT", "ANNOCON"]


def leer(anyo, ine):
    """Una fila por hogar, en euros anuales del hogar (sin elevar)."""
    hogares = ine.encuesta("EPF", anyo, "hogar").datos(COLUMNAS).set_index("NUMERO")
    gastos = ine.encuesta("EPF", anyo, "gastos").datos(["NUMERO", "CODIGO", "GASTO"])
    assert hogares.index.is_unique
    assert not gastos.duplicated(["NUMERO", "CODIGO"]).any()

    vivienda = gastos[gastos["CODIGO"].str.startswith("04")]
    vivienda = vivienda.pivot(index="NUMERO", columns="CODIGO", values="GASTO")
    vivienda = vivienda.reindex(hogares.index).fillna(0)

    # Los importes vienen multiplicados por FACTOR: se dividen una sola vez
    factor = hogares["FACTOR"]
    euros = vivienda.div(factor, axis=0)

    def suma(*prefijos):
        return euros[[c for c in euros if c.startswith(prefijos)]].sum(axis=1)

    df = pd.DataFrame({
        "anyo": anyo, "peso": factor, "tenencia": hogares["REGTEN"],
        "gasto": hogares["GASTOT"] / factor, "gasto_monetario": hogares["GASTMON"] / factor,
        "vivienda": suma("04"), "imputado": suma("04210"), "imputado_cedida": suma("04222"),
        "imputado_otras": suma("04221", "04223"), "alquiler_principal": suma("04110"),
        "servicios": suma("041", "042"), "suministros": suma("044", "045"),
        "ccaa": hogares["CCAA"], "municipio": hogares["TAMAMU"], "miembros": hogares["NMIEMB"],
        "menores": hogares["NMIEM2"], "uc": hogares["UC2"], "edad": hogares["EDADSP"].astype(int),
        "mujer": (hogares["SEXOSP"] == "6").astype(int), "estudios": hogares["ESTUDREDSP"],
        "activo": (hogares["SITUREDSP"] == "1").astype(int), "ocupados": hogares["NUMOCUP"],
        "superficie": hogares["SUPERF"].astype(float),
        "ingreso": pd.to_numeric(hogares["IMPEXAC"]),
        "ingreso_intervalo": pd.to_numeric(hogares["INTERIN"]).map(INGRESOS),
        # Lo que el hogar cree que vale su vivienda. Solo en propiedad y cesión; negativo si no contesta
        "valor": pd.to_numeric(hogares["VALOREST"]).where(lambda v: v > 0),
        "zona": hogares["ZONARES"], "edificio": hogares["TIPOEDIF"],
        "habitaciones": hogares["NHABIT"], "construccion": hogares["ANNOCON"]})
    grupos = gastos.assign(grupo="g" + gastos["CODIGO"].str[:2])
    grupos = grupos.pivot_table(index="NUMERO", columns="grupo", values="GASTO", aggfunc="sum")
    df = df.join(grupos.reindex(hogares.index).fillna(0).div(factor, axis=0))   # g01 ... g13
    for columna in ("miembros", "menores", "uc", "ocupados"):
        df[columna] = pd.to_numeric(df[columna])

    todo = df["imputado"] + df["imputado_cedida"] + df["imputado_otras"]
    assert (todo - suma("042")).abs().max() < 0.01, "hay un alquiler imputado sin clasificar"
    assert (df["vivienda"] - todo).min() > -0.01, "se imputa más alquiler que gasto en vivienda"
    grupo04 = hogares["GASTOTGR04"] / factor
    assert (df["vivienda"] - grupo04).abs().max() < 0.01, "el grupo 04 no cuadra"
    total = gastos.groupby("NUMERO")["GASTO"].sum() / factor
    assert (df["gasto"] - total).abs().max() < 0.01, "el gasto total no cuadra"
    return df.reset_index(names="numero")


def definiciones(df):
    """Cuotas de vivienda según lo que se cuente como gasto.

    A: el grupo 04 entero, como lo publica el INE
    B: sin el alquiler imputado de la vivienda principal en propiedad (04210)
    C: sin ningún alquiler imputado, tampoco el de segundas viviendas ni el de las cedidas (042)
    """
    df = df.copy()
    df["gasto_b"] = df["gasto"] - df["imputado"]
    df["vivienda_b"] = (df["vivienda"] - df["imputado"]).clip(lower=0)
    todo = df["imputado"] + df["imputado_cedida"] + df["imputado_otras"]
    df["gasto_c"] = df["gasto"] - todo
    df["vivienda_c"] = (df["vivienda"] - todo).clip(lower=0)
    df["cuota_a"] = df["vivienda"] / df["gasto"]
    df["cuota_b"] = df["vivienda_b"] / df["gasto_b"]
    df["grupo"] = df["tenencia"].map(GRUPOS)
    return df


def main():
    ine = INE()
    todos = pd.concat([leer(anyo, ine) for anyo in ANYOS], ignore_index=True)

    auditoria = []
    validos = (todos["gasto_monetario"] > 0) & (todos["gasto"] - todos["imputado"] > 0)
    for anyo, df in todos.groupby("anyo"):
        peso = df["peso"]
        auditoria.append({
            "anyo": anyo, "hogares": len(df), "excluidos": int((~validos[df.index]).sum()),
            "hogares_representados": peso.sum(),
            "gasto_medio": np.average(df["gasto"], weights=peso),
            "cuota_agregada_vivienda": (df["vivienda"] * peso).sum() / (df["gasto"] * peso).sum(),
            "sin_ingreso_exacto": int(df["ingreso"].isna().sum())})
    TABLAS.mkdir(parents=True, exist_ok=True)
    auditoria = pd.DataFrame(auditoria)
    auditoria.to_csv(TABLAS / "auditoria.csv", index=False)
    print(auditoria.to_string())

    HOGARES.parent.mkdir(parents=True, exist_ok=True)
    definiciones(todos[validos]).to_parquet(HOGARES, index=False)
