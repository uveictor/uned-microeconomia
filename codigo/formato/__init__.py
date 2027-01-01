"""Tablas, gráficas y documentos con el mismo aspecto. No sabe nada del tema del trabajo: se puede llevar a otro.

    from formato import Documento, Graficas, Resultados, Tabla, num
"""
from formato.documento import Documento, Tabla
from formato.graficas import Graficas
from formato.numeros import con_intervalo, eje_con_coma, intervalo, num, valor_p
from formato.resultados import Resultados

__all__ = ["Documento", "Graficas", "Resultados", "Tabla", "con_intervalo", "eje_con_coma", "intervalo", "num",
           "valor_p"]
