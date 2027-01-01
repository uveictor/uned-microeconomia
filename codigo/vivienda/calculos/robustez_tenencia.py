"""La descomposición con elección de tenencia, repetida con otras decisiones (eje de ingresos)."""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from ajustes import ANYOS, REPLICAS, SEMILLA, TABLAS
from vivienda.calculos.tenencia import Datos, ajustar_niveles, medir_niveles
from vivienda.comun import cargar, cuantiles, remuestreos

VECES = REPLICAS["robustez_tenencia"]
DUENOS = "Propiedad sin hipoteca"
MEDIDAS = [(d, "elasticidad") for d in "ABC"] + [(d, "composicion") for d in "ABC"] + [
    (DUENOS, f"elasticidad_{d}") for d in "ABC"]


def variantes(df):
    corte = cuantiles(df["gasto"].to_numpy(), df["peso"].to_numpy(), [0.01, 0.99])
    con_ingreso = df[df["ingreso_intervalo"].between(1000, 9000)]    # sin el intervalo abierto
    return {
        "Base": (df, {}),
        "Sin el cuadrado de los recursos": (df, {"lineal": True}),
        "Sin controles": (df, {"con_controles": False}),
        "Seis regímenes": (df, {"seis": True}),
        "Sin ponderar": (df.assign(peso=1.0), {}),
        "Ingresos entre 1000 y 9000 € al mes": (con_ingreso, {}),
        "Ingresos exactos": (df.assign(ingreso_intervalo=df["ingreso"]), {}),
        "Sin el 1 % que menos gasta ni el 1 % que más": (df[df["gasto"].between(*corte)], {})}


def _variante(trabajo):
    anyo, nombre = trabajo
    df, opciones = variantes(cargar(anyo))[nombre]
    datos = Datos(df, "ingresos", **opciones)
    modelo = ajustar_niveles(datos, datos.peso)

    def medir(m, w):
        r = medir_niveles(datos, m, w)
        return [r["niveles", "Agregada", que, medida] for que, medida in MEDIDAS]

    punto = medir(modelo, datos.peso)
    replicas = np.array([medir(ajustar_niveles(datos, w, modelo), w)
                         for w in remuestreos(datos.df, VECES, SEMILLA)])
    desde, hasta = np.percentile(replicas, [2.5, 97.5], axis=0)
    return [{"anyo": anyo, "variante": nombre, "hogares": len(datos.t), "que": que, "medida": medida,
             "valor": v, "error": e, "desde": a, "hasta": b} for (que, medida), v, e, a, b in
            zip(MEDIDAS, punto, replicas.std(axis=0, ddof=1), desde, hasta)]


def main():
    trabajos = [(anyo, nombre) for anyo in ANYOS for nombre in variantes(cargar(2024))]
    with ProcessPoolExecutor(4) as procesos:
        filas = [f for parte in procesos.map(_variante, trabajos) for f in parte]
    pd.DataFrame(filas).to_csv(TABLAS / "robustez_tenencia.csv", index=False)
