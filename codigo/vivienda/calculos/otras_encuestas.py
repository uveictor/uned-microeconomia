"""¿Se repite el resultado en encuestas que no se habían usado? La EPF de 2007 a 2025 (proposición 5).

El rango de los propietarios se propuso con 2024 y 2025 ya vistos. Aquí se repite lo que permiten las demás.
No preguntan el valor de la casa, así que del techo no dicen nada.

El INE no ha imputado siempre igual. En 2016-2023 todos los propietarios recibieron la media de su estrato, sin
su opinión; antes y después, la opinión pesa un 30 %. Eso sirve de prueba: si la proposición 5 es cierta, la
elasticidad oficial tiene que bajar en 2016 y volver a subir en 2024 sin que cambien las preferencias.

Las predicciones se escribieron antes de calcular, en la issue 9 del repositorio.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from datos_publicos import INE

from ajustes import ANYOS_ENCUESTAS, SIN_OPINION, TABLAS
from vivienda.calculos import metodo_ine
from vivienda.calculos.estimar import controles
from vivienda.calculos.imputacion import medir
from vivienda.calculos.imputacion_oficial import DUENOS, VECES, alquiler_medio, limpio, preparar, rasgos
from vivienda.calculos.metodo_ine import PESO
from vivienda.calculos.niveles import elasticidad
from vivienda.comun import intervalo, remuestreos
from vivienda.datos.preparar import COLUMNAS, GRUPOS, INGRESOS
from vivienda.datos.preparar_precios import OTROS_NOMBRES


def leer(anyo):
    """Las mismas columnas que preparar.py, menos las que estas encuestas no tienen."""
    ine = INE()
    h = ine.encuesta("EPF", anyo, "hogar").datos()
    ocupados, estudios, situacion = (next(n for n in nombres if n in h) for nombres in OTROS_NOMBRES)
    h = h[[c for c in COLUMNAS if c in h] + [c for c in (ocupados, estudios, situacion) if c not in COLUMNAS]]
    h = h.set_index("NUMERO")
    g = ine.encuesta("EPF", anyo, "gastos").datos(["NUMERO", "CODIGO", "GASTO"])
    factor = h["FACTOR"]

    def suma(prefijo):
        gasto = g[g["CODIGO"].str.startswith(prefijo)].groupby("NUMERO")["GASTO"].sum()
        return gasto.reindex(h.index).fillna(0) / factor

    gasto = h["GASTOT"] / factor
    assert (gasto - suma("")).abs().max() < 0.01, f"el gasto de {anyo} no cuadra"
    df = pd.DataFrame({
        "anyo": anyo, "peso": factor, "tenencia": h["REGTEN"], "grupo": h["REGTEN"].map(GRUPOS), "gasto": gasto,
        "vivienda": suma("04"), "imputado": suma(("04210", "04211")), "alquiler_principal": suma(("04110", "04111")),
        "gasto_c": gasto - suma("042"), "ccaa": h["CCAA"], "municipio": h["TAMAMU"],
        "miembros": pd.to_numeric(h["NMIEMB"]), "menores": pd.to_numeric(h["NMIEM2"]), "uc": pd.to_numeric(h["UC2"]),
        "edad": h["EDADSP"].astype(int), "mujer": (h["SEXOSP"] == "6").astype(int), "estudios": h[estudios],
        "activo": (h[situacion] == "1").astype(int), "ocupados": pd.to_numeric(h[ocupados]),
        "superficie": pd.to_numeric(h["SUPERF"]).where(lambda s: s > 0),
        "ingreso_intervalo": pd.to_numeric(h["INTERIN"]).map(INGRESOS), "zona": h["ZONARES"],
        "edificio": h["TIPOEDIF"], "habitaciones": h["NHABIT"], "construccion": h["ANNOCON"]})
    return df[(h["GASTMON"] > 0) & (gasto > df["imputado"]) & df["superficie"].notna()].reset_index(drop=True)


def estimar(argumentos):
    anyo, replicas = argumentos
    df = leer(anyo)
    redondas = metodo_ine.pesos_posibles(df[df["imputado"] > 0].reset_index(drop=True))
    p = preparar(df)
    x, z = rasgos(p), controles(p).to_numpy()
    ln = np.log((p["ingreso_intervalo"] / p["uc"]).to_numpy(float))
    vivienda, gasto, imputado, estrato, opinion, paga = (
        p[c].to_numpy(float) for c in ("vivienda", "gasto", "imputado", "estrato", "opinion", "alquiler_principal"))
    peso_media = 1 if anyo in SIN_OPINION else 1 - PESO
    inq = np.flatnonzero(p["grupo"] == "Alquiler")

    def con(alquiler, f, t, w):
        """Elasticidad de esos propietarios con otro alquiler, sin cambiar la media."""
        cambio = alquiler[f] * np.average(imputado[f], weights=w) / np.average(alquiler[f], weights=w) - imputado[f]
        return elasticidad(vivienda[f] + cambio, gasto[f] + cambio, t, w)

    def todo(w):
        r = {}
        medio = alquiler_medio(p, x, w)
        t, wi = limpio(z[inq], ln[inq], w[inq]), w[inq]
        error = paga[inq] - medio * np.average(paga[inq], weights=wi) / np.average(medio, weights=wi)
        _, r["Alquiler", "verdadera"], r["Alquiler", "ine"] = medir(vivienda[inq], gasto[inq], peso_media * error, t, wi)
        r["Alquiler", "diferencia"] = r["Alquiler", "verdadera"] - r["Alquiler", "ine"]
        for g in DUENOS:
            f = np.flatnonzero((p["grupo"] == g) & np.isfinite(estrato))
            t, wf = limpio(z[f], ln[f], w[f]), w[f]
            r[g, "ine"], r[g, "solo_media"] = con(imputado, f, t, wf), con(estrato, f, t, wf)
            if anyo not in SIN_OPINION:
                f = np.flatnonzero((p["grupo"] == g) & p["responde"])
                t, wf = limpio(z[f], ln[f], w[f]), w[f]
                r[g, "ine_responde"], r[g, "opinion"] = con(imputado, f, t, wf), con(opinion, f, t, wf)
                r[g, "diferencia"] = r[g, "opinion"] - r[g, "ine_responde"]
        return r

    punto = todo(p["peso"].to_numpy())
    replica = np.array([list(todo(w).values()) for w in remuestreos(p, replicas)])
    desde, hasta = intervalo(replica)
    tabla = pd.DataFrame(list(punto), columns=["grupo", "medida"]).assign(
        periodo=str(anyo), valor=list(punto.values()), desde=desde, hasta=hasta, error=replica.std(axis=0))
    dueno = p[p["grupo"].isin(DUENOS)]
    metro = (dueno["imputado"] / 12 / dueno["superficie"]).round(5)
    repetido = (metro.map(metro.value_counts()) >= 8) & (dueno.groupby(metro)["superficie"].transform("nunique") >= 3)
    metodo = pd.DataFrame({"grupo": "Método", "periodo": str(anyo),
                           "medida": ["peso", "redondas", "reconstruido", "solo_media"],
                           "valor": [redondas.idxmax(), redondas.max(), dueno["estrato"].notna().mean(), repetido.mean()]})
    return pd.concat([tabla, metodo])


def combinar(d, periodo, pesos):
    """Una combinación de varios años. Cada hogar está dos seguidos: los años contiguos no son independientes.

    Los pares sí lo son entre ellos, y los impares también. Entre las dos mitades se supone la mayor dependencia.
    """
    d = d[d["periodo"].astype(int).isin(pesos)]
    anyo = d["periodo"].astype(int)
    c = anyo.map(pesos)
    error = sum(np.sqrt(((c * d["error"])[anyo % 2 == k] ** 2).sum()) for k in (0, 1))
    valor = (c * d["valor"]).sum()
    return {"grupo": d["grupo"].iloc[0], "medida": d["medida"].iloc[0], "periodo": periodo, "valor": valor,
            "error": error, "desde": valor - 1.96 * error, "hasta": valor + 1.96 * error}


def resumir(tabla):
    """Medias por periodo y el escalón: 2016-2023 menos los demás años."""
    con_opinion = [a for a in ANYOS_ENCUESTAS if a not in SIN_OPINION]
    periodos = {"2007-2015": range(2007, 2016), "2016-2023": SIN_OPINION, "2007-2023": range(2007, 2024)}
    filas = []
    for (_, medida), d in tabla[tabla["grupo"] != "Método"].groupby(["grupo", "medida"], sort=False):
        hay = set(d["periodo"].astype(int))
        filas += [combinar(d, n, dict.fromkeys(anyos, 1 / len(anyos))) for n, anyos in periodos.items() if set(anyos) <= hay]
        if medida in ("ine", "solo_media"):
            filas.append(combinar(d, "escalon", {**dict.fromkeys(SIN_OPINION, 1 / len(SIN_OPINION)),
                                                 **dict.fromkeys(con_opinion, -1 / len(con_opinion))}))
    return pd.DataFrame(filas)


def main(replicas=VECES):
    with ProcessPoolExecutor(4) as procesos:
        tabla = pd.concat(procesos.map(estimar, ((a, replicas) for a in ANYOS_ENCUESTAS)))
    tabla = pd.concat([tabla, resumir(tabla)])
    columnas = ["periodo", "grupo", "medida", "valor", "desde", "hasta"]
    tabla[columnas].round(6).to_csv(TABLAS / "otras_encuestas.csv", index=False)
