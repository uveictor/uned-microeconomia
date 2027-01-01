"""Brecha de la cuota de vivienda entre el quintil que más gasta y el que menos.

La separa en lo que cambia dentro de cada régimen de tenencia y lo que se debe a que en cada
quintil hay más o menos propietarios. Los quintiles son los mismos para las dos definiciones.
"""
import numpy as np
import pandas as pd

from ajustes import ANYOS, TABLAS
from vivienda.comun import cargar, intervalo, quintil, remuestreos
from vivienda.datos.preparar import TENENCIAS

ORDENES = {"Gasto monetario": lambda d: d["gasto_monetario"],
           "Gasto monetario equivalente": lambda d: d["gasto_monetario"] / d["uc"],
           "Gasto total": lambda d: d["gasto"],
           "Gasto total equivalente": lambda d: d["gasto"] / d["uc"],
           "Ingresos (intervalos)": lambda d: d["ingreso_intervalo"]}


def celdas(cuota, codigo, q, peso):
    """Proporción de cada régimen y su cuota media, por quintil: dos matrices de 5 x 6."""
    celda = q * 6 + codigo
    pesos = np.bincount(celda, peso, 30).reshape(5, 6)
    sumas = np.bincount(celda, peso * cuota, 30).reshape(5, 6)
    medias = np.divide(sumas, pesos, out=np.zeros((5, 6)), where=pesos > 0)
    total = pesos.sum(axis=1, keepdims=True)
    return np.divide(pesos, total, out=np.zeros((5, 6)), where=total > 0), medias


def partes(p, m):
    """La parte de la brecha dentro de los regímenes y la de composición, por régimen."""
    dentro = (p[4] + p[0]) / 2 * (m[4] - m[0])
    composicion = (m[4] + m[0]) / 2 * (p[4] - p[0])
    return dentro, composicion


def resumen(datos, valor, peso):
    """Brecha, dentro y composición de A y de B, y lo que cambia al pasar de una a otra."""
    q = quintil(valor, peso)
    a, b = (np.array([(p * m).sum(axis=1)[4] - (p * m).sum(axis=1)[0],
                      *(parte.sum() for parte in partes(p, m))])
            for p, m in (celdas(datos[c], datos["codigo"], q, peso) for c in ("cuota_a", "cuota_b")))
    return 100 * np.concatenate([a, b, b - a])


def main():
    cuotas, detalle, brechas = [], [], []
    for anyo in ANYOS:
        df = cargar(anyo)
        datos = {"codigo": df["tenencia"].astype(int).to_numpy() - 1,
                 "cuota_a": df["cuota_a"].to_numpy(), "cuota_b": df["cuota_b"].to_numpy()}
        peso = df["peso"].to_numpy()
        valores = {nombre: orden(df).to_numpy(float) for nombre, orden in ORDENES.items()}
        q = quintil(valores["Gasto monetario"], peso)
        muestra = np.bincount(q * 6 + datos["codigo"], minlength=30).reshape(5, 6)

        for definicion, columna in (("A", "cuota_a"), ("B", "cuota_b")):
            p, m = celdas(datos[columna], datos["codigo"], q, peso)
            dentro, composicion = partes(p, m)
            for r, tenencia in enumerate(TENENCIAS.values()):
                detalle.append({"anyo": anyo, "definicion": definicion, "tenencia": tenencia,
                                "dentro_pp": 100 * dentro[r], "composicion_pp": 100 * composicion[r]})
                for k in range(5):
                    cuotas.append({"anyo": anyo, "definicion": definicion, "quintil": k + 1,
                                   "tenencia": tenencia, "hogares": muestra[k, r],
                                   "proporcion": p[k, r], "cuota": m[k, r]})
            for k in range(5):
                cuotas.append({"anyo": anyo, "definicion": definicion, "quintil": k + 1,
                               "tenencia": "Todos", "hogares": muestra[k].sum(), "proporcion": 1,
                               "cuota": (p[k] * m[k]).sum()})

        replicas = [[resumen(datos, valor, w) for valor in valores.values()]
                    for w in remuestreos(df)]
        desde, hasta = intervalo(np.array(replicas))
        nombres = [(d, parte) for d in ("A", "B", "B-A") for parte in ("brecha", "dentro", "composicion")]
        for i, (orden, valor) in enumerate(valores.items()):
            for j, (definicion, parte) in enumerate(nombres):
                brechas.append({"anyo": anyo, "quintiles_de": orden, "definicion": definicion,
                                "parte": parte, "pp": resumen(datos, valor, peso)[j],
                                "desde": desde[i, j], "hasta": hasta[i, j]})
    pd.DataFrame(cuotas).to_csv(TABLAS / "cuotas_quintil_tenencia.csv", index=False)
    pd.DataFrame(detalle).to_csv(TABLAS / "descomposicion_por_tenencia.csv", index=False)
    pd.DataFrame(brechas).to_csv(TABLAS / "descomposicion.csv", index=False)
