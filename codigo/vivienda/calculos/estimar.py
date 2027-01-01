"""Curvas de Engel de la vivienda y elasticidades gasto, por año, definición y tenencia.

Cuota lineal (Working-Leser) y cuadrática en el logaritmo del gasto, con mínimos cuadrados
ponderados. Los ingresos sirven de instrumento del gasto en una segunda estimación.
Los intervalos salen de un bootstrap de hogares (ver comun.remuestreos).
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from scipy import stats

from ajustes import ANYOS, REPLICAS, SEMILLA, TABLAS
from vivienda.comun import REGIMENES, cargar, cuantiles, intervalo, remuestreos

# A, B y C se explican en preparar.definiciones. S: solo alquileres, reales e imputados (041 y 042)
DEFINICIONES = {"A": ("gasto", "vivienda"), "B": ("gasto_b", "vivienda_b"),
                "C": ("gasto_c", "vivienda_c"), "S": ("gasto", "servicios")}
PERFILES = [0.2, 0.5, 0.8]


def controles(df):
    """Hogar, sustentador principal y territorio. La primera columna es la constante."""
    edad = (df["edad"] - 50) / 10
    columnas = {"constante": np.ones(len(df)), "ln_miembros": np.log(df["miembros"]),
                "menores": df["menores"], "edad": edad, "edad2": edad ** 2, "mujer": df["mujer"],
                "activo": df["activo"], "ocupados": df["ocupados"]}
    for variable in ("estudios", "ccaa", "municipio"):
        for valor in sorted(df[variable].unique())[1:]:
            columnas[f"{variable}_{valor}"] = df[variable] == valor
    return pd.DataFrame(columnas).astype(float)


def mcp(x, y, w):
    """Mínimos cuadrados ponderados."""
    xw = x * w[:, None]
    return np.linalg.solve(xw.T @ x, xw.T @ y)


def robusta(x, y, w, beta):
    """Matriz de covarianzas robusta a heterocedasticidad (HC1)."""
    xw = x * w[:, None]
    inversa = np.linalg.inv(xw.T @ x)
    puntuacion = xw * (y - x @ beta)[:, None]
    n, k = x.shape
    return n / (n - k) * inversa @ (puntuacion.T @ puntuacion) @ inversa


def poisson(x, y, w, vueltas=50):
    """Media condicional exponencial, que admite ceros en el gasto (pseudoverosimilitud)."""
    beta = mcp(x, np.log(y + y.mean()), w)
    for _ in range(vueltas):
        media = np.exp(x @ beta)
        paso = mcp(x, (y - media) / media, w * media)
        beta = beta + paso
        if np.abs(paso).max() < 1e-8:
            return beta
    raise RuntimeError("la regresión de Poisson no converge")


def instrumentar(x, z, w):
    """Primera etapa: cambia ln(gasto), la última columna de x, por su predicción con z."""
    primera = np.column_stack([x[:, :-1], z])
    return np.column_stack([x[:, :-1], primera @ mcp(primera, x[:, -1], w)])


def preparar(df):
    """Las matrices que no cambian de una réplica a otra."""
    datos = {"controles": controles(df).to_numpy(),
             "grupo": np.column_stack([(df["grupo"] == g).to_numpy() for g in REGIMENES]),
             "ln_m": np.log(df["gasto_monetario"].to_numpy()),
             "ln_ingreso": np.log(df["ingreso_intervalo"].to_numpy(float)),
             "con_ingreso": df["ingreso_intervalo"].notna().to_numpy()}
    for definicion, (gasto, vivienda) in DEFINICIONES.items():
        datos["ln_x", definicion] = np.log(df[gasto].to_numpy())
        datos["h", definicion] = df[vivienda].to_numpy()
        datos["cuota", definicion] = (df[vivienda] / df[gasto]).to_numpy()
    # Servicio de vivienda: alquiler imputado en propiedad y alquiler real en alquiler
    datos["renta"] = np.where(df["grupo"] == "Alquiler", df["alquiler_principal"], df["imputado"])
    return datos


def estimar(d, w):
    """Todas las elasticidades de una muestra, como {(definición, estimador, grupo): valor}."""
    r = {}
    todos = np.ones(len(w), bool)
    muestras = {"Todos": todos, **{g: d["grupo"][:, i] for i, g in enumerate(REGIMENES)}}
    for definicion in DEFINICIONES:
        ln_x, cuota, h = (d[v, definicion] for v in ("ln_x", "cuota", "h"))
        for grupo, filas in muestras.items():
            c, x, y, ww = d["controles"][filas], ln_x[filas], cuota[filas], w[filas]
            c = c[:, (c * ww[:, None] != 0).any(axis=0)]
            media = np.average(y, weights=ww)
            z = x - np.average(x, weights=ww)

            # Lineal, evaluada en la cuota media
            beta = mcp(np.column_stack([c, z]), y, ww)[-1]
            r[definicion, "lineal", grupo] = 1 + beta / media
            r[definicion, "pendiente", grupo] = beta

            # Cuadrática, en los percentiles 20, 50 y 80 del gasto de su grupo
            cuad = mcp(np.column_stack([c, z, z ** 2]), y, ww)
            base = np.average(c @ cuad[:-2], weights=ww)
            for p, punto in zip(PERFILES, cuantiles(z, ww, PERFILES)):
                predicha = base + cuad[-2] * punto + cuad[-1] * punto ** 2
                r[definicion, f"P{p * 100:.0f}", grupo] = 1 + (cuad[-2] + 2 * cuad[-1] * punto) / predicha
            r[definicion, "cuadrado", grupo] = cuad[-1]

            # Ingresos como instrumento del gasto
            con = filas & d["con_ingreso"]
            cc, wc = d["controles"][con], w[con]
            cc = cc[:, (cc * wc[:, None] != 0).any(axis=0)]
            xi = instrumentar(np.column_stack([cc, ln_x[con]]), d["ln_ingreso"][con][:, None], wc)
            r[definicion, "instrumentada", grupo] = (
                1 + mcp(xi, cuota[con], wc)[-1] / np.average(cuota[con], weights=wc))

            # Mismo eje para A y B: gasto en vivienda según el gasto monetario
            r[definicion, "eje_monetario", grupo] = poisson(
                np.column_stack([c, d["ln_m"][filas] - d["ln_m"].mean()]), h[filas] / 1000, ww)[-1]

        # Con el régimen de tenencia como control: lo que queda es la pendiente dentro de cada uno
        z = ln_x - np.average(ln_x, weights=w)
        x = np.column_stack([d["controles"], d["grupo"][:, 1:], z])
        beta, media = mcp(x, cuota, w)[-1], np.average(cuota, weights=w)
        r[definicion, "dentro", "Todos"] = 1 + beta / media
        r[definicion, "entre", "Todos"] = r[definicion, "lineal", "Todos"] - 1 - beta / media
        con = d["con_ingreso"]
        xi = instrumentar(np.column_stack([x[con, :-1], ln_x[con]]), d["ln_ingreso"][con][:, None], w[con])
        r[definicion, "dentro_instrumentada", "Todos"] = (
            1 + mcp(xi, cuota[con], w[con])[-1] / np.average(cuota[con], weights=w[con]))

    # El alquiler, imputado o real, sin suministros ni reparaciones, en logaritmos
    for grupo in REGIMENES[:3]:
        filas = muestras[grupo] & (d["renta"] > 0) & d["con_ingreso"]
        c, ww, y = d["controles"][filas], w[filas], np.log(d["renta"][filas])
        c = c[:, (c * ww[:, None] != 0).any(axis=0)]
        x = np.column_stack([c, d["ln_x", "A"][filas]])
        r["A", "renta", grupo] = mcp(x, y, ww)[-1]
        r["A", "renta_instrumentada", grupo] = mcp(
            instrumentar(x, d["ln_ingreso"][filas][:, None], ww), y, ww)[-1]

    # Comparaciones entre definiciones con la misma muestra
    for clave in [k for k in r if k[0] in ("B", "C")]:
        r[f"{clave[0]}-A", *clave[1:]] = r[clave] - r["A", *clave[1:]]
    return r


def _replicas(trabajo):
    anyo, semilla, cuantas = trabajo
    df = cargar(anyo)
    datos = preparar(df)
    return [list(estimar(datos, w).values()) for w in remuestreos(df, cuantas, semilla)]


def contrastes(d, w):
    """Contrastes de Wald robustos: curvatura e igualdad de pendientes entre regímenes."""
    filas = []
    for definicion in DEFINICIONES:
        z = d["ln_x", definicion] - np.average(d["ln_x", definicion], weights=w)
        y, c, g = d["cuota", definicion], d["controles"], d["grupo"].astype(float)
        zz = z[:, None]
        modelos = {
            "Término cuadrático nulo": (np.column_stack([c, zz, zz ** 2]), 1),
            "Pendientes iguales entre tenencias": (np.column_stack([c, g[:, 1:], zz, g[:, 1:] * zz]), 3),
            "Curvas iguales entre tenencias": (
                np.column_stack([c, zz, zz ** 2, g[:, 1:], g[:, 1:] * zz, g[:, 1:] * zz ** 2]), 9)}
        for nombre, (x, q) in modelos.items():
            beta = mcp(x, y, w)
            v = robusta(x, y, w, beta)[-q:, -q:]
            f = beta[-q:] @ np.linalg.solve(v, beta[-q:]) / q
            gl = len(y) - x.shape[1]
            filas.append({"definicion": definicion, "contraste": nombre, "F": f, "gl1": q,
                          "gl2": gl, "p": stats.f.sf(f, q, gl)})
        con = d["con_ingreso"]
        x = np.column_stack([c[con], d["ln_ingreso"][con]])
        beta = mcp(x, z[con], w[con])
        f = beta[-1] ** 2 / robusta(x, z[con], w[con], beta)[-1, -1]
        filas.append({"definicion": definicion, "contraste": "Primera etapa: ingresos", "F": f,
                      "gl1": 1, "gl2": con.sum() - x.shape[1], "p": stats.f.sf(f, 1, con.sum())})
    return filas


def coeficientes(df, d, w):
    """Tabla de regresión de la curva lineal con dummies e interacciones de tenencia."""
    nombres = list(controles(df).columns) + REGIMENES[1:] + ["ln gasto"] + [
        f"ln gasto × {g}" for g in REGIMENES[1:]]
    filas = []
    for definicion in DEFINICIONES:
        z = (d["ln_x", definicion] - np.average(d["ln_x", definicion], weights=w))[:, None]
        g = d["grupo"][:, 1:].astype(float)
        x, y = np.column_stack([d["controles"], g, z, g * z]), d["cuota", definicion]
        beta = mcp(x, y, w)
        error = np.sqrt(np.diag(robusta(x, y, w, beta)))
        r2 = 1 - (w * (y - x @ beta) ** 2).sum() / (w * (y - np.average(y, weights=w)) ** 2).sum()
        filas += [{"definicion": definicion, "variable": n, "coeficiente": b, "error": e,
                   "r2": r2, "hogares": len(y)} for n, b, e in zip(nombres, beta, error)]
    return filas


def main():
    elasticidades, pruebas, tabla = [], [], []
    for anyo in ANYOS:
        df = cargar(anyo)
        datos, peso = preparar(df), df["peso"].to_numpy()
        punto = estimar(datos, peso)
        with ProcessPoolExecutor(4) as procesos:
            partes = procesos.map(_replicas, [(anyo, SEMILLA + i, REPLICAS["estimar"] // 8) for i in range(8)])
            desde, hasta = intervalo(np.array([fila for parte in partes for fila in parte]))
        for (definicion, estimador, grupo), valor, a, b in zip(punto, punto.values(), desde, hasta):
            elasticidades.append({"anyo": anyo, "definicion": definicion, "estimador": estimador,
                                  "grupo": grupo, "valor": valor, "desde": a, "hasta": b})
        pruebas += [{"anyo": anyo, **fila} for fila in contrastes(datos, peso)]
        tabla += [{"anyo": anyo, **fila} for fila in coeficientes(df, datos, peso)]
    pd.DataFrame(elasticidades).to_csv(TABLAS / "elasticidades.csv", index=False)
    pd.DataFrame(pruebas).to_csv(TABLAS / "contrastes.csv", index=False)
    pd.DataFrame(tabla).to_csv(TABLAS / "coeficientes.csv", index=False)
