"""Cuánto se equivoca el método del INE, y qué cambia en los propietarios al corregirlo (proposición 5).

metodo_ine.py separa las dos partes del alquiler imputado. Aquí se usan de dos maneras:

- Propietarios: la elasticidad con cada parte por separado, sin suponer nada de los inquilinos.
- Inquilinos: se les aplica el método del INE y se compara con lo que pagan. De ahí sale λ, también dando más
  peso a los que se parecen a los propietarios. Con ella se corrige la elasticidad de estos.

La zona del inquilino no se conoce. Se predice su precio con los propietarios de casas del mismo tamaño.
Las reglas se escribieron antes de estimar, en la issue 9 del repositorio.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from ajustes import ANYOS, REPLICAS, TABLAS
from vivienda.calculos.estimar import controles
from vivienda.calculos.imputacion import medir, pendiente
from vivienda.calculos.metodo_ine import PESO, TAMANOS, separar
from vivienda.calculos.teoria import elasticidad_verdadera
from vivienda.comun import REGIMENES, cargar, cuantiles, intervalo, quintil, remuestreos

VECES = REPLICAS["imputacion_oficial"]
DUENOS = REGIMENES[:2]


def preparar(df):
    """Inquilinos y propietarios con ingresos. A los propietarios se les separan las dos partes del imputado."""
    df = df[(df["ingreso_intervalo"] > 0)]
    paga = df[(df["grupo"] == "Alquiler") & (df["alquiler_principal"] > 0) & (df["gasto_c"] > df["alquiler_principal"])]
    posee = separar(df[df["grupo"].isin(DUENOS) & (df["imputado"] > 0)].reset_index(drop=True))
    p = pd.concat([paga, posee], ignore_index=True)
    p["tamano"] = pd.cut(p["superficie"], [-np.inf, *(h for _, h in TAMANOS.values())], right=False, labels=False)
    p["responde"] = p["responde"].eq(True)
    return p


def rasgos(p, con_hogar=True):
    """Lo que describe la casa, el lugar y, si se pide, el hogar. Centrado para que el logit converja bien."""
    lugar = p["ccaa"] + "_" + p["municipio"]
    x = pd.get_dummies(pd.concat([lugar.rename("lugar"), p[["zona", "edificio", "habitaciones", "construccion"]]], axis=1)
                       .astype(str), drop_first=True).astype(float)
    x["m2"], x["m2_2"] = p["superficie"] / 100, (p["superficie"] / 100) ** 2
    if con_hogar:
        hogar = controles(p).drop(columns="constante")
        x = x.join(hogar[[c for c in hogar if not c.startswith(("ccaa", "municipio"))]])
        x["ln_ingreso"] = np.log(p["ingreso_intervalo"] / p["uc"])
        x["ln_ingreso2"] = (x["ln_ingreso"] - x["ln_ingreso"].mean()) ** 2
    x = (x - x.mean()) / x.std().replace(0, 1)
    return np.column_stack([np.ones(len(p)), x.to_numpy()])


def ajustar(x, y, w):
    """Mínimos cuadrados con una penalización mínima: en una réplica puede faltar algún lugar."""
    xw = x * w[:, None]
    return np.linalg.solve(xw.T @ x + 1e-6 * w.sum() * np.eye(x.shape[1]), xw.T @ y)


def limpio(z, t, w):
    """Los recursos sin lo que explican los controles."""
    return t - z @ ajustar(z, t, w)


def parecido(x, dueno, w):
    """Peso para que los inquilinos se parezcan a los propietarios: la razón de probabilidades de un logit."""
    w = w / w.sum()
    b, freno = np.zeros(x.shape[1]), 1e-4 * np.eye(x.shape[1])
    for _ in range(40):
        q = 1 / (1 + np.exp(-np.clip(x @ b, -30, 30)))
        paso = np.linalg.solve((x * (w * q * (1 - q))[:, None]).T @ x + freno, x.T @ (w * (dueno - q)) - freno @ b)
        b += paso
        if np.abs(paso).max() < 1e-6:
            break
    return np.exp(np.clip(x @ b, -30, 30))


def recortar(razon, w):
    usa = w > 0
    return np.minimum(razon, cuantiles(razon[usa], w[usa], [0.99])[0])


def grupos_de_prueba(i):
    """Repartos de los inquilinos para comprobar la corrección en unos con lo aprendido de los demás."""
    ingreso = (i["ingreso_intervalo"] / i["uc"]).to_numpy()
    tercio = np.searchsorted(cuantiles(ingreso, i["peso"].to_numpy(), [1 / 3, 2 / 3]), ingreso)
    municipio = i["municipio"].astype(int).to_numpy()
    edad, miembros, piso = i["edad"].to_numpy(), i["miembros"].to_numpy(), i["edificio"].isin(["3", "4"]).to_numpy()
    return {"Menos de 40 años": edad < 40, "De 40 a 54 años": (edad >= 40) & (edad < 55), "55 años o más": edad >= 55,
            "Una persona": miembros == 1, "Dos personas": miembros == 2, "Tres o más": miembros >= 3,
            "Casa": ~piso, "Piso": piso, "Municipio de 100 000 o más": municipio == 1,
            "Municipio menor": municipio > 1, "Ingresos bajos": tercio == 0, "Ingresos medios": tercio == 1,
            "Ingresos altos": tercio == 2, **{n: i["tamano"].to_numpy() == k for k, n in enumerate(TAMANOS)}}


def alquiler_medio(p, matriz, w):
    """El precio del estrato, predicho con los propietarios, por los metros de cada inquilino."""
    m, tamano, estrato = (p[c].to_numpy(float) for c in ("superficie", "tamano", "estrato"))
    inq = np.flatnonzero(p["grupo"] == "Alquiler")
    r = np.zeros(len(inq))
    for t in range(len(TAMANOS)):
        de = np.flatnonzero((tamano == t) & np.isfinite(estrato))
        a = inq[tamano[inq] == t]
        r[tamano[inq] == t] = matriz[a] @ ajustar(matriz[de], estrato[de] / m[de], w[de]) * m[a]
    return r


def estimar(argumentos):
    anyo, replicas = argumentos
    p = preparar(cargar(anyo))
    es = {g: np.flatnonzero(p["grupo"] == g) for g in ("Alquiler", *DUENOS)}
    x, casa = rasgos(p), rasgos(p, con_hogar=False)
    z = controles(p).to_numpy()
    ln = np.log((p["ingreso_intervalo"] / p["uc"]).to_numpy(float))
    vivienda, gasto = (p[c].to_numpy(float) for c in ("vivienda", "gasto"))
    alquiler = np.where(p["grupo"] == "Alquiler", p["alquiler_principal"], p["imputado"])
    estrato, opinion, responde = p["estrato"].to_numpy(float), p["opinion"].to_numpy(float), p["responde"].to_numpy(bool)
    inq = es["Alquiler"]
    pruebas = grupos_de_prueba(p.loc[inq])

    def media(v, w):
        return np.average(v, weights=w)

    def todo(w):
        r = {}
        # 1. Propietarios, con cada parte por separado
        for g in DUENOS:
            f = es[g]
            r[g, "ine_todos"] = _e(vivienda[f], gasto[f], limpio(z[f], ln[f], w[f]), w[f])
            f = f[responde[f]]
            t, wf, resto_h, resto_x = limpio(z[f], ln[f], w[f]), w[f], vivienda[f] - alquiler[f], gasto[f] - alquiler[f]
            media_ine = media(alquiler[f], wf)
            c = {}
            for nombre, v in (("estrato", estrato[f]), ("ine", alquiler[f]), ("opinion", opinion[f])):
                igual = v * media_ine / media(v, wf)
                r[g, nombre], c[nombre] = _e(resto_h + igual, resto_x + igual, t, wf), media((resto_h + igual) * t, wf)
                r[g, f"{nombre}_sin_igualar"] = _e(resto_h + v, resto_x + v, t, wf)
            r[g, "lambda_estrato"], r[g, "lambda_ine"] = 1 - c["estrato"] / c["opinion"], 1 - c["ine"] / c["opinion"]
            r[g, "diferencia"] = r[g, "opinion"] - r[g, "ine"]
            # 6. A quién afecta, según la opinión
            cambio = opinion[f] * media_ine / media(opinion[f], wf) - alquiler[f]
            for k, v in enumerate(_por_quintil(cambio, t, wf), 1):
                r[g, f"euros_opinion_{k}"] = v
        # 2. Inquilinos con el método del INE
        wi, ti = w[inq], limpio(z[inq], ln[inq], w[inq])
        hi, xi, ai = vivienda[inq], gasto[inq], alquiler[inq]
        cambios = {}
        for nombre, matriz in (("lugar", casa), ("hogar", x)):
            s = alquiler_medio(p, matriz, w)
            r["Alquiler", f"escala_{nombre}"] = media(ai, wi) / media(s, wi)
            cambios[nombre] = (1 - PESO) * (ai - s * r["Alquiler", f"escala_{nombre}"])
            r["Alquiler", f"lambda_{nombre}"], r["Alquiler", "verdadera"], r["Alquiler", f"medida_{nombre}"] = medir(
                hi, xi, cambios[nombre], ti, wi)
        cambio = cambios["hogar"]
        # 3 y 4. Con los inquilinos parecidos a cada tipo de propietario, y la corrección
        for g in DUENOS:
            f = es[g]
            usa = np.concatenate([inq, f])
            razon = parecido(x[usa], np.r_[np.zeros(len(inq)), np.ones(len(f))], w[usa])[:len(inq)]
            wp = wi * recortar(razon, wi)
            t = limpio(z[inq], ln[inq], wp)
            igual = (1 - PESO) * (ai - (ai - cambio / (1 - PESO)) * media(ai, wp) / media(ai - cambio / (1 - PESO), wp))
            parte, r[g, "inquilinos_verdadera"], r[g, "inquilinos_medida"] = medir(hi, xi, igual, t, wp)
            r[g, "lambda"] = parte
            r[g, "efectivos"] = wp.sum() ** 2 / (wp ** 2).sum()
            e, cuota = r[g, "ine_todos"], media(vivienda[f], w[f]) / media(gasto[f], w[f])
            r[g, "corregida"] = elasticidad_verdadera(e, cuota, parte)
            r[g, "corregida_todos"] = elasticidad_verdadera(e, cuota, r["Alquiler", "lambda_hogar"])
            t = limpio(z[f], ln[f], w[f])
            recta = media(vivienda[f] * t, w[f]) * parte / (1 - parte) / media(t * t, w[f]) * t
            for k, v in enumerate(_por_quintil(recta, t, w[f]), 1):
                r[g, f"euros_{k}"] = v
            for k, v in enumerate(_por_quintil(alquiler[f], t, w[f]), 1):
                r[g, f"imputado_{k}"] = v
        # 6. La misma recta en los inquilinos, donde se puede comparar con lo que de verdad pagan de más o de menos
        parte = r["Alquiler", "lambda_hogar"]
        recta = media((hi - cambio) * ti, wi) * parte / (1 - parte) / media(ti * ti, wi) * ti
        for k, (a, b) in enumerate(zip(_por_quintil(recta, ti, wi), _por_quintil(cambio, ti, wi)), 1):
            r["Alquiler", f"euros_{k}"], r["Alquiler", f"euros_reales_{k}"] = a, b
        # 5. Se corrige a cada grupo de inquilinos con la λ de los demás
        errores = []
        for nombre, dentro in pruebas.items():
            fuera = ~dentro
            t = limpio(z[inq][fuera], ln[inq][fuera], wi[fuera])
            parte = medir(hi[fuera], xi[fuera], cambio[fuera], t, wi[fuera])[0]
            t = limpio(z[inq][dentro], ln[inq][dentro], wi[dentro])
            _, verdadera, medida = medir(hi[dentro], xi[dentro], cambio[dentro], t, wi[dentro])
            cuota = media((hi - cambio)[dentro], wi[dentro]) / media((xi - cambio)[dentro], wi[dentro])
            corregida = elasticidad_verdadera(medida, cuota, parte)
            r[nombre, "verdadera"], r[nombre, "medida"], r[nombre, "corregida"] = verdadera, medida, corregida
            errores.append((abs(medida - verdadera), abs(corregida - verdadera)))
        r["Prueba", "error_medida"], r["Prueba", "error_corregida"] = np.mean(errores, axis=0)
        return r

    peso = p["peso"].to_numpy()
    punto = todo(peso)
    muestra = np.array([list(todo(w).values()) for w in remuestreos(p, replicas)])
    desde, hasta = intervalo(muestra)
    tabla = pd.DataFrame({"anyo": anyo, "grupo": [g for g, _ in punto], "medida": [n for _, n in punto],
                          "valor": punto.values(), "desde": desde, "hasta": hasta})
    return tabla, equilibrio(p, x, es, peso).assign(anyo=anyo)


def _e(h, gasto, t, w):
    return pendiente(h, t, w) / pendiente(gasto, t, w)


def _por_quintil(v, t, w):
    q = quintil(t, np.where(w > 0, w, 1e-12))
    return np.bincount(q, w * v, 5) / np.bincount(q, w, 5)


def equilibrio(p, x, es, w):
    """Diferencia entre propietarios e inquilinos en cada rasgo, en desviaciones típicas, antes y después."""
    inq, filas = es["Alquiler"], []
    for g in DUENOS:
        usa = np.concatenate([inq, es[g]])
        razon = parecido(x[usa], np.r_[np.zeros(len(inq)), np.ones(len(es[g]))], w[usa])[:len(inq)]
        dueno = np.average(x[es[g]], weights=w[es[g]], axis=0)
        for cuando, wi in (("antes", w[inq]), ("después", w[inq] * recortar(razon, w[inq]))):
            d = np.abs(dueno - np.average(x[inq], weights=wi, axis=0))[1:]
            filas.append({"grupo": g, "cuando": cuando, "media": d.mean(), "maxima": d.max(), "inquilinos": len(inq)})
    return pd.DataFrame(filas)


def main(replicas=VECES):
    with ProcessPoolExecutor(2) as procesos:
        tablas, equilibrios = zip(*procesos.map(estimar, ((a, replicas) for a in ANYOS)))
    pd.concat(tablas).round(6).to_csv(TABLAS / "imputacion_oficial.csv", index=False)
    pd.concat(equilibrios).round(4).to_csv(TABLAS / "imputacion_oficial_equilibrio.csv", index=False)
