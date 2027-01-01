"""Los dos supuestos del rango de los propietarios, comprobados con datos españoles (proposición 5).

Techo: el alquiler no crece más deprisa que el valor de la casa. Se mide k, la elasticidad del alquiler al
valor, entre provincias, entre zonas de la encuesta y casa a casa.
Suelo: los propietarios con más ingresos no exageran más el alquiler de su casa. Se mira si la opinión se
acerca al centro cuando cambia el alquiler de mercado, y se compara con lo que pagan los inquilinos.

Con eso se calcula una escalera: qué rango sale con cada supuesto que se añade (Manski, 2003).
Las reglas se escribieron antes de calcular, en la issue 9 del repositorio.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from datos_publicos import MinisterioVivienda

from ajustes import ANYOS, RENTABILIDAD, REPLICAS, SEMILLA, TABLAS
from vivienda.calculos.estimar import controles
from vivienda.calculos.imputacion import con_valor, pendiente
from vivienda.calculos.imputacion_oficial import DUENOS, VECES, ajustar, limpio, preparar
from vivienda.calculos.municipios import leer_zonas
from vivienda.comun import cargar, intervalo, media_por_celda, remuestreos

MINIMO = 30                      # propietarios con valor declarado para usar una zona


def recta(x, y, w):
    """Pendientes directa e inversa de y sobre x. La inversa es la que sale si todo el error está en y."""
    dx, dy = x - np.average(x, weights=w), y - np.average(y, weights=w)
    xy = (w * dx * dy).sum()
    return xy / (w * dx * dx).sum(), (w * dy * dy).sum() / xy


def por_lugares(x, y, w, replicas=REPLICAS["lugares"]):
    """La recta y su intervalo, remuestreando los lugares enteros."""
    azar = np.random.default_rng(SEMILLA)
    muestras = (azar.integers(0, len(x), len(x)) for _ in range(replicas))
    desde, hasta = intervalo(np.array([recta(x[i], y[i], w[i]) for i in muestras]))
    return pd.DataFrame({"medida": ["k", "k_inversa"], "valor": recta(x, y, w), "desde": desde, "hasta": hasta,
                         "lugares": len(x)})


def provincias(anyo=2024):
    """Alquiler y valor tasado por metro en cada provincia. El alquiler, con los municipios según sus viviendas."""
    ministerio = MinisterioVivienda()
    d = ministerio.tabla("VDP001").datos(desde=anyo, hasta=anyo)
    d = d[d["Medida"].isin(["Mediana", "Recuento"])].pivot_table(
        index=["Provincia_codigo", "Municipio_codigo", "Tipo de vivienda"], columns="Dato", values="valor").dropna()
    d["ln"] = np.log(d["Alquiler mensual"] / d["Superficie"]) * d["Viviendas alquiladas"]
    d = d.groupby("Provincia_codigo")[["ln", "Viviendas alquiladas"]].sum()
    v = ministerio.tabla("VDP006").datos({"Nivel": "Provincia"}, desde=anyo, hasta=anyo)
    d["valor"] = np.log(v.groupby("Provincia_codigo")["valor"].mean())
    d = d.dropna()
    return d["valor"].to_numpy(), (d["ln"] / d["Viviendas alquiladas"]).to_numpy(), d["Viviendas alquiladas"].to_numpy()


def zonas(df, mercado):
    """Lo mismo en las zonas de la encuesta, con el valor que declaran los propietarios."""
    p = pd.concat([con_valor(df, g) for g in DUENOS])
    p = p.assign(ln=np.log(p["valor"] / p["superficie"]) * p["peso"])
    d = p.groupby(["ccaa", "municipio"]).agg(ln=("ln", "sum"), peso=("peso", "sum"), hogares=("ln", "size"))
    d = d[d["hogares"] >= MINIMO].join(np.log(mercado).rename("alquiler"), how="inner")
    return (d["ln"] / d["peso"]).to_numpy(), d["alquiler"].to_numpy(), d["peso"].to_numpy()


def extremos(h, x, bajo, alto, t, w):
    """La menor y la mayor elasticidad si cada alquiler puede estar en cualquier punto entre bajo y alto.

    El caso extremo asigna un límite a los hogares por debajo de un nivel de ingresos y el otro a los demás.
    Se prueban todos los niveles. h y x son la vivienda y el gasto sin contar la casa propia.
    """
    orden = np.argsort(t, kind="stable")
    h, x, bajo, alto, t, w = (v[orden] for v in (h, x, bajo, alto, t, w))

    def recorrer(antes, despues):
        def suma(peso):
            total = np.r_[0, np.cumsum(peso * antes)] + (peso * despues).sum() - np.r_[0, np.cumsum(peso * despues)]
            return total
        media, cov = suma(w), suma(w * t)
        return ((w * t * h).sum() + cov) / ((w * h).sum() + media) / (((w * t * x).sum() + cov) / ((w * x).sum() + media))
    return recorrer(alto, bajo).min(), recorrer(bajo, alto).max()


def casa_a_casa(p, replicas):
    """k entre la opinión del alquiler y el valor declarado, dentro de cada zona."""
    q = p[p["grupo"].isin(DUENOS) & p["responde"] & (p["valor"] / p["superficie"]).between(200, 15000)].reset_index(drop=True)
    celda = q.groupby(["ccaa", "municipio"]).ngroup().to_numpy()
    x, y = np.log(q["valor"].to_numpy(float)), np.log(q["opinion"].to_numpy(float))

    def k(w):
        return recta(x - media_por_celda(x, celda, w), y - media_por_celda(y, celda, w), w)
    desde, hasta = intervalo(np.array([k(w) for w in remuestreos(q, replicas)]))
    return pd.DataFrame({"medida": ["k", "k_inversa"], "valor": k(q["peso"].to_numpy()), "desde": desde, "hasta": hasta,
                         "lugares": len(q)})


def opinion_y_mercado(p, mercado, replicas):
    """Cuánto cambia la opinión, y cuánto lo que se paga, cuando el alquiler de mercado de la zona es mayor.

    Los controles son los del hogar, sin el territorio, que absorbería el precio. Se remuestrean zonas enteras.
    """
    lugar = pd.MultiIndex.from_frame(p[["ccaa", "municipio"]])
    p = p.assign(ln_mercado=np.log(mercado.reindex(lugar).to_numpy(float)))
    p = p[p["ln_mercado"].notna()].reset_index(drop=True)
    pares = {"Alquiler": p["alquiler_principal"], "Propietarios": p["opinion"]}
    cual = {"Alquiler": p["grupo"] == "Alquiler", "Propietarios": p["grupo"].isin(DUENOS) & p["responde"]}
    zona = p.groupby(["ccaa", "municipio"]).ngroup().to_numpy()
    d, r = {}, {}
    for g, v in pares.items():
        q = p[cual[g]]
        z = controles(q)
        z = z[[c for c in z if not c.startswith(("ccaa", "municipio"))]].to_numpy()
        ln = np.log(q["ingreso_intervalo"] / q["uc"]).to_numpy(float)
        y = np.log(v[cual[g]] / 12 / q["superficie"]).to_numpy(float)
        d[g] = z, ln, q["ln_mercado"].to_numpy(), y, q["peso"].to_numpy(), zona[cual[g]]

    def todo(veces):
        r = {}
        for g, (z, ln, m, y, peso, lugar) in d.items():
            w = peso * veces[lugar]
            r[g, "pendiente"] = ajustar(np.column_stack([z, m]), y, w)[-1]
            r[g, "exceso"] = ajustar(np.column_stack([z, ln]), y - m, w)[-1]    # fuera de las reglas: con los ingresos
        for medida in ("pendiente", "exceso"):
            r["Diferencia", medida] = r["Propietarios", medida] - r["Alquiler", medida]
        return r
    azar, n = np.random.default_rng(SEMILLA), zona.max() + 1
    punto = todo(np.ones(n))
    desde, hasta = intervalo(np.array([list(todo(np.bincount(azar.integers(0, n, n), minlength=n)).values())
                                       for _ in range(replicas)]))
    r = pd.DataFrame(list(punto), columns=["grupo", "medida"])
    return r.assign(valor=list(punto.values()), desde=desde, hasta=hasta, lugares=n)


def exageracion(p, replicas):
    """Cuánto más tendría que exagerar un hogar al doblar sus ingresos para que acertara el dato del INE y no él."""
    filas = []
    for grupo in DUENOS:
        q = p[(p["grupo"] == grupo) & p["responde"]].reset_index(drop=True)
        z, ln = controles(q).to_numpy(), np.log((q["ingreso_intervalo"] / q["uc"]).to_numpy(float))
        opinion, imputado = (q[c].to_numpy(float) for c in ("opinion", "imputado"))

        def cuanto(w):
            t = limpio(z, ln, w)
            return [2 ** ((pendiente(opinion, t, w) - pendiente(imputado, t, w)) / np.average(t * t, weights=w)) - 1]
        desde, hasta = intervalo(np.array([cuanto(w) for w in remuestreos(q, replicas)]))
        filas.append(pd.DataFrame({"grupo": grupo, "medida": "exageracion", "valor": cuanto(q["peso"].to_numpy()),
                                   "desde": desde, "hasta": hasta}))
    return pd.concat(filas)


def escalera(df, ks, replicas):
    """El rango sin suponer ninguna dirección, y el techo con la k más baja y la más alta que admiten los datos."""
    filas = []
    for grupo in DUENOS:
        p = con_valor(df, grupo)
        z, ln = controles(p).to_numpy(), np.log((p["ingreso_intervalo"] / p["uc"]).to_numpy(float))
        zona = p.groupby(["ccaa", "municipio"]).ngroup().to_numpy()
        imputado, vivienda, gasto, valor = (p[c].to_numpy(float) for c in ("imputado", "vivienda", "gasto", "valor"))

        def todo(w):
            t = limpio(z, ln, w)
            r = dict(zip(("sin_direccion_desde", "sin_direccion_hasta"), extremos(
                vivienda - imputado, gasto - imputado, *(e * valor for e in RENTABILIDAD), t, w)))
            for nombre, e in (("techo", 1), ("techo_bajo", ks[0]), ("techo_alto", ks[1])):
                alquiler = valor ** e
                cambio = alquiler * media_por_celda(imputado, zona, w) / media_por_celda(alquiler, zona, w) - imputado
                r[nombre] = pendiente(vivienda + cambio, t, w) / pendiente(gasto + cambio, t, w)
            return r
        punto = todo(p["peso"].to_numpy())
        desde, hasta = intervalo(np.array([list(todo(w).values()) for w in remuestreos(p, replicas)]))
        filas.append(pd.DataFrame({"grupo": grupo, "medida": list(punto), "valor": list(punto.values()),
                                   "desde": desde, "hasta": hasta}))
    return pd.concat(filas)


def encuesta(argumentos):
    anyo, ks, mercado, replicas = argumentos
    df = cargar(anyo)
    p = preparar(df)
    return pd.concat([casa_a_casa(p, replicas).assign(parte="casas"),
                      opinion_y_mercado(p, mercado, replicas).assign(parte="opinion"),
                      exageracion(p, replicas).assign(parte="escalera"),
                      escalera(df, ks, replicas).assign(parte="escalera")]).assign(anyo=anyo)


def main(replicas=VECES):
    mercado = leer_zonas(2024, 2024).xs(2024, level="anyo")["valor"]    # los de 2025 aún no están
    tablas = [por_lugares(*provincias()).assign(parte="provincias", anyo=2024)]
    tablas += [por_lugares(*zonas(cargar(a), mercado)).assign(parte="zonas", anyo=a) for a in ANYOS]
    entre = pd.concat(tablas).query("medida == 'k'")
    ks = entre["desde"].min(), entre["hasta"].max()
    with ProcessPoolExecutor(2) as procesos:
        tablas += procesos.map(encuesta, ((a, ks, mercado, replicas) for a in ANYOS))
    tabla = pd.concat(tablas)
    tabla[["parte", "anyo", "grupo", "medida", "valor", "desde", "hasta", "lugares"]].round(6).to_csv(
        TABLAS / "supuestos.csv", index=False)
