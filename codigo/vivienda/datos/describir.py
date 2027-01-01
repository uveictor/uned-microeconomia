"""Medias ponderadas por tenencia y alquileres imputados por quintil."""
import numpy as np
import pandas as pd

from ajustes import ANYOS, TABLAS
from vivienda.comun import REGIMENES, cargar, quintil

MEDIAS = {"gasto": "gasto", "gasto_monetario": "gasto_monetario", "imputado": "imputado",
          "cuota_a": "cuota_a", "cuota_b": "cuota_b", "cuota_c": "cuota_c", "ingreso": "ingreso_intervalo",
          "edad": "edad", "miembros": "miembros", "superficie": "superficie"}


def medias(df):
    return {nombre: np.average(df[c].fillna(df[c].mean()), weights=df["peso"])
            for nombre, c in MEDIAS.items()}


def main():
    tenencias, imputados = [], []
    for anyo in ANYOS:
        df = cargar(anyo)
        df["cuota_c"] = df["vivienda_c"] / df["gasto_c"]
        for grupo in ("Todos", *REGIMENES):
            parte = df if grupo == "Todos" else df[df["grupo"] == grupo]
            tenencias.append({"anyo": anyo, "grupo": grupo, "muestra": len(parte),
                              "peso_poblacion": parte["peso"].sum() / df["peso"].sum(), **medias(parte)})
        for orden in ("gasto_monetario", "gasto"):
            q = quintil(df[orden].to_numpy(), df["peso"].to_numpy())
            for k in range(5):
                parte = df[q == k]
                w = parte["peso"]
                imputados.append({
                    "anyo": anyo, "quintiles_de": orden, "quintil": k + 1,
                    "imputado_principal": np.average(parte["imputado"], weights=w),
                    "imputado_otras": np.average(parte["imputado_otras"], weights=w),
                    "con_otra_vivienda": np.average(parte["imputado_otras"] > 0, weights=w),
                    "gasto": np.average(parte["gasto"], weights=w)})
    pd.DataFrame(tenencias).to_csv(TABLAS / "descriptivos.csv", index=False)
    pd.DataFrame(imputados).to_csv(TABLAS / "imputado_por_quintil.csv", index=False)
