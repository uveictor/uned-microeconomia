"""El alquiler municipal: precio y cantidad por separado, y el AIDS con precios de zona.

La EPF no dice el municipio, pero sí la comunidad y el tamaño del municipio. La librería datos_publicos da
el alquiler por metro cuadrado con ese detalle (alquiler_por_zona), de 2011 a 2024. Dos comparaciones:

- «Entre zonas»: municipios de distinto tamaño, dentro de una comunidad y un año.
- «En el tiempo»: cómo cambia cada zona, descontado lo que cambia en toda España.

Las reglas se escribieron antes de estimar, en la issue 9 del repositorio.
"""
import numpy as np
import pandas as pd
from datos_publicos import alquiler_por_zona

from ajustes import ANYOS_ALQUILERES, TABLAS
from vivienda.calculos.precios import (
    AMBAS,
    BIENES,
    DEMAS,
    DUENOS,
    Sistema,
    cargar,
    contraste,
    controles,
    efectos,
    elasticidades,
    leer_precios,
    matriz_restricciones,
    tabla,
)

VERSIONES = {"Entre zonas": "comunidad por año", "En el tiempo": "zona y año"}
ZONA = ["ccaa", "municipio", "anyo"]


def leer_zonas(desde, hasta):
    """Euros al mes por metro cuadrado de cada comunidad, tamaño de municipio y año."""
    z = alquiler_por_zona(desde, hasta).rename(columns={"Comunidad_codigo": "ccaa", "Tamaño del municipio_codigo": "municipio"})
    return z.assign(anyo=z["fecha"].dt.year).query("ccaa < '18'").set_index(ZONA).sort_index()


def precios_de_zona(zonas, version):
    """Logaritmo de los cinco precios en cada zona y año. El del alquiler, con su nivel."""
    ln = np.log(zonas["valor"])
    if version == "Entre zonas":    # los del IPC son iguales en toda la comunidad: los absorben los efectos fijos
        return pd.DataFrame({b: ln - ln.mean() if b == "alquiler" else 0.0 for b in BIENES})
    otros = leer_precios().reset_index()
    p = zonas.reset_index()[ZONA].merge(otros, on=["ccaa", "anyo"]).set_index(ZONA).sort_index()
    p["alquiler"] = ln
    return p[BIENES] - p.groupby(["ccaa", "municipio"])[BIENES].transform("mean")


def precio_y_cantidad(df, precios, version):
    """Alquiler por metro, metros y alquiler de cada inquilino, según el precio de su zona y su gasto.

    El gasto se instrumenta con los ingresos. Los productos cruzados se guardan por comunidad, para poder
    quitar una cada vez sin volver a los hogares.
    """
    df = df[df["ingreso_intervalo"].notna() & df["superficie"].notna()]
    celdas = pd.MultiIndex.from_frame(df[ZONA])
    df, celdas = df[celdas.isin(precios.index)], celdas[celdas.isin(precios.index)]
    renta, metros = np.log(df["principal"] / 12), np.log(df["superficie"])
    y = np.column_stack([renta - metros, metros, renta])
    unicas = celdas.unique()
    fijos = efectos(unicas, VERSIONES[version])[unicas.get_indexer(celdas)]
    otros = [b for b in BIENES if precios[b].any()]
    z = np.column_stack([controles(df, tamano=version == "Entre zonas"), fijos, precios.loc[celdas, otros]])
    gasto, ingreso = (np.log(df[c] / df["uc"]).to_numpy(float)[:, None] for c in ("gasto", "ingreso_intervalo"))
    w, ccaa = df["peso"].to_numpy()[:, None], df["ccaa"].to_numpy()
    datos, k = np.hstack([z, gasto, ingreso, y]), z.shape[1]
    trozos = {c: (datos[ccaa == c] * w[ccaa == c]).T @ datos[ccaa == c] for c in np.unique(ccaa)}
    precio = k - len(otros)

    def ajuste(fuera=None):
        m = sum(t for c, t in trozos.items() if c != fuera)
        vivas = [i for i in range(k) if m[i, i] > 1e-9 * m[0, 0]]
        x, zz = [*vivas, k], [*vivas, k + 1]
        # Los efectos fijos de la comunidad que falta sobran; pinv los reparte sin tocar al precio
        b = np.linalg.pinv(m[np.ix_(zz, x)], rcond=1e-11) @ m[zz][:, k + 2:]
        return b[[vivas.index(precio), len(vivas)]].T.ravel()

    nombres = [(m, q) for m in ("Alquiler por metro", "Metros", "Alquiler") for q in ("precio", "gasto")]
    return tabla(nombres, ajuste(), np.array([ajuste(c) for c in trozos]), version=version, hogares=len(df))


def sistema(df, precios, version):
    """El AIDS de cinco bienes de los inquilinos con el alquiler de su zona."""
    s = Sistema(df, precios, BIENES, "gasto", VERSIONES[version], instrumento=True)
    restricciones = () if version == "Entre zonas" else AMBAS
    comunes = {"version": version, "hogares": s.hogares}
    pruebas = []
    if restricciones:
        libre = s.replicar(lambda u: s.ajustar(u)["gamma"][:-1].ravel())
        pruebas = [{**comunes, "sistema": "Inquilinos", "contraste": c, **contraste(*libre, matriz_restricciones(s.n, r))}
                   for c, r in (("Homogeneidad", AMBAS[:1]), ("Simetría", AMBAS[1:]), ("Homogeneidad y simetría", AMBAS))]

    def medidas(u):
        m = s.ajustar(u, restricciones)
        gasto, marshall, hicks = elasticidades(m)
        return np.concatenate([gasto, marshall[:, 0], hicks[:, 0]])

    nombres = [(m, b) for m in ("gasto", "marshall_alquiler", "hicks_alquiler") for b in BIENES]
    return tabla(nombres, *s.replicar(medidas), **comunes), pruebas


def demas_bienes(muestras, precios, version):
    """Proposición 6 con el alquiler de la zona."""
    tablas, pruebas, ceros = [], [], np.eye(4)[:3]
    for quien, df in muestras.items():
        s = Sistema(df, precios, DEMAS, "demas", VERSIONES[version], extra=["alquiler"], instrumento=True)

        def respuesta(u, s=s):
            m = s.ajustar(u)
            return m["extra"][:, 0] / m["cuota"]

        comunes = {"version": version, "hogares": s.hogares}
        r = s.replicar(respuesta)
        tablas.append(tabla([(quien, b) for b in DEMAS], *r, **comunes))
        pruebas.append({**comunes, "sistema": quien, "contraste": "Precio del alquiler", **contraste(*r, ceros)})
    return pd.concat(tablas), pruebas


def main():
    df, zonas = cargar(), leer_zonas(*ANYOS_ALQUILERES)
    zonas.reset_index()[[*ZONA, "municipios", "valor"]].round(4).to_csv(TABLAS / "municipios_alquiler.csv", index=False)
    muestras = {"Inquilinos": df[(df["grupo"] == "Alquiler") & (df["principal"] > 0)],
                "Propietarios": df[df["grupo"].isin(DUENOS) & (df["imputado"] > 0)]}
    cantidad, elasticidad, demas, pruebas = [], [], [], []
    for version in VERSIONES:
        p = precios_de_zona(zonas, version)
        cantidad.append(precio_y_cantidad(muestras["Inquilinos"], p, version))
        e, c = sistema(muestras["Inquilinos"], p, version)
        d, c2 = demas_bienes(muestras, p, version)
        elasticidad.append(e)
        demas.append(d)
        pruebas += c + c2
    for nombre, t in (("cantidad", pd.concat(cantidad)), ("elasticidades", pd.concat(elasticidad)),
                      ("demas_bienes", pd.concat(demas)), ("contrastes", pd.DataFrame(pruebas))):
        t.round(6).to_csv(TABLAS / f"municipios_{nombre}.csv", index=False)
