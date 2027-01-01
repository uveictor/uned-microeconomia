"""Qué hace la imputación del alquiler con la elasticidad de la vivienda (proposición 5).

La elasticidad se mide aquí con covarianzas: la pendiente del gasto en vivienda sobre el logaritmo de
los ingresos, partida por su media, entre lo mismo para el gasto total. λ es la parte de la covarianza
entre la vivienda y los ingresos que se pierde al sustituir el alquiler por el imputado.

- Inquilinos: se conoce el alquiler verdadero. Se imputa de cuatro maneras y se mide λ.
- Propietarios: se compara el alquiler imputado por el INE con uno proporcional al valor que el hogar
  da a su vivienda, que no se ha promediado con el de los vecinos.
"""
import numpy as np
import pandas as pd

from ajustes import ANYOS, RENDIMIENTOS, REPLICAS, TABLAS
from vivienda.calculos.engel import cuadrado
from vivienda.calculos.estimar import controles, mcp
from vivienda.calculos.tenencia import ppml
from vivienda.calculos.teoria import elasticidad_imputada, elasticidad_verdadera, umbral_lambda
from vivienda.comun import REGIMENES, cargar, intervalo, media_por_celda, remuestreos

VECES = REPLICAS["imputacion"]
PRECIO_M2 = (200, 15000)    # valores declarados por metro cuadrado que se dan por buenos


def pendiente(v, t, w):
    """Derivada logarítmica en la media: covarianza con los recursos entre la media."""
    return np.average(v * t, weights=w) / np.average(v, weights=w)


def limpiar(z, t, w):
    """Los recursos sin lo que explican los controles."""
    z = z[:, (z * w[:, None] != 0).any(axis=0)]
    return t - z @ mcp(z, t, w), z


def imputaciones(p):
    """Las cuatro formas de imputar, de la más tosca a la más parecida a la del INE."""
    tercio = pd.qcut(p["superficie"].rank(method="first"), 3, labels=False)
    zona = p.groupby(["ccaa", "municipio"]).ngroup().to_numpy()
    celda = p.groupby(["ccaa", "municipio", tercio]).ngroup().to_numpy()
    superficie = p["superficie"].to_numpy()
    rasgos = pd.get_dummies(p[["ccaa", "municipio", "zona", "edificio", "habitaciones", "construccion"]].astype(str),
                            drop_first=True).to_numpy(float)
    rasgos = np.column_stack([np.ones(len(p)), rasgos, superficie / 100, (superficie / 100) ** 2])

    def hedonica(h, w):
        usa = np.linalg.pinv((rasgos * w[:, None]).T @ rasgos) @ (rasgos.T @ (w * h))
        return rasgos @ usa

    def metro(h, w):
        return media_por_celda(h, celda, w) / media_por_celda(superficie, celda, w) * superficie

    return {"Media de la zona": lambda h, w: media_por_celda(h, zona, w),
            "Media de la zona y superficie": lambda h, w: media_por_celda(h, celda, w),
            "Regresión hedónica": hedonica,
            "Precio medio por m²": metro,
            "Precio medio por m² y declarado": lambda h, w: (metro(h, w) + h) / 2}


def medir(vivienda, gasto, cambio, t, w):
    """λ y las elasticidades, con la vivienda verdadera y con «cambio» euros imputados de menos."""
    e = pendiente(vivienda, t, w) / pendiente(gasto, t, w)
    con = pendiente(vivienda - cambio, t, w) / pendiente(gasto - cambio, t, w)
    return (np.average(cambio * t, weights=w) / np.average(vivienda * t, weights=w), e, con)


def inquilinos(df):
    p = df[(df["grupo"] == "Alquiler") & (df["alquiler_principal"] > 0) & (df["ingreso_intervalo"] > 0)
           & (df["gasto_c"] > df["alquiler_principal"])].reset_index(drop=True)
    z, ln = controles(p).to_numpy(), np.log((p["ingreso_intervalo"] / p["uc"]).to_numpy(float))
    h, vivienda, gasto = (p[c].to_numpy() for c in ("alquiler_principal", "vivienda", "gasto"))
    formas = imputaciones(p)

    def cuota_media(w):
        return np.average(vivienda, weights=w) / np.average(gasto, weights=w)

    def todo(w):
        t, cuota, fila = limpiar(z, ln, w)[0], cuota_media(w), []
        for imputar in formas.values():
            parte, e, con = medir(vivienda, gasto, h - imputar(h, w), t, w)
            fila += [parte, e, con, elasticidad_imputada(e, cuota, parte)]
        return fila

    medidas = ["lambda", "verdadera", "imputada", "prevista"]
    punto = todo(p["peso"].to_numpy())
    desde, hasta = intervalo(np.array([todo(w) for w in remuestreos(p, VECES)]))
    return pd.DataFrame({"imputacion": np.repeat(list(formas), 4), "medida": medidas * len(formas),
                         "valor": punto, "desde": desde, "hasta": hasta, "hogares": len(p),
                         "cuota": cuota_media(p["peso"].to_numpy())})


def con_valor(df, grupo, con_filtro=True):
    p = df[(df["grupo"] == grupo) & (df["imputado"] > 0) & (df["ingreso_intervalo"] > 0) & (df["valor"] > 0)]
    if con_filtro:
        p = p[(p["valor"] / p["superficie"]).between(*PRECIO_M2)]
    return p.reset_index(drop=True)


def propietarios(df):
    filas = []
    for grupo in REGIMENES[:2]:
        todos = df[(df["grupo"] == grupo) & (df["imputado"] > 0) & (df["ingreso_intervalo"] > 0)]
        p = con_valor(df, grupo)
        z, ln = controles(p).to_numpy(), np.log((p["ingreso_intervalo"] / p["uc"]).to_numpy(float))
        zona = p.groupby(["ccaa", "municipio"]).ngroup().to_numpy()
        imputado, vivienda, gasto, valor, uc = (p[c].to_numpy() for c in ("imputado", "vivienda", "gasto", "valor", "uc"))

        def todo(w):
            t, zz = limpiar(z, ln, w)
            r, x = {}, np.column_stack([zz, t])
            r["ine"] = pendiente(vivienda, t, w) / pendiente(gasto, t, w)
            r["ine_ppml"] = ppml(x, vivienda, w)[-1] / ppml(x, gasto, w)[-1]
            cuota = np.average(vivienda, weights=w) / np.average(gasto, weights=w)
            r["lambda_umbral"] = umbral_lambda(r["ine"], cuota)
            for k in RENDIMIENTOS:
                alquiler = valor ** k
                alquiler = alquiler * media_por_celda(imputado, zona, w) / media_por_celda(alquiler, zona, w)
                h, g = vivienda - imputado + alquiler, gasto - imputado + alquiler
                r[f"lambda_{k}"], r[f"valor_{k}"], _ = medir(h, g, alquiler - imputado, t, w)
                r[f"ppml_{k}"] = ppml(x, h, w)[-1] / ppml(x, g, w)[-1]
                r[f"diferencia_{k}"] = r[f"valor_{k}"] - r["ine"]
                if k == 1:
                    r["corregida"] = elasticidad_verdadera(r["ine"], cuota, r["lambda_1.0"])
                    r["curva_ine"] = cuadrado(zz, gasto / uc, vivienda / gasto, w)
                    r["curva_valor"] = cuadrado(zz, g / uc, h / g, w)
            return r

        punto = todo(p["peso"].to_numpy())
        desde, hasta = intervalo(np.array([list(todo(w).values()) for w in remuestreos(p, VECES)]))
        filas.append(pd.DataFrame({"grupo": grupo, "medida": list(punto), "valor": list(punto.values()),
                                   "desde": desde, "hasta": hasta, "hogares": len(p),
                                   "responden": len(p) / len(todos)}))
        # Los que no declaran el valor y los valores raros, sin intervalo
        extra = {}
        for nombre, q in (("ine_todos", todos.reset_index(drop=True)), ("sin_filtro", con_valor(df, grupo, False))):
            w = q["peso"].to_numpy()
            t = limpiar(controles(q).to_numpy(), np.log((q["ingreso_intervalo"] / q["uc"]).to_numpy(float)), w)[0]
            h, g = q["vivienda"].to_numpy(), q["gasto"].to_numpy()
            if nombre == "sin_filtro":
                cambio = q["valor"].to_numpy() * np.average(q["imputado"], weights=w) / np.average(q["valor"], weights=w)
                h, g = h - q["imputado"] + cambio, g - q["imputado"] + cambio
            extra[nombre] = pendiente(h, t, w) / pendiente(g, t, w)
        filas.append(pd.DataFrame({"grupo": grupo, "medida": list(extra), "valor": list(extra.values())}))
    return pd.concat(filas)


def main():
    a, b = [], []
    for anyo in ANYOS:
        df = cargar(anyo)
        a.append(inquilinos(df).assign(anyo=anyo))
        b.append(propietarios(df).assign(anyo=anyo))
    pd.concat(a).to_csv(TABLAS / "imputacion_lambda.csv", index=False)
    pd.concat(b).to_csv(TABLAS / "imputacion_valor.csv", index=False)
