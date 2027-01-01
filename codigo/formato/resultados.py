"""Las cifras del texto, leídas de los CSV donde se guardan los resultados. Así no hay que copiarlas a mano.

La marca {{ventas:2025:Norte}} busca en ventas.csv la fila de 2025 y Norte, y escribe su columna
«valor» con dos decimales. Qué columnas hay que dar para encontrar la fila lo dice el diccionario «columnas».

- Otra columna: {{ventas.error:2025:Norte}}.
- Otro formato, detrás de una barra: {{ventas:2025:Norte|%|0}}. Se pueden juntar varios:

    3               ese número de decimales; -1 redondea a decenas
    %               multiplica por cien, con un decimal
    abs             sin el signo
    x10             multiplica por diez, o por el número que se ponga
    falta           lo que le falta para llegar a uno
    p               como valor p: p = 0,012
    intervalo       [desde; hasta]
    con_intervalo   valor [desde; hasta]
"""
import re
from pathlib import Path

import pandas as pd

from formato.numeros import intervalo, num, valor_p


class Resultados:
    """Los CSV de una carpeta. columnas es {nombre del CSV: columnas que identifican cada fila, en orden}."""

    def __init__(self, carpeta, columnas):
        self.carpeta, self.columnas = Path(carpeta), columnas
        self.leidos = {}

    def __getitem__(self, nombre):
        if nombre not in self.leidos:
            self.leidos[nombre] = pd.read_csv(self.carpeta / f"{nombre}.csv")
        return self.leidos[nombre]

    def olvidar(self):
        """Para leer otra vez los CSV cuando se han vuelto a calcular."""
        self.leidos.clear()

    def fila(self, tabla, **filtros):
        """La única fila que cumple los filtros. Si no hay ninguna o hay varias, avisa. "" es una casilla vacía."""
        df = self[tabla]
        for columna, valor in filtros.items():
            df = df[df[columna].fillna("").astype(str) == str(valor)]
        assert len(df) == 1, f"{tabla} {filtros}: {len(df)} filas"
        return df.iloc[0]

    def cifra(self, marca):
        busca, *formato = marca.split("|")
        tabla, *valores = busca.split(":")
        tabla, _, columna = tabla.partition(".")
        assert len(valores) == len(self.columnas[tabla]), f"{marca}: hay que dar {self.columnas[tabla]}"
        return escribir(self.fila(tabla, **dict(zip(self.columnas[tabla], valores))), columna or "valor", formato)


def escribir(fila, columna, formato):
    if "p" in formato:
        return valor_p(fila[columna])
    numeros = [int(f) for f in formato if re.fullmatch(r"-?\d+", f)]
    por = 100 if "%" in formato else next((int(f[1:]) for f in formato if re.fullmatch(r"x\d+", f)), 1)
    decimales = numeros[0] if numeros else 1 if "%" in formato else 2
    if "intervalo" in formato:
        return intervalo(fila, decimales, por)
    valor = 1 - fila[columna] if "falta" in formato else abs(fila[columna]) if "abs" in formato else fila[columna]
    texto = num(round(por * valor, decimales) if decimales < 0 else por * valor, max(decimales, 0))
    return f"{texto} {intervalo(fila, decimales, por)}" if "con_intervalo" in formato else texto
