"""Comprobaciones del artículo que no cambian el modelo: cuánto puede fiarse uno de cada pieza.

- logit: ajuste fuera de la muestra (cinco pliegues), calibración por deciles y probabilidades extremas.
- primera_etapa: F robusta de los ingresos como instrumento del gasto, por régimen y definición.
- ingresos: la elasticidad con el ingreso exacto y con el intervalo, en los mismos hogares.
- perfiles: elasticidad de cada régimen al mismo nivel de gasto y cuotas previstas fuera de (0, 1].
- intracelda: qué parte de la covarianza entre el alquiler y los ingresos está dentro de cada celda.
  Es lo que pierde una imputación por medias (proposición 5). Repartir los alquileres al azar dentro
  de la celda la deja en cero, y da el placebo.
"""
import numpy as np
import pandas as pd

from ajustes import ANYOS, REPLICAS, SEMILLA, SORTEOS, TABLAS
from vivienda.calculos.estimar import controles, mcp, robusta
from vivienda.calculos.imputacion import con_valor, limpiar, pendiente
from vivienda.calculos.tenencia import Datos, ajustar_niveles, con_eje, logit, medir_niveles, probabilidades
from vivienda.comun import REGIMENES, cargar, cuantiles, intervalo, media_por_celda, remuestreos

LETRAS = {"A": "", "B": "_b", "C": "_c"}


def comprobar_logit(df):
    datos = Datos(df, "ingresos")
    x, d, w = con_eje(datos.z, datos.t, 1.0), datos.d, datos.peso
    pliegue = np.random.default_rng(SEMILLA).integers(0, 5, len(w))
    fuera, base = np.empty(d.shape), np.empty(d.shape)
    for k in range(5):
        usa = pliegue != k
        fuera[~usa] = probabilidades(x[~usa], logit(x[usa], d[usa], w[usa]))
        base[~usa] = np.average(d[usa], axis=0, weights=w[usa])
    dentro = probabilidades(x, logit(x, d, w))

    def perdida(p):
        return -np.average(np.log((p * d).sum(axis=1)), weights=w)

    r = [("Todos", "perdida_dentro", perdida(dentro)), ("Todos", "perdida_fuera", perdida(fuera)),
         ("Todos", "perdida_sin_modelo", perdida(base)),
         ("Todos", "acierto_fuera", np.average(fuera.argmax(axis=1) == d.argmax(axis=1), weights=w)),
         ("Todos", "acierto_sin_modelo", np.average(base.argmax(axis=1) == d.argmax(axis=1), weights=w)),
         ("Todos", "bajo_1", np.average((fuera < 0.01).any(axis=1), weights=w))]
    for i, grupo in enumerate(REGIMENES):
        decil = np.searchsorted(cuantiles(fuera[:, i], w, np.arange(0.1, 0.95, 0.1)), fuera[:, i])
        previsto, visto = (np.bincount(decil, w * v) / np.bincount(decil, w) for v in (fuera[:, i], d[:, i]))
        r += [(grupo, "minima", fuera[:, i].min()), (grupo, "maxima", fuera[:, i].max()),
              (grupo, "error_medio", np.abs(previsto - visto).mean()),
              (grupo, "error_maximo", np.abs(previsto - visto).max())]
    return pd.DataFrame(r, columns=["grupo", "medida", "valor"]).assign(comprobacion="logit")


def primera_etapa(df):
    filas = []
    for grupo in ("Todos", *REGIMENES):
        p = df[(df["ingreso_intervalo"] > 0) & ((df["grupo"] == grupo) | (grupo == "Todos"))]
        c, w = controles(p).to_numpy(), p["peso"].to_numpy()
        x = np.column_stack([c[:, (c != 0).any(axis=0)], np.log(p["ingreso_intervalo"].to_numpy(float))])
        for d, letra in LETRAS.items():
            y = np.log(p[f"gasto{letra}"].to_numpy())
            b = mcp(x, y, w)
            filas.append({"grupo": grupo, "definicion": d, "medida": "F",
                          "valor": b[-1] ** 2 / robusta(x, y, w, b)[-1, -1]})
    return pd.DataFrame(filas).assign(comprobacion="primera_etapa")


def ingresos(df):
    p = df[(df["ingreso"] > 0) & (df["ingreso_intervalo"] > 0)]
    filas = []
    for nombre, q in (("exacto", p.assign(ingreso_intervalo=p["ingreso"])), ("intervalo", p)):
        datos = Datos(q, "ingresos")
        r = medir_niveles(datos, ajustar_niveles(datos, datos.peso), datos.peso)
        filas += [{"grupo": "Todos", "definicion": d, "medida": nombre,
                   "valor": r["niveles", "Agregada", d, "elasticidad"]} for d in LETRAS]
    filas.append({"grupo": "Todos", "medida": "hogares", "valor": len(p)})
    return pd.DataFrame(filas).assign(comprobacion="ingresos")


def perfiles(df):
    """El mismo gasto en euros para todos los regímenes: percentiles de la población."""
    filas = []
    for d, letra in LETRAS.items():
        gasto = np.log((df[f"gasto{letra}"] / df["uc"]).to_numpy())
        puntos = cuantiles(gasto, df["peso"].to_numpy(), [0.2, 0.5, 0.8])
        media = np.average(controles(df), axis=0, weights=df["peso"])
        for grupo in REGIMENES[:3]:
            f = (df["grupo"] == grupo).to_numpy()
            y, w = (df[f"vivienda{letra}"] / df[f"gasto{letra}"]).to_numpy()[f], df["peso"].to_numpy()[f]
            x = np.column_stack([controles(df).to_numpy()[f], gasto[f] - puntos[1]])
            b = mcp(x, y, w)
            fuera = np.average((x @ b <= 0) | (x @ b > 1), weights=w)
            filas.append({"grupo": grupo, "definicion": d, "medida": "fuera_de_rango", "valor": fuera})
            for q, punto in zip((20, 50, 80), puntos):
                cuota = media @ b[:-1] + b[-1] * (punto - puntos[1])
                filas += [{"grupo": grupo, "definicion": d, "medida": f"P{q}", "valor": 1 + b[-1] / cuota},
                          {"grupo": grupo, "definicion": d, "medida": f"debajo_P{q}",
                           "valor": np.average(gasto[f] <= punto, weights=w)}]
    return pd.DataFrame(filas).assign(comprobacion="perfiles")


def intracelda(df):
    """Alquiler pagado por los inquilinos e imputado a los propietarios, con las mismas celdas."""
    pagan = df[(df["grupo"] == "Alquiler") & (df["alquiler_principal"] > 0) & (df["ingreso_intervalo"] > 0)]
    casos = [("Alquiler", "pagado", pagan.assign(renta=pagan["alquiler_principal"]))]
    for grupo in REGIMENES[:2]:
        p = con_valor(df, grupo)
        casos += [(grupo, "INE", p.assign(renta=p["imputado"])), (grupo, "valor", p.assign(renta=p["valor"]))]
    filas = []
    for grupo, origen, p in casos:
        p = p.reset_index(drop=True)
        z, ln = controles(p).to_numpy(), np.log((p["ingreso_intervalo"] / p["uc"]).to_numpy(float))
        renta, tercio = p["renta"].to_numpy(float), pd.qcut(p["superficie"].rank(method="first"), 3, labels=False)
        celda = p.groupby(["ccaa", "municipio", tercio]).ngroup().to_numpy()

        def medir(w):
            t = limpiar(z, ln, w)[0]
            total = pendiente(renta, t, w)
            entre = pendiente(media_por_celda(renta, celda, w), t, w)
            return [total, entre, total - entre, 1 - entre / total]

        w0 = p["peso"].to_numpy()
        desde, hasta = intervalo(np.array([medir(w) for w in remuestreos(p, REPLICAS["comprobaciones"])]))
        # Placebo: los mismos alquileres, repartidos al azar dentro de la celda
        t, al_azar, generador = limpiar(z, ln, w0)[0], [], np.random.default_rng(SEMILLA)
        orden = np.argsort(celda, kind="stable")
        for _ in range(SORTEOS):
            mezcla = np.empty(len(renta))
            mezcla[orden] = renta[np.lexsort((generador.random(len(renta)), celda))]
            al_azar.append(pendiente(mezcla, t, w0))
        medidas = ["total", "entre", "dentro", "parte_dentro"]
        for m, v, a, b in zip(medidas, medir(w0), desde, hasta):
            filas.append({"grupo": grupo, "definicion": origen, "medida": m, "valor": v, "desde": a, "hasta": b})
        a, b = intervalo(np.array(al_azar))
        filas += [{"grupo": grupo, "definicion": origen, "medida": "azar", "valor": np.mean(al_azar), "desde": a, "hasta": b},
                  {"grupo": grupo, "definicion": origen, "medida": "azar_por_debajo",
                   "valor": np.mean(np.array(al_azar) < medir(w0)[0])}]
    return pd.DataFrame(filas).assign(comprobacion="intracelda")


def main():
    partes = [f(cargar(anyo)).assign(anyo=anyo) for anyo in ANYOS
              for f in (comprobar_logit, primera_etapa, ingresos, perfiles, intracelda)]
    columnas = ["comprobacion", "anyo", "grupo", "definicion", "medida", "valor", "desde", "hasta"]
    pd.concat(partes)[columnas].to_csv(TABLAS / "comprobaciones.csv", index=False)
