"""Las hipótesis del artículo, contrastadas con las réplicas del bootstrap.

Los contrastes son de Wald: el valor estimado frente a la covarianza de las réplicas. Se guarda
también el valor p corregido por Holm dentro de cada hipótesis.
"""
import numpy as np
import pandas as pd
from scipy import stats

from ajustes import ANYOS, GUARDADAS, TABLAS
from vivienda.calculos.sistema import GRUPOS
from vivienda.comun import REGIMENES

EJES = ("monetario", "total", "ingresos")


def wald(punto, replicas, combinaciones, valor=0.0):
    """combinaciones @ punto = valor."""
    c = np.atleast_2d(np.asarray(combinaciones, float))
    diferencia = c @ punto - valor
    covarianza = np.atleast_2d(np.cov(replicas @ c.T, rowvar=False))
    chi = float(diferencia @ np.linalg.solve(covarianza, diferencia))
    return chi, len(c), stats.chi2.sf(chi, len(c))


def main():
    t = pd.read_csv(TABLAS / "tenencia.csv")
    t["clave"] = t[["modelo", "lugar", "que", "medida"]].agg("|".join, axis=1)
    s = pd.read_csv(TABLAS / "sistema.csv")
    s["clave"] = s[["definicion", "bien", "medida"]].agg("|".join, axis=1)
    filas = []
    tres = REGIMENES[:3]
    iguales = [[1, -1, 0], [1, 0, -1]]
    por_anyo = {}
    for anyo in ANYOS:
        for eje in EJES:
            p = t[(t["anyo"] == anyo) & (t["eje"] == eje)].set_index("clave")["valor"]
            r = pd.read_parquet(GUARDADAS / f"tenencia_{anyo}_{eje}.parquet").astype(float)
            por_anyo[anyo, eje] = p, r

            def anotar(hipotesis, contraste, claves, combinaciones, valor=0.0, modelo="niveles"):
                chi, gl, pv = wald(p[claves].to_numpy(), r[claves].to_numpy(), combinaciones, valor)
                estimado = p[claves].iloc[0] if len(claves) == 1 else np.nan
                filas.append({"hipotesis": hipotesis, "anyo": anyo, "eje": eje, "modelo": modelo,
                              "contraste": contraste, "estimado": estimado, "chi2": chi, "gl": gl, "p": pv})

            modelos = ("niveles", "aids") if eje == "monetario" else ("niveles",)
            for modelo in modelos:
                base = f"{modelo}|Agregada"
                anotar("H1", "Elasticidad igual en A, B y C",
                       [f"{base}|{d}|elasticidad" for d in "ABC"], iguales, modelo=modelo)
                for d in "ABC":
                    anotar("H2", f"Elasticidad igual en los tres regímenes principales, {d}",
                           [f"{base}|{g}|elasticidad_{d}" for g in tres], iguales, modelo=modelo)
                    anotar("H3", f"Margen de composición nulo, {d}", [f"{base}|{d}|composicion"], [1],
                           modelo=modelo)
                    for g in tres:
                        anotar("H4", f"Elasticidad igual a uno, {g}, {d}",
                               [f"{base}|{g}|elasticidad_{d}"], [1], 1.0, modelo)
                    anotar("H4", f"Elasticidad igual a uno, Todos, {d}", [f"{base}|{d}|elasticidad"], [1],
                           1.0, modelo)
            if eje == "monetario":
                for d in "ABC":
                    anotar("H6", f"Curvatura de los datos igual a la de la mezcla, {d}",
                           [f"aids|Agregada|{d}|cuadrado_diferencia"], [1], modelo="aids")
        p = s[s["anyo"] == anyo].set_index("clave")["valor"]
        r = pd.read_parquet(GUARDADAS / f"sistema_{anyo}.parquet").astype(float)
        for d in "BC":
            claves = [f"{d}|{g}|razon" for g in GRUPOS.values() if g != "Vivienda y suministros"]
            combinaciones = np.column_stack([np.ones(11), -np.eye(11)])
            chi, gl, pv = wald(p[claves].to_numpy(), r[claves].to_numpy(), combinaciones)
            filas.append({"hipotesis": "H5", "anyo": anyo, "eje": "propio", "modelo": "aids",
                          "contraste": f"Razón de elasticidades igual en los doce bienes, {d}/A",
                          "estimado": np.nan, "chi2": chi, "gl": gl, "p": pv})
        clave = ["A|Todos|equivalente"]
        chi, gl, pv = wald(p[clave].to_numpy(), r[clave].to_numpy(), [1], 1.0)
        filas.append({"hipotesis": "H2", "anyo": anyo, "eje": "propio", "modelo": "aids",
                      "contraste": "Múltiplo equivalente del imputado igual a uno",
                      "estimado": p[clave[0]], "chi2": chi, "gl": gl, "p": pv})

    # Entre años: muestras tratadas como independientes, aunque la mitad de los hogares repite
    for eje in EJES:
        (p1, r1), (p2, r2) = por_anyo[2024, eje], por_anyo[2025, eje]
        for que, medida in [(d, "elasticidad") for d in "ABC"] + [(d, "composicion") for d in "ABC"]:
            clave = f"niveles|Agregada|{que}|{medida}"
            diferencia = p2[clave] - p1[clave]
            chi = diferencia ** 2 / (r1[clave].var() + r2[clave].var())
            filas.append({"hipotesis": "Años", "anyo": "2024-2025", "eje": eje, "modelo": "niveles",
                          "contraste": f"{medida} igual en 2024 y 2025, {que}", "estimado": diferencia,
                          "chi2": chi, "gl": 1, "p": stats.chi2.sf(chi, 1)})
    tabla = pd.DataFrame(filas)
    tabla["p_holm"] = tabla.groupby("hipotesis")["p"].transform(holm)
    tabla.to_csv(TABLAS / "hipotesis.csv", index=False)


def holm(p):
    orden = np.argsort(p.to_numpy())
    corregido = np.maximum.accumulate(p.to_numpy()[orden] * (len(p) - np.arange(len(p))))
    salida = np.empty(len(p))
    salida[orden] = np.minimum(corregido, 1)
    return pd.Series(salida, index=p.index)
