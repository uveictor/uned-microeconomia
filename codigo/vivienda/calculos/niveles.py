"""¿Aguanta el resultado de los propietarios con otros niveles? Análisis de sensibilidad de la proposición 5.

1. Peso de la opinión del hogar en el alquiler imputado, de 0 a 100 %, en propietarios y en inquilinos.
2. El mismo recorrido, por si el peso que se ha deducido para el INE (30 %) no fuera el correcto.
3. Error de los hogares al opinar: qué parte de la relación con los ingresos se pierde en la respuesta.
4. Tercios de ingresos.

Y una cuenta que resume todo: qué parte de lo que la vivienda parece tener de necesaria la pone la medida.

Los niveles y su justificación se escribieron antes de calcular, en la issue 9 del repositorio.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from ajustes import ANYOS, PERDIDAS, PESOS_PROBADOS, TABLAS
from vivienda.calculos.estimar import controles
from vivienda.calculos.imputacion import medir, pendiente
from vivienda.calculos.imputacion_oficial import DUENOS, VECES, alquiler_medio, limpio, parecido, preparar, rasgos, recortar
from vivienda.calculos.teoria import elasticidad_verdadera
from vivienda.comun import cargar, cuantiles, intervalo, remuestreos


def elasticidad(h, x, t, w):
    return pendiente(h, t, w) / pendiente(x, t, w)


def con_perdida(h, x, opinion, t, w, perdida):
    """La elasticidad verdadera si la opinión solo recoge (1 - pérdida) de la relación entre alquiler e ingresos."""
    falta = np.average(opinion * t, weights=w) * perdida / (1 - perdida) / np.average(t * t, weights=w) * t
    return elasticidad(h + falta, x + falta, t, w)


def perdida_hasta_uno(h, x, opinion, t, w):
    """La pérdida con la que esa elasticidad sería exactamente uno."""
    def cov(v):
        return np.average(v * t, weights=w)
    mh, mx = np.average(h, weights=w), np.average(x, weights=w)
    falta = (cov(x) / mx - cov(h) / mh) / (1 / mh - 1 / mx)
    return falta / (cov(opinion) + falta)


def estimar(argumentos):
    anyo, replicas = argumentos
    p = preparar(cargar(anyo))
    es = {g: np.flatnonzero(p["grupo"] == g) for g in DUENOS}
    inq = np.flatnonzero(p["grupo"] == "Alquiler")
    x, z = rasgos(p), controles(p).to_numpy()
    ingreso = (p["ingreso_intervalo"] / p["uc"]).to_numpy(float)
    ln = np.log(ingreso)
    vivienda, gasto, imputado, estrato, opinion, paga = (
        p[c].to_numpy(float) for c in ("vivienda", "gasto", "imputado", "estrato", "opinion", "alquiler_principal"))
    responde = p["responde"].to_numpy(bool)

    def todo(w):
        r, oficial = {}, {}
        medio = alquiler_medio(p, x, w)

        def lambdas(wi):
            t = limpio(z[inq], ln[inq], wi)
            error = paga[inq] - medio * np.average(paga[inq], weights=wi) / np.average(medio, weights=wi)
            return {k: medir(vivienda[inq], gasto[inq], (1 - k / 100) * error, t, wi) for k in PESOS_PROBADOS}

        for k, (parte, verdadera, medida) in lambdas(w[inq]).items():
            r["Alquiler", "peso", k], r["Alquiler", "lambda", k], r["Alquiler", "verdadera", 0] = medida, parte, verdadera
        corte = cuantiles(ingreso[inq], w[inq], [1 / 3, 2 / 3])
        for k in range(3):
            a = inq[np.searchsorted(corte, ingreso[inq]) == k]
            r["Alquiler", "tercio_verdadera", k + 1] = elasticidad(vivienda[a], gasto[a], limpio(z[a], ln[a], w[a]), w[a])
        for g in DUENOS:
            f = es[g]
            t = limpio(z[f], ln[f], w[f])
            e = oficial[g] = elasticidad(vivienda[f], gasto[f], t, w[f])
            cuota = np.average(vivienda[f], weights=w[f]) / np.average(gasto[f], weights=w[f])
            usa = np.concatenate([inq, f])
            razon = parecido(x[usa], np.r_[np.zeros(len(inq)), np.ones(len(f))], w[usa])[:len(inq)]
            partes = {k: v[0] for k, v in lambdas(w[inq] * recortar(razon, w[inq])).items()}
            for k, parte in partes.items():
                r[g, "corregida", k] = elasticidad_verdadera(e, cuota, parte)

            o = f[responde[f]]
            t, wo = limpio(z[o], ln[o], w[o]), w[o]
            media = np.average(imputado[o], weights=wo)

            def con(k, o=o, wo=wo, media=media):
                """Lo que cambia el alquiler imputado si la opinión pesa un k por cien, sin tocar la media."""
                v = (1 - k / 100) * estrato[o] + k / 100 * opinion[o]
                return v * media / np.average(v, weights=wo) - imputado[o]

            for k in PESOS_PROBADOS:
                r[g, "peso", k] = elasticidad(vivienda[o] + con(k), gasto[o] + con(k), t, wo)
            suya, h, total = imputado[o] + con(100), vivienda[o] + con(100), gasto[o] + con(100)
            for k in PERDIDAS:
                r[g, "perdida", k] = con_perdida(h, total, suya, t, wo, k / 100)
            r[g, "perdida_hasta_uno", 0] = perdida_hasta_uno(h, total, suya, t, wo)

            corte = cuantiles(ingreso[f], w[f], [1 / 3, 2 / 3])
            for k in range(3):
                a = f[np.searchsorted(corte, ingreso[f]) == k]
                t = limpio(z[a], ln[a], w[a])
                e = elasticidad(vivienda[a], gasto[a], t, w[a])
                cuota = np.average(vivienda[a], weights=w[a]) / np.average(gasto[a], weights=w[a])
                r[g, "tercio_ine", k + 1] = e
                r[g, "tercio_corregida", k + 1] = elasticidad_verdadera(e, cuota, partes[30])
                b = np.isin(o, a)
                t = limpio(z[o[b]], ln[o[b]], wo[b])
                r[g, "tercio_opinion", k + 1] = elasticidad(h[b], total[b], t, wo[b])
        # Qué parte de lo que le falta a la elasticidad para llegar a uno la pone el método del INE
        for g, medida, final in (("Alquiler", ("peso", 30), ("verdadera", 0)),
                                 *((g, ("peso", 30), ("peso", 100)) for g in DUENOS)):
            r[g, "parte_medida", 0] = (r[(g, *final)] - r[(g, *medida)]) / (1 - r[(g, *medida)])
        for g in DUENOS:
            r[g, "parte_medida_corregida", 0] = (r[g, "corregida", 30] - oficial[g]) / (1 - oficial[g])
        return r

    punto = todo(p["peso"].to_numpy())
    desde, hasta = intervalo(np.array([list(todo(w).values()) for w in remuestreos(p, replicas)]))
    grupo, medida, nivel = zip(*punto)
    return pd.DataFrame({"anyo": anyo, "grupo": grupo, "medida": medida, "nivel": nivel,
                         "valor": punto.values(), "desde": desde, "hasta": hasta})


def main(replicas=VECES):
    with ProcessPoolExecutor(2) as procesos:
        tablas = list(procesos.map(estimar, ((a, replicas) for a in ANYOS)))
    pd.concat(tablas).round(6).to_csv(TABLAS / "niveles.csv", index=False)
