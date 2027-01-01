"""Cuatro usos de las curvas de Engel del AIDS que no necesitan precios.

- El efecto renta de una subida del alquiler, según la ecuación de Slutsky. Para un inquilino es la
  cuota por la elasticidad gasto. Para un propietario solo cuenta la parte de la vivienda que no
  posee, porque la subida también revaloriza su dotación.
- Qué forma de la curva de Engel ajusta mejor: la del LES (y la del Rotterdam), la del AIDS o la
  del QUAIDS.
- En qué presupuesto se cumple el AIDS (proposición 2): si la cuota fuera lineal en uno, qué
  curvatura tendría que verse en el otro, dado cómo crece la dotación con el gasto.
- Qué parte de eso crea la propia imputación: se repite con inquilinos, como si su alquiler fuera
  imputado, y después se sustituye por la media de viviendas parecidas.
"""
import numpy as np
import pandas as pd

from ajustes import ANYOS, REPLICAS, TABLAS
from vivienda.calculos.estimar import controles, mcp
from vivienda.calculos.sistema import LETRAS
from vivienda.calculos.tenencia import ppml
from vivienda.comun import REGIMENES, cargar, intervalo, media_por_celda, remuestreos

VECES = REPLICAS["engel"]


def efecto_renta(x, vivienda, imputado, w):
    """Con las cuotas sobre el gasto total. x lleva el logaritmo del gasto en la última columna."""
    beta = mcp(x, vivienda, w)[-1]
    cuota, propia = np.average(vivienda, weights=w), np.average(imputado, weights=w)
    elasticidad = 1 + beta / cuota
    return {"sin_dotacion": -cuota * elasticidad, "con_dotacion": -(cuota - propia) * elasticidad,
            "compensado": propia * elasticidad}


def efectos(df):
    filas = []
    for grupo in ("Todos", *REGIMENES[:3]):
        parte = (df if grupo == "Todos" else df[df["grupo"] == grupo]).reset_index(drop=True)
        x = np.column_stack([controles(parte), np.log(parte["gasto"] / parte["uc"])])
        vivienda = (parte["vivienda"] / parte["gasto"]).to_numpy()
        imputado = ((parte["vivienda"] - parte["vivienda_c"]) / parte["gasto"]).to_numpy()
        punto = efecto_renta(x, vivienda, imputado, parte["peso"].to_numpy())
        replicas = []
        for w in remuestreos(parte, VECES):
            usa = (x * w[:, None] != 0).any(axis=0)
            replicas.append(list(efecto_renta(x[:, usa], vivienda, imputado, w).values()))
        for (medida, valor), desde, hasta in zip(punto.items(), *intervalo(np.array(replicas))):
            filas.append({"grupo": grupo, "medida": medida, "valor": valor, "desde": desde, "hasta": hasta})
    return pd.DataFrame(filas)


def formas(df):
    """R² de la cuota de vivienda y ganancia de añadir cada término a la otra forma."""
    filas, w = [], df["peso"].to_numpy()
    z = controles(df).to_numpy()
    for d, letra in LETRAS.items():
        gasto = (df[f"gasto{letra}"] / df["uc"]).to_numpy()
        gasto = gasto / np.average(gasto, weights=w)
        cuota = (df[f"vivienda{letra}"] / df[f"gasto{letra}"]).to_numpy()
        ln = np.log(gasto)
        total = np.average((cuota - np.average(cuota, weights=w)) ** 2, weights=w)
        modelos = {"LES y Rotterdam": [1 / gasto], "AIDS": [ln], "QUAIDS": [ln, ln ** 2]}
        for nombre, terminos in modelos.items():
            x = np.column_stack([z, *terminos])
            b = mcp(x, cuota, w)
            media = z @ b[:z.shape[1]]
            fila = {"definicion": d, "modelo": nombre,
                    "r2": 1 - np.average((cuota - x @ b) ** 2, weights=w) / total}
            for q in (0.2, 0.5, 0.8):    # elasticidad en los percentiles del gasto, con controles medios
                g = np.quantile(gasto, q)
                nivel = np.average(media, weights=w)
                if nombre == "LES y Rotterdam":
                    prevista, pendiente = nivel + b[-1] / g, -b[-1] / g
                elif nombre == "AIDS":
                    prevista, pendiente = nivel + b[-1] * np.log(g), b[-1]
                else:
                    prevista = nivel + b[-2] * np.log(g) + b[-1] * np.log(g) ** 2
                    pendiente = b[-2] + 2 * b[-1] * np.log(g)
                fila[f"P{100 * q:.0f}"] = 1 + pendiente / prevista
            filas.append(fila)
    return pd.DataFrame(filas)


def logaritmo(v, w):
    ln = np.log(v)
    return ln - np.average(ln, weights=w)


def cuadrado(z, gasto, cuota, w):
    """Coeficiente del cuadrado del logaritmo del gasto en la cuota."""
    ln = logaritmo(gasto, w)
    return mcp(np.column_stack([z, ln, ln ** 2]), cuota, w)[-1]


def curvaturas(z, c, w):
    """Coeficiente del cuadrado del logaritmo del gasto: el de los datos y el que habría si la cuota
    fuera lineal en el otro presupuesto. c: gasto monetario, imputado y vivienda pagada, en euros por uc."""
    z = z[:, (z * w[:, None] != 0).any(axis=0)]
    monetario, imputado, pagada = c

    def recta(gasto, cuota):
        x = np.column_stack([z, logaritmo(gasto, w)])
        return x @ mcp(x, cuota, w)

    completo = monetario + imputado
    r = {"A_datos": cuadrado(z, completo, (pagada + imputado) / completo, w),
         "C_datos": cuadrado(z, monetario, pagada / monetario, w)}
    # La dotación esperada según el gasto monetario, para que su ruido no cree curvatura
    ln = logaritmo(monetario, w)
    x = np.column_stack([z, ln, ln ** 2])
    b = ppml(x, imputado, w)
    dotacion = np.exp(x @ b)
    previsto = monetario + dotacion
    cuota_a = (recta(monetario, pagada / monetario) * monetario + dotacion) / previsto
    cuota_c = (recta(completo, (pagada + imputado) / completo) * previsto - dotacion) / monetario
    r["A_si_C_lineal"] = cuadrado(z, previsto, cuota_a, w)
    r["C_si_A_lineal"] = cuadrado(z, monetario, cuota_c, w)
    r["elasticidad_dotacion"] = b[-2]
    return r


def cierre(df):
    filas = []
    for grupo in REGIMENES[:3]:
        parte = df[df["grupo"] == grupo].reset_index(drop=True)
        z, uc = controles(parte).to_numpy(), parte["uc"].to_numpy()
        c = [(v / uc).to_numpy() for v in (parte["gasto_c"], parte["gasto"] - parte["gasto_c"], parte["vivienda_c"])]
        punto = curvaturas(z, c, parte["peso"].to_numpy())
        replicas = np.array([list(curvaturas(z, c, w).values()) for w in remuestreos(parte, VECES)])
        for (medida, valor), desde, hasta in zip(punto.items(), *intervalo(replicas)):
            filas.append({"grupo": grupo, "medida": medida, "valor": valor, "desde": desde, "hasta": hasta})
    return pd.DataFrame(filas)


def inquilinos(df):
    """Las curvaturas de los inquilinos si su alquiler fuera imputado: el verdadero y la media de los que
    viven en la misma comunidad, tamaño de municipio y tercio de superficie."""
    parte = df[(df["grupo"] == "Alquiler") & (df["alquiler_principal"] > 0)
               & (df["gasto_c"] > df["alquiler_principal"]) & (df["ingreso_intervalo"] > 0)].reset_index(drop=True)
    tercio = pd.qcut(parte["superficie"].rank(method="first"), 3, labels=False)
    celda = parte.groupby(["ccaa", "municipio", tercio]).ngroup().to_numpy()
    z, uc = controles(parte).to_numpy(), parte["uc"].to_numpy()
    renta = np.log(parte["ingreso_intervalo"].to_numpy() / uc)
    alquiler = parte["alquiler_principal"].to_numpy()
    monetario = parte["gasto_c"].to_numpy() / uc - alquiler / uc
    pagada = parte["vivienda_c"].to_numpy() / uc - alquiler / uc

    def medir(w):
        fila = []
        for imputado in (alquiler / uc, media_por_celda(alquiler, celda, w) / uc):    # se imputa la vivienda, no la persona
            fila += curvaturas(z, (monetario, imputado, pagada), w).values()
            usa = (z * w[:, None] != 0).any(axis=0)
            x = np.column_stack([z[:, usa], renta])
            fila.append(ppml(x, pagada + imputado, w)[-1] / ppml(x, monetario + imputado, w)[-1])
        return fila

    punto = medir(parte["peso"].to_numpy())
    desde, hasta = intervalo(np.array([medir(w) for w in remuestreos(parte, VECES)]))
    medidas = ["A_datos", "C_datos", "A_si_C_lineal", "C_si_A_lineal", "elasticidad_dotacion", "elasticidad_ingresos"]
    return pd.DataFrame({"alquiler": np.repeat(["Verdadero", "Media de la celda"], len(medidas)),
                         "medida": medidas * 2, "valor": punto, "desde": desde, "hasta": hasta,
                         "hogares": len(parte)})


def main():
    renta, forma, cierres, prueba = [], [], [], []
    for anyo in ANYOS:
        df = cargar(anyo)
        renta.append(efectos(df).assign(anyo=anyo))
        forma.append(formas(df).assign(anyo=anyo))
        cierres.append(cierre(df).assign(anyo=anyo))
        prueba.append(inquilinos(df).assign(anyo=anyo))
    pd.concat(renta).to_csv(TABLAS / "efecto_renta.csv", index=False)
    pd.concat(forma).to_csv(TABLAS / "formas_engel.csv", index=False)
    pd.concat(cierres).to_csv(TABLAS / "cierre.csv", index=False)
    pd.concat(prueba).to_csv(TABLAS / "imputacion_inquilinos.csv", index=False)
