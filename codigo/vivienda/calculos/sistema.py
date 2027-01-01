"""El sistema casi ideal con los 13 grupos de gasto: curvas de Engel a precios dados.

Con un solo corte transversal por año no hay variación de precios que permita estimar los efectos
precio. Lo que sí se puede contrastar es la parte del sistema que depende del gasto:

- la agregación de Engel, que se cumple con cualquier definición coherente;
- la proposición 1: al quitar una imputación, las elasticidades de los demás bienes cambian todas en
  la misma proporción;
- cuánto alquiler habría que imputar para que un propietario gaste como un inquilino.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from ajustes import ANYOS, GUARDADAS, REPLICAS, SEMILLA, TABLAS
from vivienda.calculos.estimar import controles, mcp
from vivienda.comun import cargar, remuestreos

GRUPOS = {"g01": "Alimentos", "g02": "Alcohol y tabaco", "g03": "Vestido y calzado",
          "vivienda": "Vivienda y suministros", "g05": "Mobiliario y hogar", "g06": "Sanidad",
          "g07": "Transporte", "g08": "Comunicaciones", "g09": "Ocio y cultura", "g10": "Enseñanza",
          "g11": "Restaurantes y hoteles", "g12": "Seguros y finanzas", "g13": "Cuidado personal y otros"}
LETRAS = {"A": "", "B": "_b", "C": "_c"}
VECES = REPLICAS["sistema"]


class Datos:
    def __init__(self, df):
        self.df, self.peso, self.z = df, df["peso"].to_numpy(), controles(df).to_numpy()
        self.x, self.cuotas = {}, {}
        for d, letra in LETRAS.items():
            gasto = df[f"gasto{letra}"]
            self.x[d] = np.log((gasto / df["uc"]).to_numpy())
            columnas = [f"vivienda{letra}" if g == "vivienda" else g for g in GRUPOS]
            self.cuotas[d] = df[columnas].div(gasto, axis=0).to_numpy()
        self.propietario = df["tenencia"].isin(["1", "2"]).to_numpy()
        self.inquilino = (df["tenencia"] == "3").to_numpy()
        self.real, self.monetario = df["vivienda_c"].to_numpy(), df["gasto_c"].to_numpy()
        self.imputado = (df["gasto"] - df["gasto_c"]).to_numpy()
        self.uc = df["uc"].to_numpy()


def equivalente(datos, w, vueltas=60):
    """Múltiplo del alquiler imputado con el que un propietario y un inquilino con las mismas
    características y el mismo gasto dedican la misma cuota a la vivienda."""
    filas = datos.propietario | datos.inquilino
    z, dueno, w = datos.z[filas], datos.propietario[filas].astype(float), w[filas]
    z = z[:, (z * w[:, None] != 0).any(axis=0)]
    real, monetario = datos.real[filas], datos.monetario[filas]
    imputado, uc = datos.imputado[filas], datos.uc[filas]

    def ventaja(multiplo):
        vale = np.where(dueno > 0, multiplo, 1.0) * imputado
        gasto = monetario + vale
        x = np.column_stack([z, np.log(gasto / uc), dueno])
        return mcp(x, (real + vale) / gasto, w)[-1]

    abajo, arriba = 0.0, 3.0
    for _ in range(vueltas):
        medio = (abajo + arriba) / 2
        abajo, arriba = (medio, arriba) if ventaja(medio) < 0 else (abajo, medio)
        if arriba - abajo < 1e-5:
            break
    return medio


def medir(datos, w):
    r, elasticidad = {}, {}
    for d in LETRAS:
        x = np.column_stack([datos.z, datos.x[d] - np.average(datos.x[d], weights=w)])
        x = x[:, (x * w[:, None] != 0).any(axis=0)]
        beta = mcp(x, datos.cuotas[d], w)[-1]
        cuota = w @ datos.cuotas[d] / w.sum()
        elasticidad[d] = 1 + beta / cuota
        for g, e, c in zip(GRUPOS.values(), elasticidad[d], cuota):
            r[d, g, "elasticidad"], r[d, g, "cuota"] = e, c
        r[d, "Todos", "agregacion_engel"] = cuota @ elasticidad[d]
    otros = [i for i, g in enumerate(GRUPOS) if g != "vivienda"]
    for d in "BC":
        razon = elasticidad[d][otros] / elasticidad["A"][otros]
        # El factor común que mejor explica las doce, por mínimos cuadrados
        comun = (elasticidad[d][otros] @ elasticidad["A"][otros]) / (elasticidad["A"][otros] ** 2).sum()
        r[d, "Todos", "factor_comun"] = comun
        nombres = list(GRUPOS.values())
        for i, valor in zip(otros, razon):
            r[d, nombres[i], "razon"] = valor
            r[d, nombres[i], "desvio"] = valor - comun
    r["A", "Todos", "equivalente"] = equivalente(datos, w)
    return r


def _replicas(trabajo):
    anyo, semilla, cuantas = trabajo
    datos = Datos(cargar(anyo))
    return [list(medir(datos, w).values()) for w in remuestreos(datos.df, cuantas, semilla)]


def main():
    tablas = []
    with ProcessPoolExecutor(4) as procesos:
        for anyo in ANYOS:
            datos = Datos(cargar(anyo))
            punto = medir(datos, datos.peso)
            trabajos = [(anyo, SEMILLA + i, VECES // 8) for i in range(8)]
            replicas = np.array([f for parte in procesos.map(_replicas, trabajos) for f in parte])
            tabla = pd.DataFrame(list(punto), columns=["definicion", "bien", "medida"])
            tabla.insert(0, "anyo", anyo)
            tabla["valor"], tabla["error"] = list(punto.values()), replicas.std(axis=0, ddof=1)
            tabla["desde"], tabla["hasta"] = np.percentile(replicas, [2.5, 97.5], axis=0)
            tablas.append(tabla)
            destino = GUARDADAS
            destino.mkdir(exist_ok=True)
            pd.DataFrame(replicas, columns=["|".join(k) for k in punto]).to_parquet(
                destino / f"sistema_{anyo}.parquet")
    pd.concat(tablas).to_csv(TABLAS / "sistema.csv", index=False)
