"""Demanda con elección de tenencia: el modelo del artículo, llevado a los datos.

Dos versiones:

- AIDS con tenencia. Dentro de cada régimen, la cuota es lineal en el logaritmo del gasto (la curva
  de Engel del sistema casi ideal). La probabilidad de cada régimen es un logit multinomial. La
  pendiente agregada es la suma exacta de un margen intensivo y uno de composición.
- En niveles. El gasto de cada régimen es una media condicional exponencial (PPML), sobre un eje
  común a las tres definiciones. Sirve para separar la contabilidad de lo demás.

Nada de esto es causal: el logit describe la tenencia observada.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from ajustes import ANYOS, GUARDADAS, REPLICAS, SEMILLA, TABLAS
from vivienda.calculos.estimar import controles, mcp
from vivienda.comun import REGIMENES, cargar, cuantiles, remuestreos
from vivienda.datos.preparar import TENENCIAS

EJES = {"monetario": "gasto_monetario", "total": "gasto", "ingresos": "ingreso_intervalo"}
DEFINICIONES = "ABC"
PUNTOS = [0.2, 0.5, 0.8]
REJILLA = np.arange(0.05, 0.96, 0.05)
VECES = REPLICAS["tenencia"]


# --- estimadores ---

def logit(x, d, w, inicio=None, vueltas=60):
    """Logit multinomial ponderado por Newton. d: una columna de unos y ceros por régimen.

    Devuelve los coeficientes (variables × regímenes), con ceros en el primero. La penalización es
    despreciable y solo evita que una réplica sin casos en una comunidad no tenga solución.
    """
    n, k = x.shape
    otros = d.shape[1] - 1
    b = np.zeros((k, otros)) if inicio is None else inicio[:, 1:].copy()
    w = w / w.sum()
    freno = 1e-7 * np.eye(k * otros)
    for _ in range(vueltas):
        p = probabilidades(x, np.column_stack([np.zeros(k), b]))[:, 1:]
        gradiente = (x.T @ (w[:, None] * (d[:, 1:] - p))).T.ravel() - 1e-7 * b.T.ravel()
        hessiano = np.empty((k * otros, k * otros))
        for r in range(otros):
            for s in range(r, otros):
                peso = w * p[:, r] * ((r == s) - p[:, s])
                bloque = (x * peso[:, None]).T @ x
                hessiano[r * k:(r + 1) * k, s * k:(s + 1) * k] = bloque
                hessiano[s * k:(s + 1) * k, r * k:(r + 1) * k] = bloque.T
        paso = np.linalg.solve(hessiano + freno, gradiente)
        b += np.clip(paso, -3, 3).reshape(otros, k).T
        if np.abs(paso).max() < 1e-7:
            return np.column_stack([np.zeros(k), b])
    raise RuntimeError("el logit no converge")


def probabilidades(x, b):
    indice = x @ b
    indice -= indice.max(axis=1, keepdims=True)
    p = np.exp(indice)
    return p / p.sum(axis=1, keepdims=True)


def ppml(x, y, w, inicio=None, vueltas=100):
    """Media condicional exponencial por pseudoverosimilitud de Poisson. Admite ceros."""
    escala = np.average(y, weights=w)
    y, w = y / escala, w / w.sum()
    if inicio is None:
        b = np.zeros(x.shape[1])
    else:
        b = inicio.copy()
        b[0] -= np.log(escala)
    freno = 1e-7 * np.eye(x.shape[1])
    for _ in range(vueltas):
        media = np.exp(np.clip(x @ b, -30, 30))
        paso = np.linalg.solve((x * (w * media)[:, None]).T @ x + freno,
                               x.T @ (w * (y - media)) - 1e-7 * b)
        b += np.clip(paso, -2, 2)
        if np.abs(paso).max() < 1e-7:
            b[0] += np.log(escala)
            return b
    raise RuntimeError("la regresión de Poisson no converge")


# --- preparación ---

def componentes(df):
    """El gasto, en piezas que suman: cada definición es una suma de estas."""
    otras = (df["imputado_otras"] + df["imputado_cedida"]).to_numpy()
    return {"real": df["vivienda_c"].to_numpy(), "principal": df["imputado"].to_numpy(),
            "otras": otras, "resto": (df["gasto"] - df["vivienda"]).to_numpy()}


# Qué imputaciones cuenta cada definición
PIEZAS = {"A": ("real", "principal", "otras"), "B": ("real", "otras"), "C": ("real",)}


class Datos:
    """Las matrices de un año y un eje, que no cambian de una réplica a otra."""

    def __init__(self, df, eje, seis=False, lineal=False, con_controles=True):
        """seis: los seis regímenes de la encuesta. lineal: sin el cuadrado de los recursos."""
        df = df[df[EJES[eje]] > 0].reset_index(drop=True)
        self.regimenes = list(TENENCIAS.values()) if seis else REGIMENES
        self.curva = 0.0 if lineal else 1.0
        self.df, self.peso = df, df["peso"].to_numpy()
        self.t = np.log((df[EJES[eje]] / df["uc"]).to_numpy(float))
        self.centro = np.average(self.t, weights=self.peso)
        self.t = self.t - self.centro
        self.z = controles(df).to_numpy()
        if not con_controles:
            self.z = self.z[:, :1]
        # Para el alquiler imputado de otras viviendas, que casi nadie tiene fuera de la propiedad
        self.z_corto = self.z[:, :8]
        regimen = df["tenencia"].map(TENENCIAS) if seis else df["grupo"]
        self.d = np.column_stack([(regimen == g).to_numpy(float) for g in self.regimenes])
        self.piezas = componentes(df)
        # Con muy pocos casos, el alquiler imputado de otras viviendas se toma constante en el régimen
        self.con_otras = [(self.piezas["otras"][self.d[:, r] > 0] > 0).sum() >= 50
                          for r in range(self.d.shape[1])]
        self.puntos = cuantiles(self.t, self.peso, PUNTOS)
        self.rejilla = cuantiles(self.t, self.peso, REJILLA)
        self.propio = {}
        for definicion, letra in (("A", ""), ("B", "_b"), ("C", "_c")):
            x = np.log((df[f"gasto{letra}"] / df["uc"]).to_numpy())
            self.propio[definicion] = (x - np.average(x, weights=self.peso),
                                       (df[f"vivienda{letra}"] / df[f"gasto{letra}"]).to_numpy())


def con_eje(z, t, curva):
    t = np.broadcast_to(t, len(z))
    return np.column_stack([z, t, curva * t ** 2])


# --- modelo en niveles ---

def ajustar_niveles(datos, w, inicio=None):
    inicio = inicio or {}
    x, corto = con_eje(datos.z, datos.t, datos.curva), con_eje(datos.z_corto, datos.t, datos.curva)
    m = {"logit": logit(x, datos.d, w, inicio.get("logit"))}
    for r in range(len(datos.regimenes)):
        filas = datos.d[:, r] > 0
        for pieza, y in datos.piezas.items():
            if pieza == "principal" and r > 1:
                continue    # solo se imputa a los propietarios
            matriz = corto if pieza == "otras" else x
            if pieza == "otras" and not datos.con_otras[r]:
                media = np.average(y[filas], weights=w[filas])
                m[pieza, r] = np.r_[np.log(max(media, 1e-9)), np.zeros(corto.shape[1] - 1)]
                continue
            m[pieza, r] = ppml(matriz[filas], y[filas], w[filas], inicio.get((pieza, r)))
    return m


def predecir_niveles(datos, m, t):
    """Probabilidades, gasto por pieza y régimen y sus derivadas, si todos tuvieran recursos t."""
    x, corto = con_eje(datos.z, t, datos.curva), con_eje(datos.z_corto, t, datos.curva)
    t = np.broadcast_to(t, len(x))
    p = probabilidades(x, m["logit"])
    pendiente = m["logit"][-2] + 2 * t[:, None] * m["logit"][-1]
    dp = p * (pendiente - (p * pendiente).sum(axis=1, keepdims=True))
    gasto, derivada = {}, {}
    for pieza in datos.piezas:
        gasto[pieza], derivada[pieza] = np.zeros(p.shape), np.zeros(p.shape)
        for r in range(p.shape[1]):
            if (pieza, r) in m:
                b = m[pieza, r]
                media = np.exp((corto if pieza == "otras" else x) @ b)
                gasto[pieza][:, r], derivada[pieza][:, r] = media, media * (b[-2] + 2 * t * b[-1])
    return p, dp, gasto, derivada


def descomponer(prediccion, w):
    """Elasticidades sobre el eje común y sus dos márgenes, por definición."""
    p, dp, gasto, derivada = prediccion
    w = w / w.sum()

    def suma(tabla):
        return float(w @ tabla.sum(axis=1))

    piezas = {}
    for pieza in gasto:
        piezas[pieza] = (suma(p * gasto[pieza]), suma(p * derivada[pieza]), suma(dp * gasto[pieza]))
    r = {}

    def margenes(nombre, cuales):
        nivel, dentro, composicion = np.sum([piezas[c] for c in cuales], axis=0)
        r[nombre, "intensivo"], r[nombre, "composicion"] = dentro / nivel, composicion / nivel
        r[nombre, "eje"] = (dentro + composicion) / nivel
        return nivel

    resto = margenes("resto", ("resto",))
    imputado = {"B": ("principal",), "C": ("principal", "otras")}
    niveles = {}
    for d in DEFINICIONES:
        niveles[d] = margenes(d, PIEZAS[d])
        cuota = niveles[d] / (niveles[d] + resto)
        gasto_total = cuota * r[d, "eje"] + (1 - cuota) * r["resto", "eje"]
        r[d, "cuota"], r[d, "total"] = cuota, gasto_total
        r[d, "elasticidad"] = r[d, "eje"] / gasto_total
        # Cuánto separa a la elasticidad de uno cada margen
        for margen in ("intensivo", "composicion"):
            r[d, f"brecha_{margen}"] = (1 - cuota) * (r[d, margen] - r["resto", margen]) / gasto_total
        r[d, "clase"] = r[d, "eje"] - r["resto", "eje"]
    for d, cuales in imputado.items():
        nivel = margenes(f"imputado_{d}", cuales)
        s = nivel / niveles["A"]
        r[d, "peso_imputado"] = s
        # A menos d, en dos piezas contables: la intensiva y la de composición
        for margen in ("intensivo", "composicion"):
            r[d, f"contable_{margen}"] = s * (r[f"imputado_{d}", margen] - r[d, margen])
        # Parte de vivienda imputada a partir de la cual el bien pasa de lujo a necesario
        r[d, "umbral"] = (r[d, "eje"] - r["resto", "eje"]) / (r[d, "eje"] - r[f"imputado_{d}", "eje"])
        for medida in ("elasticidad", "eje", "intensivo", "composicion", "brecha_composicion"):
            r[f"A-{d}", medida] = r["A", medida] - r[d, medida]
    return r


def por_regimen(datos, m, t, w):
    """Lo mismo dentro de cada régimen, con la composición fija."""
    _, _, gasto, derivada = predecir_niveles(datos, m, t)
    r = {}
    for i, grupo in enumerate(datos.regimenes):
        filas = datos.d[:, i] > 0
        total = {c: np.array([w[filas] @ gasto[c][filas, i], w[filas] @ derivada[c][filas, i]])
                 for c in gasto}
        eje = {"resto": total["resto"], **{d: sum(total[c] for c in PIEZAS[d]) for d in DEFINICIONES}}
        for d in DEFINICIONES:
            todo = eje[d] + eje["resto"]
            r[grupo, f"elasticidad_{d}"] = (eje[d][1] / eje[d][0]) / (todo[1] / todo[0])
        for d in "BC":
            r[grupo, f"elasticidad_A-{d}"] = r[grupo, "elasticidad_A"] - r[grupo, f"elasticidad_{d}"]
        if i < 2:   # el umbral de la proposición 1 solo tiene sentido donde se imputa alquiler
            principal = total["principal"]
            vivienda, resto, imputado = (v[1] / v[0] for v in (eje["B"], eje["resto"], principal))
            r[grupo, "eje_B"], r[grupo, "eje_resto"], r[grupo, "eje_imputado"] = vivienda, resto, imputado
            r[grupo, "peso_imputado"] = principal[0] / eje["A"][0]
            r[grupo, "umbral"] = (vivienda - resto) / (vivienda - imputado)
            r[grupo, "supera_umbral"] = r[grupo, "peso_imputado"] - r[grupo, "umbral"]
    return r


def medir_niveles(datos, m, w):
    r = {}
    lugares = {"Agregada": datos.t, **{f"P{100 * q:.0f}": t for q, t in zip(PUNTOS, datos.puntos)}}
    for lugar, t in lugares.items():
        prediccion = predecir_niveles(datos, m, t)
        for (que, medida), valor in descomponer(prediccion, w).items():
            r["niveles", lugar, que, medida] = valor
        for grupo, p in zip(datos.regimenes, w @ prediccion[0] / w.sum()):
            r["niveles", lugar, grupo, "probabilidad"] = p
        for (grupo, medida), valor in por_regimen(datos, m, t, w).items():
            r["niveles", lugar, grupo, medida] = valor
    # Composición fija: las probabilidades de cada hogar se quedan en las de la mediana de recursos
    fijo = predecir_niveles(datos, m, datos.puntos[1])[0]
    for q, t in zip(PUNTOS, datos.puntos):
        p, _, gasto, _ = predecir_niveles(datos, m, t)
        for d in DEFINICIONES:
            for nombre, probabilidad in (("observada", p), ("fija", fijo)):
                h = sum(w @ (probabilidad * gasto[c]).sum(axis=1) for c in PIEZAS[d])
                z = w @ (probabilidad * gasto["resto"]).sum(axis=1)
                r["niveles", f"P{100 * q:.0f}", d, f"cuota_{nombre}"] = h / (h + z)
    return r


# --- AIDS con tenencia ---

def ajustar_aids(datos, w, inicio=None):
    """Cuota lineal en ln del gasto propio de cada definición y logit lineal en el mismo eje."""
    inicio, m = inicio or {}, {}
    for d, (x, cuota) in datos.propio.items():
        matriz = np.column_stack([datos.z, x])
        m["logit", d] = logit(matriz, datos.d, w, inicio.get(("logit", d)))
        coeficientes = []
        for r in range(len(datos.regimenes)):
            filas = datos.d[:, r] > 0
            xw = matriz[filas] * w[filas, None]
            coeficientes.append(np.linalg.solve(xw.T @ matriz[filas] + 1e-9 * w.sum() * np.eye(matriz.shape[1]),
                                                xw.T @ cuota[filas]))
        m["cuota", d] = np.column_stack(coeficientes)
    return m


def medir_aids(datos, m, w):
    """Proposición 4: pendiente = media de las pendientes + covarianza entre índice y cuota."""
    w, r = w / w.sum(), {}
    for d, (x, cuota) in datos.propio.items():
        theta, beta = m["logit", d][-1], m["cuota", d][-1]
        lugares = {"Agregada": x, **{f"P{100 * q:.0f}": t for q, t in
                                     zip(PUNTOS, cuantiles(x, w, PUNTOS))}}
        for lugar, t in lugares.items():
            matriz = np.column_stack([datos.z, np.broadcast_to(t, len(x))])
            p, cuotas = probabilidades(matriz, m["logit", d]), matriz @ m["cuota", d]
            media = (p * cuotas).sum(axis=1)
            nivel = w @ media
            covarianza = w @ ((p * theta * cuotas).sum(axis=1) - (p @ theta) * media)
            intensivo = w @ (p @ beta)
            desvio = theta - (p @ theta)[:, None]
            curvatura = w @ (2 * (p * desvio * beta).sum(axis=1)
                             + (p * desvio ** 2 * (cuotas - media[:, None])).sum(axis=1))
            r["aids", lugar, d, "cuota"] = nivel
            r["aids", lugar, d, "intensivo"] = intensivo / nivel
            r["aids", lugar, d, "composicion"] = covarianza / nivel
            r["aids", lugar, d, "elasticidad"] = 1 + (intensivo + covarianza) / nivel
            r["aids", lugar, d, "curvatura"] = curvatura
            if lugar == "Agregada":
                # Curvatura que produce la mezcla de regímenes, frente a la de los datos
                cuadrado = np.column_stack([matriz, x ** 2])
                r["aids", lugar, d, "cuadrado_mezcla"] = mcp(cuadrado, media, w)[-1]
                r["aids", lugar, d, "cuadrado_datos"] = mcp(cuadrado, cuota, w)[-1]
                for i, grupo in enumerate(datos.regimenes):
                    filas = datos.d[:, i] > 0
                    r["aids", lugar, grupo, f"elasticidad_{d}"] = 1 + beta[i] / np.average(
                        cuota[filas], weights=w[filas])
                    r["aids", lugar, grupo, f"beta_{d}"] = beta[i]
                    r["aids", lugar, grupo, f"theta_{d}"] = theta[i]
        r["aids", "Agregada", d, "cuadrado_diferencia"] = (
            r["aids", "Agregada", d, "cuadrado_datos"] - r["aids", "Agregada", d, "cuadrado_mezcla"])
    for a, b in (("A", "B"), ("A", "C")):
        for lugar in ("Agregada", *(f"P{100 * q:.0f}" for q in PUNTOS)):
            for medida in ("elasticidad", "intensivo", "composicion"):
                r["aids", lugar, f"{a}-{b}", medida] = (r["aids", lugar, a, medida]
                                                        - r["aids", lugar, b, medida])
    return r


# --- curvas para los gráficos ---

def curvas(datos, m, w):
    """Probabilidades, gasto y elasticidades a lo largo del eje, con los mismos hogares en cada punto."""
    r = {}
    for q, t in zip(REJILLA, datos.rejilla):
        prediccion = predecir_niveles(datos, m, t)
        for grupo, p in zip(datos.regimenes, w @ prediccion[0] / w.sum()):
            r[round(q, 2), grupo, "probabilidad"] = p
        for (que, medida), valor in descomponer(prediccion, w).items():
            if que in ("A", "B", "C") and medida in ("elasticidad", "cuota", "brecha_intensivo",
                                                     "brecha_composicion"):
                r[round(q, 2), que, medida] = valor
    return r


# --- bootstrap ---

def medir(datos, w, eje, modelos=(None, None)):
    niveles = ajustar_niveles(datos, w, modelos[0])
    r = medir_niveles(datos, niveles, w)
    aids = None
    if eje == "monetario":    # el AIDS usa el gasto propio de cada definición: basta una vez
        aids = ajustar_aids(datos, w, modelos[1])
        r.update(medir_aids(datos, aids, w))
    if eje != "total":
        r.update({("curva", *k): v for k, v in curvas(datos, niveles, w).items()})
    return r, (niveles, aids)


def _replicas(trabajo):
    anyo, eje, semilla, cuantas = trabajo
    datos = Datos(cargar(anyo), eje)
    modelos = medir(datos, datos.peso, eje)[1]
    return [list(medir(datos, w, eje, modelos)[0].values())
            for w in remuestreos(datos.df, cuantas, semilla)]


def estimar_todo(anyo, eje, procesos):
    datos = Datos(cargar(anyo), eje)
    punto, _ = medir(datos, datos.peso, eje)
    trabajos = [(anyo, eje, SEMILLA + i, VECES[eje] // 8) for i in range(8)]
    replicas = np.array([f for parte in procesos.map(_replicas, trabajos) for f in parte])
    claves = [("|".join(map(str, k))) for k in punto]
    tabla = pd.DataFrame({"clave": claves, "valor": list(punto.values()),
                          "error": replicas.std(axis=0, ddof=1),
                          "desde": np.percentile(replicas, 2.5, axis=0),
                          "hasta": np.percentile(replicas, 97.5, axis=0)})
    return tabla.assign(anyo=anyo, eje=eje), pd.DataFrame(replicas, columns=claves)


def main():
    tablas = []
    with ProcessPoolExecutor(4) as procesos:
        for eje in EJES:
            for anyo in ANYOS:
                tabla, replicas = estimar_todo(anyo, eje, procesos)
                tablas.append(tabla)
                destino = GUARDADAS
                destino.mkdir(exist_ok=True)
                replicas.astype("float32").to_parquet(destino / f"tenencia_{anyo}_{eje}.parquet")
                print(anyo, eje, len(replicas), "réplicas", flush=True)
    todo = pd.concat(tablas, ignore_index=True)
    partes = todo["clave"].str.split("|", expand=True)
    curva = partes[0] == "curva"
    comunes = ["valor", "error", "desde", "hasta"]
    modelo = pd.concat([todo[["anyo", "eje"]], partes.set_axis(["modelo", "lugar", "que", "medida"], axis=1),
                        todo[comunes]], axis=1)
    modelo[~curva].to_csv(TABLAS / "tenencia.csv", index=False)
    modelo[curva].drop(columns="modelo").rename(columns={"lugar": "percentil"}).to_csv(
        TABLAS / "tenencia_curvas.csv", index=False)
