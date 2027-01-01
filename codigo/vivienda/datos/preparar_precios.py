"""La EPF de 2006 a 2025 y los precios de cada comunidad, para estimar el AIDS con precios.

Todo se descarga con la librería datos_publicos. Deja dos ficheros:

- data/processed/hogares_precios.parquet: una fila por hogar, con el gasto en cinco grupos.
- outputs/tables/precios_comunidad.csv: media anual del IPC de esos grupos en cada comunidad.

La clasificación del gasto cambió en 2024. Alquiler (041 y 042), energía (045), alimentos (01) y
transporte (07) se conservan; el quinto grupo es todo lo demás, así que el cambio no lo parte.
"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
from datos_publicos import INE

from ajustes import ANYOS_PRECIOS, HOGARES_PRECIOS, TABLAS
from vivienda.datos.preparar import GRUPOS, INGRESOS

PRECIOS = TABLAS / "precios_comunidad.csv"
BIENES = ["alquiler", "energia", "alimentos", "transporte", "resto"]
SUBGRUPOS, GRUPOS_IPC = 76137, 76136    # tablas del IPC por comunidad
DEL_IPC = {"Alquiler de vivienda": "alquiler", "Electricidad, gas y otros combustibles": "energia",
           "Alimentos y bebidas no alcohólicas": "alimentos", "Transporte": "transporte"}
# Los grupos que forman el resto, con el código de la EPF que da su peso
RESTO = {"Bebidas alcohólicas y tabaco": "02", "Vestido y calzado": "03",
         "Muebles, artículos del hogar y artículos para el mantenimiento corriente del hogar": "05",
         "Sanidad": "06", "Información y comunicaciones": "08", "Actividades recreativas, deporte y cultura": "09",
         "Enseñanza": "10", "Restaurantes y servicios de alojamiento": "11", "Seguros y servicios financieros": "12",
         "Cuidado personal, protección social, y bienes y servicios diversos": "13"}
COMUNIDADES = ["Andalucía", "Aragón", "Asturias, Principado de", "Balears, Illes", "Canarias", "Cantabria",
               "Castilla y León", "Castilla - La Mancha", "Cataluña", "Comunitat Valenciana", "Extremadura", "Galicia",
               "Madrid, Comunidad de", "Murcia, Región de", "Navarra, Comunidad Foral de", "País Vasco", "Rioja, La",
               "Ceuta", "Melilla"]
COLUMNAS = ["NUMERO", "FACTOR", "REGTEN", "CCAA", "TAMAMU", "NMIEMB", "NMIEM2", "UC2", "EDADSP", "SEXOSP",
            "SUPERF", "GASTOT", "INTERIN"]
OTROS_NOMBRES = (("NUMOCU", "NUMOCUP"), ("ESTUDREDSP", "ESTUDRED_SP"), ("SITUREDSP", "SITURED_SP"))


def leer(anyo):
    """Una fila por hogar, en euros corrientes al año."""
    ine = INE()
    h = ine.encuesta("EPF", anyo, "hogar").datos()
    # Tres variables cambian de nombre según el año
    ocupados, estudios, situacion = (next(n for n in nombres if n in h) for nombres in OTROS_NOMBRES)
    h = h[[*COLUMNAS, ocupados, estudios, situacion]].set_index("NUMERO")
    g = ine.encuesta("EPF", anyo, "gastos").datos(["NUMERO", "CODIGO", "GASTO"])
    codigo, factor = g["CODIGO"], h["FACTOR"]
    piezas = {"imputado": codigo.str[:3] == "042", "alquilado": codigo.str[:3] == "041",
              "principal": codigo.isin(["04110", "04111"]), "energia": codigo.str[:3] == "045",
              "alimentos": codigo.str[:2] == "01", "transporte": codigo.str[:2] == "07"}
    df = pd.DataFrame({nombre: g.loc[filas].groupby("NUMERO")["GASTO"].sum() for nombre, filas in piezas.items()})
    df = df.reindex(h.index).fillna(0).div(factor, axis=0)
    df["gasto"] = h["GASTOT"] / factor
    total = g.groupby("NUMERO")["GASTO"].sum() / factor
    assert (df["gasto"] - total).abs().max() < 0.01, f"el gasto de {anyo} no cuadra"
    df["alquiler"] = df["alquilado"] + df["imputado"]
    df["resto"] = df["gasto"] - df[["alquiler", "energia", "alimentos", "transporte"]].sum(axis=1)
    assert df["resto"].min() > -0.01
    df = df.assign(
        anyo=anyo, peso=factor, tenencia=h["REGTEN"], grupo=h["REGTEN"].map(GRUPOS), ccaa=h["CCAA"],
        municipio=h["TAMAMU"], miembros=pd.to_numeric(h["NMIEMB"]), menores=pd.to_numeric(h["NMIEM2"]),
        ocupados=pd.to_numeric(h[ocupados]), uc=pd.to_numeric(h["UC2"]), edad=h["EDADSP"].astype(int),
        mujer=(h["SEXOSP"] == "6").astype(int),
        superficie=pd.to_numeric(h["SUPERF"]).where(lambda s: s > 0), estudios=h[estudios],
        activo=(h[situacion] == "1").astype(int),
        ingreso_intervalo=pd.to_numeric(h["INTERIN"]).map(INGRESOS))
    return df.reset_index(names="numero").astype({"numero": str})


def pesos_resto():
    """Peso de cada grupo en el resto, con el gasto de 2025. Es fijo: no mezcla precios y cantidades."""
    g = INE().encuesta("EPF", 2025, "gastos").datos(["CODIGO", "GASTO"])
    p = g.groupby(g["CODIGO"].str[:2])["GASTO"].sum()[list(RESTO.values())]
    return (p / p.sum()).to_dict()


def precios(pesos):
    """Media anual del IPC de cada bien por comunidad. El del resto es una media geométrica."""
    def indices(tabla, nombres):
        t = INE().tabla(tabla)
        lugar, bien = "Comunidades y Ciudades Autónomas", next(c for c in t.info()["variable"] if "ECOICOP" in c)
        d = t.datos(filtros={bien: nombres, "Tipo de dato": "Índice"}, desde=min(ANYOS_PRECIOS), hasta=max(ANYOS_PRECIOS))
        d = d[d[lugar] != "Nacional"]
        d = d.groupby([lugar, d["fecha"].dt.year, bien])["valor"].agg(["mean", "size"])
        assert (d["size"] == 12).all(), "faltan meses"
        return d["mean"].unstack()

    grupos = indices(GRUPOS_IPC, [*RESTO, "Alimentos y bebidas no alcohólicas", "Transporte"])
    d = grupos.join(indices(SUBGRUPOS, ["Alquiler de vivienda", "Electricidad, gas y otros combustibles"]))
    p = d[list(DEL_IPC)].rename(columns=DEL_IPC)
    p["resto"] = np.exp(sum(pesos[codigo] * np.log(d[nombre]) for nombre, codigo in RESTO.items()))
    p.index.names = ["comunidad", "anyo"]
    p = p.reset_index()
    p.insert(0, "ccaa", p["comunidad"].map({n: f"{i:02d}" for i, n in enumerate(COMUNIDADES, 1)}))
    assert p.notna().all().all() and len(p) == len(COMUNIDADES) * len(ANYOS_PRECIOS)
    return p.sort_values(["ccaa", "anyo"])


def main():
    precios(pesos_resto()).round(4).to_csv(PRECIOS, index=False)
    with ProcessPoolExecutor(3) as procesos:
        todos = pd.concat(procesos.map(leer, ANYOS_PRECIOS), ignore_index=True)
    todos = todos[(todos["gasto"] - todos["imputado"] > 0)]
    HOGARES_PRECIOS.parent.mkdir(parents=True, exist_ok=True)
    todos.to_parquet(HOGARES_PRECIOS, index=False)
    print(len(todos), "hogares")
