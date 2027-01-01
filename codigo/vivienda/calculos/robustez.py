"""Comprueba si los resultados dependen de las decisiones tomadas.

Repite la elasticidad de la cuota lineal con otras muestras y controles, y hace un placebo: reparte
al azar el alquiler imputado entre propietarios de la misma zona, para ver qué parte de la brecha
y de la elasticidad saldría aunque ese alquiler no tuviera nada que ver con el gasto.
"""
import numpy as np
import pandas as pd

from ajustes import ANYOS, REPARTOS, SEMILLA, TABLAS
from vivienda.calculos.descomponer import celdas
from vivienda.calculos.estimar import controles, instrumentar, mcp, poisson, robusta
from vivienda.comun import REGIMENES, cargar, cuantiles, quintil


def elasticidad(df, definicion, peso=None, con_controles=True, instrumento=None, tenencia=False,
                gasto=None):
    """Elasticidad en la cuota media, con el intervalo robusto (la cuota media se toma por dada)."""
    if instrumento:
        df = df[df[instrumento] > 0]
    w = np.ones(len(df)) if peso is None else df[peso].to_numpy()
    letra = {"A": "", "B": "_b", "C": "_c"}[definicion]
    y = (df[f"vivienda{letra}"] / df[f"gasto{letra}"]).to_numpy()
    ln_x = np.log((df[f"gasto{letra}"] / (df[gasto] if gasto else 1)).to_numpy())
    c = controles(df).to_numpy() if con_controles else np.ones((len(df), 1))
    if tenencia:
        c = np.column_stack([c, *(df["grupo"] == g for g in REGIMENES[1:])])
    c = c[:, (c != 0).any(axis=0)]
    x = np.column_stack([c, ln_x])
    if instrumento:
        z = np.log(df[instrumento].to_numpy(float))[:, None]
        ajustada = instrumentar(x, z, w)
        beta = mcp(ajustada, y, w)
        # Los residuos se calculan con el gasto observado, no con el predicho
        xw = ajustada * w[:, None]
        inversa = np.linalg.inv(xw.T @ ajustada)
        puntuacion = xw * (y - x @ beta)[:, None]
        error = np.sqrt((inversa @ (puntuacion.T @ puntuacion) @ inversa)[-1, -1])
    else:
        beta = mcp(x, y, w)
        error = np.sqrt(robusta(x, y, w, beta)[-1, -1])
    media = np.average(y, weights=w)
    valor, margen = 1 + beta[-1] / media, 1.96 * error / media
    return {"hogares": len(df), "elasticidad": valor, "desde": valor - margen, "hasta": valor + margen}


def variantes(df):
    corte = cuantiles(df["gasto"].to_numpy(), df["peso"].to_numpy(), [0.01, 0.99])
    base = {"peso": "peso"}
    return {
        "Base": (df, base),
        "Sin controles": (df, {**base, "con_controles": False}),
        "Con tenencia como control": (df, {**base, "tenencia": True}),
        "Sin ponderar": (df, {}),
        "Gasto por unidad de consumo": (df, {**base, "gasto": "uc"}),
        "Sin el 1 % que menos gasta ni el 1 % que más": (df[df["gasto"].between(*corte)], base),
        "Solo propiedad y alquiler de mercado": (df[df["tenencia"].isin(["1", "2", "3"])], base),
        "Ingresos exactos como instrumento": (df, {**base, "instrumento": "ingreso"}),
        "Ingresos exactos y tenencia": (df, {**base, "instrumento": "ingreso", "tenencia": True})}


def placebo(df):
    """Brecha A y elasticidad A de los propietarios con el alquiler imputado repartido al azar."""
    generador = np.random.default_rng(SEMILLA)
    peso, codigo = df["peso"].to_numpy(), df["tenencia"].astype(int).to_numpy() - 1
    q = quintil(df["gasto_monetario"].to_numpy(), peso)
    propietarios = (df["imputado"] > 0).to_numpy()
    zonas = list(df[propietarios].groupby(["ccaa", "municipio"]).indices.values())
    c, w = controles(df[propietarios]).to_numpy(), peso[propietarios]
    b_gasto, b_vivienda = df["gasto_b"].to_numpy(), df["vivienda_b"].to_numpy()
    real = df["imputado"].to_numpy()

    def medir(imputado):
        cuota = (b_vivienda + imputado) / (b_gasto + imputado)
        p, m = celdas(cuota, codigo, q, peso)
        medias = 100 * (p * m).sum(axis=1)
        y = cuota[propietarios]
        x = np.column_stack([c, np.log((b_gasto + imputado)[propietarios])])
        return medias[4] - medias[0], 1 + mcp(x, y, w)[-1] / np.average(y, weights=w)

    azar = []
    for _ in range(REPARTOS):
        repartido, nuevo = real[propietarios].copy(), real.copy()
        for filas in zonas:
            repartido[filas] = generador.permutation(repartido[filas])
        nuevo[propietarios] = repartido
        azar.append(medir(nuevo))
    # El otro extremo: un alquiler imputado proporcional al resto del gasto
    k = (peso * real).sum() / (peso * b_gasto * propietarios).sum()
    minimo, maximo = np.min(azar, axis=0), np.max(azar, axis=0)
    casos = {"Observado": medir(real), "Repartido al azar": np.mean(azar, axis=0),
             "Azar, mínimo": minimo, "Azar, máximo": maximo,
             "Proporcional al gasto": medir(np.where(propietarios, k * b_gasto, 0)),
             "Sin alquiler imputado (B)": medir(np.zeros(len(df)))}
    return [{"caso": caso, "brecha_pp": brecha, "elasticidad_propietarios": e}
            for caso, (brecha, e) in casos.items()]


def fronteras(df):
    """Elasticidad según qué alquileres imputados se cuenten: el de la vivienda propia, el de las
    segundas viviendas, los dos o ninguno de ellos. El de las viviendas cedidas se deja siempre."""
    propia, otras = df["imputado"], df["imputado_otras"]
    casos = {"Los dos (A)": 0, "Solo vivienda principal": otras,
             "Solo segundas viviendas (B)": propia, "Ninguno salvo cedidas": propia + otras}
    filas = []
    for caso, quitado in casos.items():
        caso_df = df.assign(gasto=df["gasto"] - quitado,
                            vivienda=(df["vivienda"] - quitado).clip(lower=0))
        for grupo in ("Todos", *REGIMENES[:3]):
            muestra = caso_df if grupo == "Todos" else caso_df[caso_df["grupo"] == grupo]
            filas.append({"imputado_incluido": caso, "grupo": grupo,
                          **elasticidad(muestra, "A", peso="peso")})
    return filas


def umbral(df):
    """Cuándo sube y cuándo baja la elasticidad al quitar el alquiler imputado.

    Sube si la elasticidad del propio alquiler imputado respecto al resto del gasto no llega a
    e (1 - w) / (1 - e w), con e la elasticidad sin imputar y w la cuota con imputado. Todo se mide
    con el movimiento que explican los ingresos: así no cuenta que el alquiler imputado esté en los
    dos lados de la regresión.
    """
    df = df[df["ingreso_intervalo"] > 0]
    filas = []
    for grupo in REGIMENES[:2]:
        parte = df[df["grupo"] == grupo]
        w = parte["peso"].to_numpy()
        x = np.column_stack([controles(parte), np.log(parte["ingreso_intervalo"].to_numpy(float))])
        todo = parte["imputado"] + parte["imputado_otras"] + parte["imputado_cedida"]
        opciones = {"peso": "peso", "instrumento": "ingreso_intervalo"}
        for definicion, quitado in (("B", parte["imputado"]), ("C", todo)):
            resto = np.log(parte[f"gasto_{definicion.lower()}"].to_numpy())
            imputado = poisson(x, quitado.to_numpy() / 1000, w)[-1] / mcp(x, resto, w)[-1]
            sin = elasticidad(parte, definicion, **opciones)["elasticidad"]
            cuota = np.average(parte["cuota_a"], weights=w)
            filas.append({"grupo": grupo, "se_quita": definicion, "elasticidad_imputado": imputado,
                          "umbral": sin * (1 - cuota) / (1 - sin * cuota), "elasticidad_sin": sin,
                          "elasticidad_a": elasticidad(parte, "A", **opciones)["elasticidad"]})
    return filas


def main():
    filas, repartos, limites, umbrales = [], [], [], []
    for anyo in ANYOS:
        df = cargar(anyo)
        for nombre, (muestra, opciones) in variantes(df).items():
            for definicion in "ABC":
                filas.append({"anyo": anyo, "variante": nombre, "definicion": definicion,
                              **elasticidad(muestra, definicion, **opciones)})
        repartos += [{"anyo": anyo, **fila} for fila in placebo(df)]
        limites += [{"anyo": anyo, **fila} for fila in fronteras(df)]
        umbrales += [{"anyo": anyo, **fila} for fila in umbral(df)]
    pd.DataFrame(umbrales).to_csv(TABLAS / "umbral.csv", index=False)
    pd.DataFrame(limites).to_csv(TABLAS / "frontera_imputado.csv", index=False)
    pd.DataFrame(filas).to_csv(TABLAS / "robustez.csv", index=False)
    pd.DataFrame(repartos).to_csv(TABLAS / "placebo.csv", index=False)
