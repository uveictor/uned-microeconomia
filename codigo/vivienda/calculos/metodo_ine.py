"""Reconstruye, con los propios microdatos, cómo calcula el INE el alquiler imputado.

La metodología de la EPF (sección 14.4) dice que combina dos cosas: los metros de la casa por el precio
medio de su estrato (tres tamaños por seis calidades de zona) y el alquiler que el hogar cree que pagaría.
No dice cuánto pesa cada una. Se puede averiguar en dos pasos:

1. Quienes no dan una opinión reciben solo la primera parte. Por eso hay casas de metros distintos con el
   mismo alquiler por metro, hasta el último decimal: ese es el precio del estrato.
2. Los demás suelen responder con cifras redondas. Con el peso correcto, y solo con él, la opinión que
   resulta al despejar es un múltiplo de 50 euros.

    alquiler mensual = (1 - PESO) · precio del estrato · metros + PESO · opinión

Solo se guardan resultados agregados. Los datos separados de cada hogar no salen de la memoria.
"""
import numpy as np
import pandas as pd

from ajustes import ANYOS, PESO_OPINION, TABLAS
from vivienda.comun import cargar

PESO = PESO_OPINION
PESOS = np.round(np.arange(0.05, 0.96, 0.01), 2)
TAMANOS = {"Hasta 69 m²": (0, 70), "De 70 a 89 m²": (70, 90), "90 m² o más": (90, np.inf)}
ZONAS = 6
TOLERANCIA = 0.001    # euros al mes


def opiniones(y, m, precio, peso=PESO):
    """La opinión que resulta de despejar, una columna por cada precio posible."""
    return (y[:, None] - (1 - peso) * m[:, None] * precio) / peso


def redonda(o, paso, peso=PESO):
    return (o > 0) & (np.abs((o + paso / 2) % paso - paso / 2) < TOLERANCIA / peso)


def precios(y, m, peso=PESO):
    """Los seis precios de un tamaño: valores por metro repetidos que además hacen redondas las opiniones."""
    por_metro = pd.DataFrame({"r": np.round(y / m, 5), "m": m, "exacto": y / m}).groupby("r")
    candidatos = por_metro["exacto"].median()[por_metro["m"].nunique() >= 5].to_numpy()
    encaja = redonda(opiniones(y, m, candidatos, peso), 50, peso) | (np.abs(y[:, None] - m[:, None] * candidatos) < TOLERANCIA)
    vivo, elegidos = np.ones(len(y), bool), []
    for _ in range(ZONAS):
        mejor = encaja[vivo].sum(0).argmax()
        elegidos.append(candidatos[mejor])
        vivo &= ~encaja[:, mejor]
    return np.sort(elegidos)


def separar(p):
    """Añade a cada propietario el tamaño, la zona, la parte del estrato y su opinión, en euros al año."""
    y, m = (p["imputado"] / 12).to_numpy(), p["superficie"].to_numpy()
    n = len(p)
    tamano, zona, estrato, opinion = np.full(n, "", object), np.zeros(n, int), np.full(n, np.nan), np.full(n, np.nan)
    responde = np.zeros(n, bool)
    for nombre, (desde, hasta) in TAMANOS.items():
        f = np.flatnonzero((m >= desde) & (m < hasta))
        a = precios(y[f], m[f])
        o = opiniones(y[f], m[f], a)
        puro = np.abs(y[f][:, None] - m[f][:, None] * a) < TOLERANCIA
        z = np.where(puro.any(1), puro.argmax(1) + 1, 0)
        for paso in (50, 10, 5, 1):    # primero las cifras más redondas; si caben dos zonas, no se decide
            r = redonda(o, paso)
            z = np.where((z == 0) & (r.sum(1) == 1), r.argmax(1) + 1, z)
            z = np.where((z == 0) & (r.sum(1) > 1), -1, z)
        si = z > 0
        tamano[f], zona[f] = nombre, z
        estrato[f[si]] = 12 * a[z[si] - 1] * m[f[si]]
        responde[f] = si & ~puro.any(1)
        opinion[f] = np.where(responde[f], 12 * o[np.arange(len(f)), z - 1], np.nan)
    return p.assign(tamano=tamano, zona_ine=zona, estrato=estrato, opinion=opinion, responde=responde)


def pesos_posibles(p):
    """Para cada peso posible, qué parte de los hogares tendría una opinión múltiplo de 50 euros."""
    y, m = (p["imputado"] / 12).to_numpy(), p["superficie"].to_numpy()
    r = {}
    for nombre, (desde, hasta) in TAMANOS.items():
        f = (m >= desde) & (m < hasta)
        a = precios(y[f], m[f])
        for w in PESOS:
            r[w] = r.get(w, 0) + redonda(opiniones(y[f], m[f], a, w), 50, w).any(1).sum()
    return pd.Series(r) / len(p)


def main():
    estratos, pesos = [], []
    for anyo in ANYOS:
        df = cargar(anyo)
        p = df[df["imputado"] > 0].reset_index(drop=True)
        pesos.append(pd.DataFrame({"anyo": anyo, "peso": PESOS, "redondas": pesos_posibles(p).to_numpy()}))
        p = separar(p)
        s = p[p["zona_ine"] > 0].assign(precio=lambda d: d["estrato"] / 12 / d["superficie"], op=lambda d: d["opinion"] / 12)
        s = s.groupby(["tamano", "zona_ine"]).agg(precio=("precio", "median"), hogares=("precio", "size"),
                                                  responde=("responde", "mean"), opinion=("op", "median")).reset_index()
        estratos.append(s.assign(anyo=anyo, reconstruido=(p["zona_ine"] > 0).mean()))
        print(anyo, (p["zona_ine"] > 0).mean(), "dudosos", (p["zona_ine"] < 0).mean(), "opinan", p["responde"].mean())
        print(s.round(3).to_string())
    pd.concat(estratos).round(5).to_csv(TABLAS / "metodo_ine_estratos.csv", index=False)
    pesos = pd.concat(pesos)
    pesos.round(5).to_csv(TABLAS / "metodo_ine_peso.csv", index=False)
    print(pesos.sort_values("redondas").tail(8))
