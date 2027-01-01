"""El AIDS con precios: EPF de 2006 a 2025 e IPC de cada comunidad.

- Sistema completo de los inquilinos: cinco bienes, con el alquiler que pagan. Se contrastan la
  homogeneidad y la simetría y se calculan las elasticidades precio.
- Sistema de los demás bienes (proposición 6): cuatro bienes, según lo gastado en ellos, con el precio del
  alquiler añadido. El alquiler imputado no interviene en ningún lado de la ecuación. Si la vivienda
  está fijada, ese precio no debe mover las cuotas.
- Efecto renta de la dotación (proposición 3): gasto en los demás bienes, dado el ingreso.

Los precios varían por comunidad y año. El IPC no mide su nivel, que recogen los efectos fijos de comunidad.
La incertidumbre se calcula quitando una comunidad cada vez (jackknife), porque sus hogares comparten
precios: hay 17 grupos independientes, no 420 000.
"""
import numpy as np
import pandas as pd
from datos_publicos import INE
from scipy import stats

from ajustes import HOGARES_PRECIOS, TABLAS
from vivienda.datos.preparar_precios import BIENES, PRECIOS

DUENOS = ("Propiedad sin hipoteca", "Propiedad con hipoteca")
DEMAS = BIENES[1:]
AMBAS = ("homogeneidad", "simetría")
SIN_CIUDADES = 17    # comunidades, sin Ceuta ni Melilla
IPVA = 59056
AFIJOS = ("cuota", "gasto", "marshall", "hicks", "marshall_alquiler", "hicks_alquiler", "renta_alquiler")


def leer_precios():
    """Logaritmo del precio de cada bien, en diferencias con la media de su comunidad."""
    p = pd.read_csv(PRECIOS, dtype={"ccaa": str}).query("ccaa < '18'")
    return centrar(p.set_index(["ccaa", "anyo"])[BIENES])


def centrar(p):
    p = np.log(p)
    return p - p.groupby("ccaa").transform("mean")


def con_ipva(p):
    """Cambia el IPC del alquiler por el índice del INE hecho con datos fiscales."""
    lugar = "Comunidades y ciudades autónomas"
    d = INE().tabla(IPVA).datos(filtros={"Tipo de edificación": "Total", "Tipo de dato": "Índice"})
    d["ccaa"] = d[f"{lugar}_codigo"].str[-2:]
    d = d[(d["ccaa"] > "00") & (d["ccaa"] < "18")].assign(anyo=d["fecha"].dt.year)
    nuevo = np.log(d.set_index(["ccaa", "anyo"])["valor"])
    p = p.loc[p.index.isin(nuevo.index)].assign(alquiler=nuevo)
    return p - p.groupby("ccaa").transform("mean")


def cargar():
    df = pd.read_parquet(HOGARES_PRECIOS).query("ccaa < '18'")
    df["demas"] = df["gasto"] - df["alquiler"]
    df = df[df["demas"] > 0]
    return df.reset_index(drop=True)


def controles(df, tamano=True):
    """Características del hogar. La primera columna es la constante."""
    edad = (df["edad"] - 50) / 10
    c = {"uno": 1.0, "miembros": np.log(df["miembros"]), "menores": df["menores"], "edad": edad, "edad2": edad ** 2,
         "mujer": df["mujer"], "activo": df["activo"], "ocupados": df["ocupados"]}
    for v in ("estudios", "municipio") if tamano else ("estudios",):
        for valor in sorted(df[v].unique())[1:]:
            c[f"{v}_{valor}"] = df[v] == valor
    if df["grupo"].nunique() > 1:
        c["hipoteca"] = df["grupo"] == DUENOS[1]
    return pd.DataFrame(c, index=df.index).astype(float)


def efectos(celdas, tiempo):
    """Efectos fijos y evolución en el tiempo, una fila por celda: comunidad (o zona) y año."""
    ccaa, anyo = celdas.get_level_values(0), celdas.get_level_values("anyo").to_numpy()
    if tiempo == "comunidad por año":
        ccaa, tiempo = ccaa + "-" + anyo.astype(str), "ninguno"
    elif tiempo == "zona y año":
        ccaa, tiempo = ccaa + "-" + celdas.get_level_values("municipio"), "años"
    c = {f"c{x}": ccaa == x for x in sorted(set(ccaa))[1:]}
    if tiempo in ("años", "tendencias propias"):
        c |= {f"a{a}": anyo == a for a in sorted(set(anyo))[1:]}
    if tiempo == "tendencias propias":
        c |= {f"t{x}": (ccaa == x) * (anyo - 2015) / 10 for x in sorted(set(ccaa))[1:]}
    if tiempo == "tendencia":    # con la pandemia y los cambios de base de la encuesta
        t = (anyo - 2015) / 10
        c |= {"t": t, "t2": t ** 2, "a2020": anyo == 2020, "a2021": anyo == 2021, "b2016": anyo >= 2016, "b2024": anyo >= 2024}
    return np.column_stack([np.asarray(x, float) for x in c.values()])


class Sistema:
    """Un AIDS de unos bienes según un gasto. «extra» añade precios de bienes que no están en él.

    Precios, efectos fijos e índice de precios solo cambian entre comunidades y años. Por eso basta con guardar
    los productos cruzados de cada celda: iterar o quitar una comunidad no vuelve a leer los hogares.
    """

    def __init__(self, df, precios, bienes, gasto, tiempo="años", extra=(), instrumento=False):
        celda = precios.index.names    # comunidad y año, o comunidad, tamaño del municipio y año
        df = df[pd.MultiIndex.from_frame(df[celda]).isin(precios.index)]
        if instrumento:
            df = df[df["ingreso_intervalo"].notna()]
        self.bienes, self.n = list(bienes), len(bienes)
        z = controles(df, tamano=tiempo != "zona y año")
        cuotas = df[self.bienes].div(df[gasto], axis=0)
        x = np.log(df[gasto] / df["uc"])
        self.hogares = len(df)
        datos = [z, cuotas, x.rename("x")]
        if instrumento:
            datos.append(np.log(df["ingreso_intervalo"] / df["uc"]).rename("renta"))
        v = pd.concat(datos, axis=1).to_numpy(float)
        self.k, self.instrumento = z.shape[1], instrumento
        grupos = df.groupby(celda)
        peso = df["peso"].to_numpy()
        self.s = np.stack([(v[i] * peso[i, None]).T @ v[i] for i in grupos.indices.values()])
        celdas = pd.MultiIndex.from_tuples(grupos.indices.keys(), names=celda)
        self.ccaa = celdas.get_level_values(0).to_numpy()
        self.p = precios.loc[celdas, self.bienes].to_numpy()
        self.q = precios.loc[celdas, list(extra)].to_numpy()
        self.celdas, self.tiempo = celdas, tiempo

    def momentos(self, usa, indice):
        """Productos cruzados de [hogar, cuotas, gasto real, (renta), precios, efectos]."""
        s, propios = self.s[usa], self.s.shape[1]
        fijos = np.column_stack([self.p[usa], self.q[usa], efectos(self.celdas[usa], self.tiempo)])
        t = np.zeros((len(s), propios + fijos.shape[1], propios))
        t[:, range(propios), range(propios)] = 1
        t[:, self.k + self.n, 0] = -indice    # la columna 0 es la constante
        t[:, propios:, 0] = fijos
        return np.einsum("cia,cab,cjb->ij", t, s, t, optimize=True)

    def ajustar(self, usa=None, restricciones=()):
        """Mínimos cuadrados iterados: el índice de precios depende de los parámetros y se recalcula.

        La última ecuación sale por diferencia si hay restricciones.
        """
        usa = np.ones(len(self.s), bool) if usa is None else usa
        k, n, p = self.k, self.n, self.p[usa]
        suma = self.s[usa].sum(axis=0)
        media, x0 = suma[0, k:k + n] / suma[0, 0], suma[0, k + n] / suma[0, 0]
        propios, y = self.s.shape[1], slice(k, k + n)
        # Los precios que no cambian dentro de los efectos fijos vienen a cero, y su coeficiente también
        absorbidos = [propios + j for j in range(n) if not p[:, j].any()]
        gamma = np.zeros((n, n))
        for _ in range(200):
            m = self.momentos(usa, x0 + p @ media + 0.5 * np.einsum("ij,jk,ik->i", p, gamma, p))
            base = [i for i in (*range(k), *range(propios, len(m))) if i not in absorbidos]
            exogenos, todos = [*base, propios - 1 if self.instrumento else k + n], [*base, k + n]
            proyeccion = np.linalg.solve(m[np.ix_(exogenos, exogenos)], m[np.ix_(exogenos, todos)])
            inversa = np.linalg.inv(proyeccion.T @ m[np.ix_(exogenos, todos)])
            b = inversa @ proyeccion.T @ m[exogenos, y]
            a = k    # primer precio
            for i in absorbidos:    # de menor a mayor, así que cada fila cae en su sitio
                b = np.insert(b, a + i - propios, 0, axis=0)
            if restricciones:
                cruce = m[todos, y].T @ b
                sigma = (m[y, y] - cruce - cruce.T + b.T @ m[np.ix_(todos, todos)] @ b) / m[0, 0]
                b = self.restringir(b, inversa, sigma, a, restricciones)
            nueva = b[a:a + n].T
            cambio, gamma = np.abs(nueva - gamma).max(), nueva
            if cambio < 1e-9:
                break
        else:
            raise RuntimeError("el sistema no converge")
        return {"cuota": media, "gamma": gamma, "beta": b[-1], "extra": b[a + n:a + n + self.q.shape[1]].T}

    def restringir(self, b, inversa, sigma, a, restricciones):
        """Mínima distancia con la covarianza de un sistema de ecuaciones aparentemente no relacionadas."""
        m, n, filas = self.n - 1, self.n, b.shape[0]
        r = matriz_restricciones(n, restricciones)
        v = np.kron(sigma[:m, :m], inversa)
        lugares = np.concatenate([np.arange(i * filas + a, i * filas + a + n) for i in range(m)])
        largo = b[:, :m].T.ravel()
        largo = largo - v[:, lugares] @ r.T @ np.linalg.solve(r @ v[np.ix_(lugares, lugares)] @ r.T, r @ largo[lugares])
        nuevo = largo.reshape(m, filas).T
        ultimo = -nuevo.sum(axis=1)
        ultimo[0] += 1    # las constantes suman uno
        return np.column_stack([nuevo, ultimo])

    def replicar(self, funcion):
        """La función con todos los hogares y con cada comunidad fuera."""
        return funcion(None), np.array([funcion(self.ccaa != c) for c in np.unique(self.ccaa)])


def matriz_restricciones(n, cuales):
    """Sobre los γ de las n−1 primeras ecuaciones, uno detrás de otro."""
    m, filas = n - 1, []
    if "homogeneidad" in cuales:
        for i in range(m):
            f = np.zeros((m, n))
            f[i] = 1
            filas.append(f.ravel())
    if "simetría" in cuales:
        for i in range(m):
            for j in range(i + 1, m):
                f = np.zeros((m, n))
                f[i, j], f[j, i] = 1, -1
                filas.append(f.ravel())
    return np.array(filas)


def elasticidades(m):
    """En la cuota media y con los precios medios de la comunidad."""
    w, n = m["cuota"], len(m["cuota"])
    gasto = 1 + m["beta"] / w
    marshall = -np.eye(n) + (m["gamma"] - np.outer(m["beta"], w)) / w[:, None]
    return gasto, marshall, marshall + np.outer(gasto, w)


def covarianza(replicas):
    d = replicas - replicas.mean(axis=0)
    return (len(replicas) - 1) / len(replicas) * d.T @ d


def contraste(punto, replicas, r):
    """Wald con la corrección de Hotelling por el número de comunidades."""
    grupos, q, d = len(replicas), len(r), r @ punto
    f = d @ np.linalg.solve(r @ covarianza(replicas) @ r.T, d) * (grupos - q) / (q * (grupos - 1))
    return {"F": f, "gl1": q, "gl2": grupos - q, "p": stats.f.sf(f, q, grupos - q)}


def tabla(nombres, punto, replicas, **comunes):
    error = np.sqrt(np.diag(covarianza(replicas)))
    t = stats.t.ppf(0.975, len(replicas) - 1)
    return pd.DataFrame({**comunes, "medida": [m for m, _ in nombres], "bien": [b for _, b in nombres], "valor": punto,
                         "error": error, "desde": punto - t * error, "hasta": punto + t * error})


def sistema_inquilinos(df, precios, nombre, tiempo="años", instrumento=False):
    """Contrastes sin restringir nada y elasticidades con la homogeneidad y la simetría impuestas."""
    s = Sistema(df, precios, BIENES, "gasto", tiempo, instrumento=instrumento)
    libre = s.replicar(lambda u: s.ajustar(u)["gamma"][:-1].ravel())
    comunes = {"variante": nombre, "hogares": s.hogares}
    pruebas = [{**comunes, "sistema": "Inquilinos", "contraste": c, **contraste(*libre, matriz_restricciones(s.n, r))}
               for c, r in (("Homogeneidad", AMBAS[:1]), ("Simetría", AMBAS[1:]), ("Homogeneidad y simetría", AMBAS))]

    def medidas(u):
        m = s.ajustar(u, AMBAS)
        gasto, marshall, hicks = elasticidades(m)
        # Una dirección da siempre cero por la homogeneidad (subir todos los precios a la vez) y se aparta
        libres = np.linalg.svd(np.ones((1, s.n)))[2][1:]
        mayor = np.linalg.eigvalsh(libres @ (m["cuota"][:, None] * hicks) @ libres.T)[-1]
        # Lo que el sistema predice para el gasto en los demás bienes cuando sube el alquiler
        demas = -m["cuota"][0] * (1 + marshall[0, 0]) / (1 - m["cuota"][0])
        return np.concatenate([m["cuota"], gasto, np.diag(marshall), np.diag(hicks), marshall[:, 0], hicks[:, 0],
                               gasto * m["cuota"][0], [mayor, demas]])

    nombres = [(m, b) for m in AFIJOS for b in BIENES] + [("autovalor", "Slutsky"), ("demas_alquiler", "demás")]
    return tabla(nombres, *s.replicar(medidas), **comunes), pruebas


def sistema_demas(muestras, precios, nombre, tiempo="años", instrumento=False):
    """Respuesta de los demás bienes al precio del alquiler, dado lo gastado en ellos (proposición 6)."""
    tablas, pruebas, salidas = [], [], []
    ceros = np.eye(4)[:3]    # la cuarta ecuación sale de las otras tres
    for quien, df in muestras.items():
        s = Sistema(df, precios, DEMAS, "demas", tiempo, extra=["alquiler"], instrumento=instrumento)

        def respuesta(u, s=s):
            m = s.ajustar(u)
            return m["extra"][:, 0] / m["cuota"]

        salidas.append(s.replicar(respuesta))
        comunes = {"variante": nombre, "hogares": s.hogares}
        tablas.append(tabla([(quien, b) for b in DEMAS], *salidas[-1], **comunes))
        pruebas.append({**comunes, "sistema": quien, "contraste": "Precio del alquiler", **contraste(*salidas[-1], ceros)})
    diferencia = [a - b for a, b in zip(*salidas)]
    pruebas.append({**comunes, "sistema": "Diferencia", "contraste": "Precio del alquiler", **contraste(*diferencia, ceros)})
    return pd.concat(tablas), pruebas


def efecto_renta(muestras, precios, nombre, tiempo="años"):
    """Elasticidad del gasto en los demás bienes al alquiler, dados el ingreso y los otros precios."""
    salidas = []
    for df in muestras.values():
        s = Sistema(df, precios, [], "demas", tiempo, extra=BIENES, instrumento=True)

        def respuesta(u, s=s):
            m = s.momentos(np.ones(len(s.s), bool) if u is None else u, 0)
            x = [i for i in range(len(m)) if i != s.k]    # en la columna k está el gasto, que aquí se explica
            b = np.linalg.solve(m[np.ix_(x, x)], m[x, s.k])
            return b[[x.index(s.k + 2), x.index(s.k + 1)]]

        salidas.append(s.replicar(respuesta))
    salidas.append([a - b for a, b in zip(*salidas)])
    return pd.concat([tabla([(q, "alquiler"), (q, "ingreso")], *r, variante=nombre)
                      for q, r in zip([*muestras, "Diferencia"], salidas)])


def main():
    df, precios = cargar(), leer_precios()
    muestras = {"Inquilinos": df[(df["grupo"] == "Alquiler") & (df["principal"] > 0)],
                "Propietarios": df[df["grupo"].isin(DUENOS) & (df["imputado"] > 0)]}
    anyos = precios.index.get_level_values("anyo")
    variantes = {
        "Principal": (precios, "años", False),
        "Tendencia común": (precios, "tendencia", False),
        "Tendencias propias": (precios, "tendencias propias", False),
        "Gasto instrumentado": (precios, "años", True),
        "Sin 2020 ni 2021": (precios[~anyos.isin([2020, 2021])], "años", False),
        "De 2016 a 2025": (precios[anyos >= 2016], "años", False),
        "Índice fiscal (IPVA)": (con_ipva(precios), "años", False),
    }
    elasticidad, demas, renta, pruebas = [], [], [], []
    for nombre, (p, tiempo, instrumento) in variantes.items():
        e, c = sistema_inquilinos(muestras["Inquilinos"], p, nombre, tiempo, instrumento)
        elasticidad.append(e)
        d, c2 = sistema_demas(muestras, p, nombre, tiempo, instrumento)
        demas.append(d)
        pruebas += c + c2
        if not instrumento:
            renta.append(efecto_renta(muestras, p, nombre, tiempo))
    for nombre, t in (("elasticidades", pd.concat(elasticidad)), ("demas_bienes", pd.concat(demas)),
                      ("efecto_renta", pd.concat(renta)), ("contrastes", pd.DataFrame(pruebas))):
        t.round(6).to_csv(TABLAS / f"precios_{nombre}.csv", index=False)
