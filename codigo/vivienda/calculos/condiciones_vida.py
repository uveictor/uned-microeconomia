"""¿Exageran más el alquiler de su casa los propietarios que más ingresan? El suelo del rango, con otra encuesta.

La Encuesta de Condiciones de Vida pregunta a los propietarios cuánto pagarían de alquiler por su casa, y a los
inquilinos cuánto pagan. Los microdatos traen la opinión hasta 2020. Se compara cuánto crece cada alquiler con
los ingresos entre viviendas parecidas. Si creciera más la opinión, habría exageración o casas mejores.

Un hogar puede repetir hasta cuatro años. Los años de cada serie van de cuatro en cuatro para no contarlo dos veces.
Las reglas se escribieron antes de calcular, en la issue 9 del repositorio.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from datos_publicos import INE

from ajustes import ANYOS_CONDICIONES, CONTRATO_RECIENTE, REPLICAS, SEMILLA, TABLAS
from vivienda.comun import intervalo

SERIES = {anyo: tuple(range(anyo, 2021, 4)) for anyo in (2008, 2005, 2006, 2007)}    # la de 2008 es la principal
CELDA = ["anyo", "comunidad", "urbanizacion", "tipo", "habitaciones"]
VECES = REPLICAS["condiciones_vida"]


def leer(anyo):
    """Una fila por hogar, con lo que cree que pagaría (propietarios) o lo que paga (inquilinos a precio de mercado)."""
    ine = INE()
    if anyo >= 2016:
        ficheros = "Th", "Td"
    else:    # de 2009 a 2012 hay dos versiones: la revisada se llama datos_
        nombre = (f"datos_{anyo}: " if 2009 <= anyo <= 2012 else "") + f"esudb{anyo % 100:02d}"
        ficheros = nombre + "h", nombre + "d"
    h, d = (ine.encuesta("ECV", anyo, f).datos().rename(columns=str.upper) for f in ficheros)
    h = h.set_index(pd.to_numeric(h["HB030"]))
    d = d.set_index(pd.to_numeric(d["DB030"])).reindex(h.index)
    n = h[[c for c in h if c.startswith(("HH0", "HX", "HY020"))]].apply(pd.to_numeric, errors="coerce")
    duenos = n["HH021"].isin([1, 2]) if "HH021" in n else n["HH020"] == 1
    inquilinos = n["HH021"] == 3 if "HH021" in n else n["HH020"] == 2
    df = pd.DataFrame({
        "anyo": anyo, "dueno": duenos, "alquiler": n["HH061"].where(duenos, n["HH060"]),
        "ingresos": n["HY020"] / n["HX240"], "miembros": n["HX040"].clip(upper=5), "tipo": n["HH010"],
        "habitaciones": n["HH030"], "contrato": n["HH031"] if "HH031" in n else np.nan,
        "peso": pd.to_numeric(d["DB090"]), "comunidad": d["DB040"], "urbanizacion": d["DB100"]})
    df = df[(duenos | inquilinos) & (df[["alquiler", "ingresos", "peso"]] > 0).all(axis=1)]
    return df.dropna(subset=[*CELDA, "miembros"]).reset_index(drop=True)


def pendientes(df):
    """Una función que, dados unos pesos, devuelve cuánto crece cada alquiler con los ingresos."""
    dueno, ln = df["dueno"].to_numpy(float), np.log(df["ingresos"].to_numpy(float))
    ln = ln - ln.mean()
    tamano = np.column_stack([df["miembros"] == k for k in range(2, 6)]).astype(float)
    x = np.column_stack([ln, ln * dueno, dueno, tamano, tamano * dueno[:, None], np.log(df["alquiler"].to_numpy(float))])
    celda = df.groupby(CELDA).ngroup().to_numpy()

    def ajustar(w):
        total = np.bincount(celda, w)
        medias = np.column_stack([np.bincount(celda, w * c) for c in x.T]) / np.where(total > 0, total, 1)[:, None]
        z = (x - medias[celda]) * np.sqrt(w)[:, None]
        b = np.linalg.lstsq(z[:, :-1], z[:, -1], rcond=None)[0]
        return {"inquilinos": b[0], "propietarios": b[0] + b[1], "diferencia": b[1], "al_doblar": 2 ** b[1] - 1}
    return ajustar


def serie(argumentos):
    df, desde_anyo, contratos, replicas = argumentos
    q = df[df["anyo"].isin(SERIES[desde_anyo])]
    if contratos == "recientes":
        q = q[q["dueno"] | (q["anyo"] - q["contrato"] <= CONTRATO_RECIENTE)]
    q = q[q.groupby(CELDA)["dueno"].transform("nunique") == 2].reset_index(drop=True)    # celdas con los dos
    ajustar, w, n = pendientes(q), q["peso"].to_numpy(float), len(q)
    azar = np.random.default_rng(SEMILLA)
    punto = ajustar(w)
    desde, hasta = intervalo(np.array([list(ajustar(w * np.bincount(azar.integers(0, n, n), minlength=n)).values())
                                       for _ in range(replicas)]))
    return pd.DataFrame({"serie": desde_anyo, "contratos": contratos, "medida": list(punto), "valor": list(punto.values()),
                         "desde": desde, "hasta": hasta, "n_propietarios": int(q["dueno"].sum()),
                         "n_inquilinos": int((~q["dueno"]).sum())})


def main(replicas=VECES):
    with ProcessPoolExecutor(4) as procesos:
        df = pd.concat(procesos.map(leer, ANYOS_CONDICIONES), ignore_index=True)
        tablas = procesos.map(serie, [(df, s, c, replicas) for c in ("todos", "recientes") for s in SERIES])
        pd.concat(tablas).round(6).to_csv(TABLAS / "condiciones_vida.csv", index=False)
