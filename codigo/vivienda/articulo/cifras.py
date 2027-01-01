"""De qué CSV sale cada cifra del artículo y qué columnas hay que dar para encontrarla.

En el texto, {{tenencia:2025:niveles:ingresos:Agregada:Alquiler:elasticidad_A}} es la fila de tenencia.csv con esos
valores, en el orden de esta lista. Los formatos que se añaden detrás de «|» están en formato/resultados.py.
"""
from scipy import stats

from ajustes import REPLICAS, SEMILLA, SORTEOS, TABLAS
from formato import Resultados, num

RESULTADOS = Resultados(TABLAS, {
    "cierre": ("anyo", "grupo", "medida"),
    "comprobaciones": ("anyo", "comprobacion", "grupo", "definicion", "medida"),
    "condiciones_vida": ("serie", "contratos", "medida"),
    "descomposicion": ("anyo", "quintiles_de", "definicion", "parte"),
    "elasticidades": ("anyo", "definicion", "estimador", "grupo"),
    "hipotesis": ("hipotesis", "anyo", "eje", "modelo", "contraste"),
    "imputacion_inquilinos": ("anyo", "alquiler", "medida"),
    "imputacion_lambda": ("anyo", "imputacion", "medida"),
    "imputacion_oficial": ("anyo", "grupo", "medida"),
    "imputacion_valor": ("anyo", "grupo", "medida"),
    "municipios_cantidad": ("version", "medida", "bien"),
    "municipios_contrastes": ("version", "sistema", "contraste"),
    "municipios_elasticidades": ("version", "medida", "bien"),
    "niveles": ("anyo", "grupo", "medida", "nivel"),
    "otras_encuestas": ("periodo", "grupo", "medida"),
    "precios_contrastes": ("variante", "sistema", "contraste"),
    "precios_efecto_renta": ("variante", "medida", "bien"),
    "precios_elasticidades": ("variante", "medida", "bien"),
    "propietarios": ("anyo", "grupo", "medida"),
    "sistema": ("anyo", "definicion", "bien", "medida"),
    "supuestos": ("anyo", "parte", "grupo", "medida"),
    "tenencia": ("anyo", "modelo", "eje", "lugar", "que", "medida"),
    "turismo": ("variante", "medida"),
})
fila = RESULTADOS.fila
DETECTABLE = stats.t.ppf(0.975, 16) + stats.t.ppf(0.8, 16)    # errores típicos: potencia del 80 % con 17 grupos


def cifra(marca):
    """Lo que va en lugar de {{marca}}. Las primeras no salen de los CSV."""
    if marca.startswith("replicas:"):        # {{replicas:engel}} o {{replicas:tenencia:total}}
        cuantas = REPLICAS
        for clave in marca.split(":")[1:]:
            cuantas = cuantas[clave]
        return str(cuantas)
    if marca in ("sorteos", "semilla"):
        return str({"sorteos": SORTEOS, "semilla": SEMILLA}[marca])
    if marca.startswith("menor_efecto:"):    # el menor efecto de los precios que se podría detectar
        variante, medida, bien = marca.split(":")[1:]
        return num(DETECTABLE * fila("precios_elasticidades", variante=variante, medida=medida, bien=bien)["error"], 1)
    return RESULTADOS.cifra(marca)
