"""Lo que comparten la descomposición y las estimaciones."""
import numpy as np
import pandas as pd

from ajustes import HOGARES, REPLICAS, SEMILLA
from vivienda.datos.preparar import GRUPOS

REGIMENES = list(dict.fromkeys(GRUPOS.values()))


def cargar(anyo=None):
    df = pd.read_parquet(HOGARES)
    return df if anyo is None else df[df["anyo"] == anyo].reset_index(drop=True)


def cuantiles(valor, peso, cortes):
    """Cuantiles ponderados: el menor valor que acumula esa parte del peso."""
    orden = np.argsort(valor, kind="stable")
    acumulado = np.cumsum(peso[orden]) / peso.sum()
    return valor[orden][np.searchsorted(acumulado, cortes)]


def quintil(valor, peso):
    """0 el quintil que menos gasta y 4 el que más."""
    return np.searchsorted(cuantiles(valor, peso, [0.2, 0.4, 0.6, 0.8]), valor, side="left")


def media_por_celda(valor, celda, w):
    """La media ponderada de su celda para cada hogar. Las celdas sin peso se quedan con la general."""
    peso = np.bincount(celda, w)
    suma = np.bincount(celda, w * valor)
    medias = np.divide(suma, peso, out=np.full(len(peso), np.average(valor, weights=w)), where=peso > 0)
    return medias[celda]


def remuestreos(df, replicas=REPLICAS["estimar"], semilla=SEMILLA):
    """Pesos de cada réplica del bootstrap: hogares con reposición dentro de cada estrato.

    El INE no publica la sección censal ni el estrato del diseño. Como aproximación, los estratos
    son la comunidad autónoma por el tamaño del municipio.
    """
    generador = np.random.default_rng(semilla)
    grupos = df.groupby(["ccaa", "municipio"]).indices.values()
    peso = df["peso"].to_numpy()
    for _ in range(replicas):
        veces = np.zeros(len(df))
        for filas in grupos:
            veces[filas] = np.bincount(generador.integers(0, len(filas), len(filas)),
                                       minlength=len(filas))
        yield peso * veces


def intervalo(replicas):
    """Percentiles 2,5 y 97,5 de las réplicas."""
    return np.nanpercentile(replicas, [2.5, 97.5], axis=0)
