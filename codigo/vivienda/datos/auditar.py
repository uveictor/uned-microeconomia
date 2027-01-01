"""Auditoría de los microdatos: diccionario, códigos del alquiler imputado, ausentes y atípicos."""
import numpy as np
import pandas as pd

from ajustes import ANYOS, TABLAS
from vivienda.comun import REGIMENES, cargar

DICCIONARIO = [
    ("NUMERO", "Identificador del hogar dentro del año", "Clave con el año; no enlaza hogares entre años"),
    ("FACTOR", "Factor de elevación", "Pondera; divide una vez los importes, que vienen elevados"),
    ("REGTEN", "Régimen de tenencia, de 1 a 6", "Cuatro regímenes; seis en la robustez"),
    ("GASTOT", "Gasto total de consumo, con alquileres imputados", "X en la definición A"),
    ("GASTMON", "Gasto monetario", "Eje de recursos"),
    ("GASTOTGR04", "Gasto del grupo 04", "Comprueba la suma de los códigos"),
    ("CODIGO, GASTO", "Gasto por código de cinco cifras (ECOICOP)", "Trece grupos y piezas del 04"),
    ("04210", "Alquiler imputado de la vivienda principal en propiedad", "Se quita en B y en C"),
    ("04221, 04223", "Alquiler imputado de otras viviendas a disposición del hogar", "Se quita en C"),
    ("04222", "Alquiler imputado de la vivienda principal cedida", "Se quita en C"),
    ("UC2", "Unidades de consumo, escala de la OCDE modificada", "Recursos por unidad de consumo"),
    ("NMIEMB, NMIEM2", "Miembros y menores de 14 años", "Controles"),
    ("NUMOCUP", "Miembros ocupados", "Control"),
    ("EDADSP, SEXOSP", "Edad y sexo del sustentador principal", "Controles"),
    ("ESTUDREDSP, SITUREDSP", "Estudios y actividad del sustentador principal", "Controles"),
    ("CCAA, TAMAMU", "Comunidad autónoma y tamaño del municipio", "Controles y estratos del bootstrap"),
    ("INTERIN", "Intervalo de ingresos netos mensuales del hogar", "Eje de recursos, por su punto medio"),
    ("IMPEXAC", "Ingreso neto mensual exacto", "Solo como comprobación"),
    ("SUPERF", "Superficie de la vivienda", "Descriptiva y celdas de imputación; no es control, por ser posterior a la elección"),
    ("VALOREST", "Valor de la vivienda según el propietario", "Contraste de la imputación (Proposición 5)"),
    ("ZONARES, TIPOEDIF, NHABIT, ANNOCON", "Entorno, tipo de edificio, habitaciones y antigüedad",
     "Imputación hedónica a los inquilinos")]


def kish(peso):
    """Tamaño muestral efectivo por la desigualdad de los pesos."""
    return peso.sum() ** 2 / (peso ** 2).sum()


def main():
    pd.DataFrame(DICCIONARIO, columns=["variable", "contenido", "uso"]).to_csv(
        TABLAS / "diccionario.csv", index=False)
    calidad, efectivos = [], []
    for anyo in ANYOS:
        df = cargar(anyo)
        peso = df["peso"].to_numpy()
        piezas = {"principal": df["imputado"], "otras": df["imputado_otras"], "cedida": df["imputado_cedida"]}
        limite = df["gasto"].quantile([0.01, 0.99]).to_numpy()
        fila = {"anyo": anyo, "hogares": len(df), "peso_minimo": peso.min(), "peso_maximo": peso.max(),
                "sin_ingreso_intervalo": int(df["ingreso_intervalo"].isna().sum()),
                "sin_ingreso_exacto": int(df["ingreso"].isna().sum()),
                "ingreso_medio_intervalo": np.average(df["ingreso_intervalo"].fillna(0), weights=peso)
                / np.average(df["ingreso_intervalo"].notna(), weights=peso),
                "gasto_p1": limite[0], "gasto_p99": limite[1], "gasto_maximo": df["gasto"].max(),
                "vivienda_real_nula": int((df["vivienda_c"] <= 0).sum()),
                "denominador_minimo_c": df["gasto_c"].min(),
                "sin_superficie": int(df["superficie"].isna().sum())}
        for nombre, valor in piezas.items():
            fila[f"{nombre}_hogares"] = np.average(valor > 0, weights=peso)
            fila[f"{nombre}_en_gasto"] = (valor * peso).sum() / (df["gasto"] * peso).sum()
        calidad.append(fila)
        for grupo in ("Todos", *REGIMENES):
            w = peso if grupo == "Todos" else peso[(df["grupo"] == grupo).to_numpy()]
            parte = df if grupo == "Todos" else df[df["grupo"] == grupo]
            con = (parte["ingreso_intervalo"] > 0).to_numpy()
            efectivos.append({"anyo": anyo, "grupo": grupo, "hogares": len(w), "efectivo": kish(w),
                              "con_ingresos": int(con.sum()), "efectivo_ingresos": kish(w[con]),
                              "con_otra_vivienda": int((parte["imputado_otras"] > 0).sum())})
    pd.DataFrame(calidad).to_csv(TABLAS / "calidad.csv", index=False)
    pd.DataFrame(efectivos).to_csv(TABLAS / "muestra_efectiva.csv", index=False)
