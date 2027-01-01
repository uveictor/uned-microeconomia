"""La elasticidad de los propietarios con el alquiler de su zona, corregida con lo aprendido de los inquilinos.

A cada vivienda se le imputa el alquiler por metro de su zona por sus metros. En los inquilinos se conoce el
alquiler verdadero, así que se mide qué parte de la covarianza con los ingresos pierde el método, λ. Con esa
λ y la proposición 5 se corrige la elasticidad de los propietarios. El supuesto es que el método pierde lo
mismo en los dos grupos; por eso se calcula también la λ con la que la elasticidad llegaría a uno.

Las reglas se escribieron antes de estimar, en la issue 9 del repositorio.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from ajustes import ANYOS, REPLICAS, TABLAS
from vivienda.calculos.estimar import controles
from vivienda.calculos.imputacion import limpiar, medir, pendiente
from vivienda.calculos.municipios import leer_zonas
from vivienda.calculos.teoria import elasticidad_verdadera, umbral_lambda
from vivienda.comun import REGIMENES, cargar, intervalo, remuestreos

VECES = REPLICAS["propietarios"]


def preparar(df, zonas):
    """Inquilinos y propietarios con ingresos, y el alquiler que da el precio de su zona."""
    # Los precios de 2025 aún no están: se usan los de 2024
    precio = zonas.xs(2024, level="anyo")["valor"]
    lugar = pd.MultiIndex.from_frame(df[["ccaa", "municipio"]])
    df = df.assign(de_zona=12 * precio.reindex(lugar).to_numpy() * df["superficie"])
    df = df[(df["ingreso_intervalo"] > 0) & df["de_zona"].notna()]
    paga = (df["grupo"] == "Alquiler") & (df["alquiler_principal"] > 0) & (df["gasto_c"] > df["alquiler_principal"])
    posee = df["grupo"].isin(REGIMENES[:2]) & (df["imputado"] > 0)
    return df[paga | posee].reset_index(drop=True)


def piezas(p):
    """Todo lo que no cambia de una réplica a otra."""
    alquiler = p["alquiler_principal"] if p["grupo"].iloc[0] == "Alquiler" else p["imputado"]
    return {"z": controles(p).to_numpy(), "ln": np.log((p["ingreso_intervalo"] / p["uc"]).to_numpy(float)),
            "alquiler": alquiler.to_numpy(), **{c: p[c].to_numpy() for c in ("de_zona", "vivienda", "gasto")}}


def estimar(anyo):
    p = preparar(cargar(anyo), leer_zonas(2024, 2024))
    grupos = {g: p.index[p["grupo"] == g].to_numpy() for g in ("Alquiler", *REGIMENES[:2])}
    d = {g: piezas(p.loc[filas]) for g, filas in grupos.items()}

    def todo(w):
        r, i, wi = {}, d["Alquiler"], w[grupos["Alquiler"]]
        t = limpiar(i["z"], i["ln"], wi)[0]
        # Una sola constante iguala la media: la fórmula pide que el error no cambie el total
        escala = np.average(i["alquiler"], weights=wi) / np.average(i["de_zona"], weights=wi)
        parte, verdadera, medida = medir(i["vivienda"], i["gasto"], i["alquiler"] - escala * i["de_zona"], t, wi)
        r["Alquiler", "lambda"], r["Alquiler", "verdadera"], r["Alquiler", "de_zona"] = parte, verdadera, medida
        r["Alquiler", "escala"] = escala
        # Tal como se escribió en la regla, sin la constante: solo como comprobación
        sin_escala = medir(i["vivienda"], i["gasto"], i["alquiler"] - i["de_zona"], t, wi)[0]
        for g in REGIMENES[:2]:
            x, wg = d[g], w[grupos[g]]
            t = limpiar(x["z"], x["ln"], wg)[0]
            cambio = x["de_zona"] - x["alquiler"]
            h, gasto = x["vivienda"] + cambio, x["gasto"] + cambio
            cuota = np.average(h, weights=wg) / np.average(gasto, weights=wg)
            r[g, "corregida_sin_escala"] = elasticidad_verdadera(
                pendiente(h, t, wg) / pendiente(gasto, t, wg), cuota, sin_escala)
            cambio = escala * x["de_zona"] - x["alquiler"]
            h, gasto = x["vivienda"] + cambio, x["gasto"] + cambio
            cuota = np.average(h, weights=wg) / np.average(gasto, weights=wg)
            e = pendiente(h, t, wg) / pendiente(gasto, t, wg)
            r[g, "ine"] = pendiente(x["vivienda"], t, wg) / pendiente(x["gasto"], t, wg)
            r[g, "de_zona"], r[g, "corregida"] = e, elasticidad_verdadera(e, cuota, parte)
            r[g, "lambda_umbral"] = umbral_lambda(e, cuota)
        return r

    punto = todo(p["peso"].to_numpy())
    desde, hasta = intervalo(np.array([list(todo(w).values()) for w in remuestreos(p, VECES)]))
    return pd.DataFrame({"anyo": anyo, "grupo": [g for g, _ in punto], "medida": [m for _, m in punto],
                         "valor": punto.values(), "desde": desde, "hasta": hasta,
                         "hogares": [len(grupos[g]) for g, _ in punto]})


def main():
    with ProcessPoolExecutor(2) as procesos:
        pd.concat(procesos.map(estimar, ANYOS)).round(6).to_csv(TABLAS / "propietarios.csv", index=False)
