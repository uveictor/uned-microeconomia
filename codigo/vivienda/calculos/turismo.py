"""¿Sirve el turismo para identificar el efecto del precio del alquiler?

El turismo quita viviendas al alquiler habitual y lo encarece. El instrumento es el peso de la vivienda
secundaria de cada zona en 2011 por el logaritmo de las noches de hotel de los extranjeros en España ese año.
Se compara así cada zona consigo misma, según lo turística que ya era.

Las reglas se escribieron antes de estimar, en la issue 9 del repositorio: si la primera etapa es débil
(F < 10) o el instrumento mueve lo que no debe, no hay efecto causal.
"""
import numpy as np
import pandas as pd
from datos_publicos import INE
from datos_publicos.comun.territorio import de_provincia_a_comunidad
from datos_publicos.zonas import POBLACION, TAMANOS
from scipy import stats

from ajustes import ANYOS_ALQUILERES, TABLAS
from vivienda.calculos.municipios import VERSIONES, ZONA, leer_zonas, precios_de_zona
from vivienda.calculos.precios import BIENES, DUENOS, cargar, controles, efectos

CENSO, HOTELES = 3456, 2074
VARIANTES = {"Principal": {}, "Sin 2020 ni 2021": {"fuera": (2020, 2021)}, "Noches del año anterior": {"retardo": 1},
             "Comunidad por año": {"region": True}, "Sin los demás precios": {"ipc": False}}    # la última se añadió después


def leer_exposicion():
    """Parte de las viviendas familiares de cada zona que eran secundarias en 2011."""
    d = INE().tabla(CENSO).datos()
    municipio = "Municipios (con más de 2000 habitantes)_codigo"
    d = d.pivot_table(index=municipio, columns="Tipo de vivienda", values="valor")[["Vivienda secundaria", "Vivienda familiar"]]
    habitantes = INE().tabla(POBLACION).datos({"Sexo": "Total"}, desde=ANYOS_ALQUILERES[0], hasta=ANYOS_ALQUILERES[1])
    habitantes = habitantes.groupby("Municipios_codigo")["valor"].mean()
    cortes = [corte for _, corte in TAMANOS.values()]
    tamano = pd.cut(habitantes.reindex(d.index), [*cortes, np.inf], right=False, labels=list(TAMANOS)).astype(object)
    comunidades = de_provincia_a_comunidad()
    ccaa = pd.Series([comunidades[c[:2]][0] for c in d.index], index=d.index)
    zonas = d.groupby([ccaa.rename("ccaa"), tamano.rename("municipio")]).sum()
    return zonas["Vivienda secundaria"] / zonas["Vivienda familiar"]


def leer_noches():
    """Logaritmo de las noches de hotel de los residentes en el extranjero en toda España, por año."""
    filtros = {"Comunidades Autónomas y Provincias": "Total Nacional", "Residencia": "Residentes en el Extranjero",
               "Viajeros y pernoctaciones": "Pernoctaciones"}
    d = INE().tabla(HOTELES).datos(filtros, desde=ANYOS_ALQUILERES[0] - 1, hasta=ANYOS_ALQUILERES[1])
    anyos = d.groupby(d["fecha"].dt.year)["valor"].agg(["sum", "size"])
    assert (anyos["size"] == 12).all(), "Hay años sin sus doce meses"
    return np.log(anyos["sum"])


def instrumento(celdas, exposicion, noches, retardo=0):
    anyo = celdas.get_level_values("anyo")
    return exposicion.reindex(celdas.droplevel("anyo")).to_numpy() * (noches.reindex(anyo - retardo).to_numpy() - noches.mean())


def minimos(y, x, w, ccaa):
    """Mínimos cuadrados ponderados con jackknife por comunidad. Devuelve coeficientes y réplicas."""
    w = w[:, None]
    datos, k = np.hstack([x, y[:, None]]), x.shape[1]
    trozos = {c: (datos[ccaa == c] * w[ccaa == c]).T @ datos[ccaa == c] for c in np.unique(ccaa)}

    def ajuste(fuera=None):
        m = sum(t for c, t in trozos.items() if c != fuera)
        escala = np.sqrt(np.maximum(np.diag(m), 1e-300))
        m = m / escala / escala[:, None]
        b = np.linalg.pinv(m[:k, :k], rcond=1e-9) @ m[:k, -1]
        return b * escala[-1] / escala[:k]

    return ajuste(), np.array([ajuste(c) for c in trozos])


def resumen(punto, replicas, i, **comunes):
    g = len(replicas)
    error = np.sqrt((g - 1) / g * ((replicas[:, i] - replicas[:, i].mean()) ** 2).sum())
    t = stats.t.ppf(0.975, g - 1)
    return {**comunes, "valor": punto[i], "error": error, "desde": punto[i] - t * error, "hasta": punto[i] + t * error,
            "F": (punto[i] / error) ** 2, "p": 2 * stats.t.sf(abs(punto[i] / error), g - 1), "comunidades": g}


def preparar(df, precios, exposicion, noches, fuera=(), retardo=0, region=False, ipc=True):
    """Lo que entra en todas las regresiones: controles, efectos fijos, precio de la zona e instrumento."""
    celdas = pd.MultiIndex.from_frame(df[ZONA])
    sirven = celdas.isin(precios.index) & ~df["anyo"].isin(fuera) & df["ingreso_intervalo"].notna() & df["superficie"].notna()
    df, celdas = df[sirven], celdas[sirven]
    unicas = celdas.unique()
    fijos = efectos(unicas, VERSIONES["En el tiempo"])
    if region:
        fijos = np.hstack([fijos, efectos(unicas, "comunidad por año")])
    donde = unicas.get_indexer(celdas)
    otros = BIENES[1:] if ipc and not region else []    # los del IPC no cambian dentro de una comunidad y un año
    comunes = np.column_stack([controles(df, tamano=False), fijos[donde], precios.loc[celdas, otros]])
    gasto, ingreso = (np.log(df[c] / df["uc"]).to_numpy(float) for c in ("gasto", "ingreso_intervalo"))
    return {"df": df, "comunes": comunes, "gasto": gasto, "ingreso": ingreso,
            "precio": precios.loc[celdas, "alquiler"].to_numpy(),
            "turismo": instrumento(unicas, exposicion, noches, retardo)[donde],
            "w": df["peso"].to_numpy(float), "ccaa": df["ccaa"].to_numpy()}


def regresiones(inquilinos, duenos, variante):
    def corre(m, y, propias):
        return minimos(y, np.column_stack([*propias, m["comunes"]]), m["w"], m["ccaa"])

    m, d = inquilinos, duenos
    comunes = {"variante": variante, "hogares": len(m["df"])}
    metros = np.log(m["df"]["superficie"].to_numpy(float))
    reducida = [m["turismo"], m["ingreso"]]
    return [
        resumen(*corre(m, m["precio"], reducida), 0, medida="Primera etapa", **comunes),
        resumen(*corre(m, metros, reducida), 0, medida="Metros, forma reducida", **comunes),
        resumen(*corre(m, m["ingreso"], [m["turismo"]]), 0, medida="Ingresos de los inquilinos", **comunes),
        resumen(*corre(d, np.log(d["df"]["superficie"].to_numpy(float)), [d["turismo"], d["ingreso"]]), 0,
                medida="Metros de los propietarios", variante=variante, hogares=len(d["df"]))]


def main():
    df, zonas = cargar(), leer_zonas(*ANYOS_ALQUILERES)
    precios, exposicion, noches = precios_de_zona(zonas, "En el tiempo"), leer_exposicion(), leer_noches()
    inquilinos = df[(df["grupo"] == "Alquiler") & (df["principal"] > 0)]
    duenos = df[df["grupo"].isin(DUENOS)]
    filas = []
    for nombre, opciones in VARIANTES.items():
        filas += regresiones(*(preparar(m, precios, exposicion, noches, **opciones) for m in (inquilinos, duenos)), nombre)
    pd.DataFrame(filas).round(6).to_csv(TABLAS / "turismo.csv", index=False)
    exposicion.rename("secundarias_2011").round(4).to_csv(TABLAS / "turismo_zonas.csv")
    np.exp(noches).round().rename("noches").rename_axis("anyo").to_csv(TABLAS / "turismo_noches.csv")
