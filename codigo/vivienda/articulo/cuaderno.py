"""Lo que usan los cuadernos para enseñar las tablas, las figuras y las cifras igual que en el artículo."""
import re

from IPython.display import HTML, Image, display

from ajustes import FIGURAS, PAPEL
from vivienda.articulo.documentos import DOCUMENTO

ARTICULO = (PAPEL / "articulo.md").read_text(encoding="utf-8")
DOCUMENTO.numerar(ARTICULO)    # los números de tablas y figuras son los del artículo


def ensenar(texto):
    display(HTML(DOCUMENTO.html(DOCUMENTO.marcas(texto))))


def tabla(nombre):
    """Una tabla del artículo. La escribe tabla_nombre(), en vivienda/articulo/tablas.py."""
    ensenar(DOCUMENTO.tabla(nombre))


def figura(nombre):
    """Una figura del artículo, con su título y su nota. La dibuja la función de ese nombre, en vivienda/articulo/graficos.py."""
    titulo, nota = re.search(rf"\{{\{{figura:{nombre}:(.+?):(.+?)\}}\}}", ARTICULO).groups()
    ensenar(f"**{DOCUMENTO.numeros[nombre]}.** *{titulo}*")
    display(Image(FIGURAS / f"{nombre}.png", width=760))
    ensenar(f"*Nota.* {nota}")


def cifras(*filas):
    """Filas de pregunta, resultado y apartado. Las cifras se escriben con las mismas marcas que en el artículo."""
    lineas = ["| Pregunta | Resultado | Apartado |", "|:----|:-----|:-|", *("| " + " | ".join(f) + " |" for f in filas)]
    ensenar(DOCUMENTO.marcas("\n".join(lineas)))


def resumen():
    cifras(*RESUMEN)


RESUMEN = [
    ("¿Es necesaria la vivienda para los inquilinos?",
     "Sí: elasticidad de {{tenencia:2024:niveles:ingresos:Agregada:Alquiler:elasticidad_A}} en 2024 y "
     "{{tenencia:2025:niveles:ingresos:Agregada:Alquiler:elasticidad_A}} en 2025",
     "6.1"),
    ("¿Cuánto saldría con el método del INE, tal como se ha deducido?",
     "{{imputacion_oficial:2024:Alquiler:medida_hogar}} y {{imputacion_oficial:2025:Alquiler:medida_hogar}}",
     "6.2"),
    ("¿Qué parte de la necesidad aparente es medida?",
     "{{niveles:2024:Alquiler:parte_medida:0|%|0}} % y {{niveles:2025:Alquiler:parte_medida:0|%|0}} %",
     "6.2"),
    ("¿Y los propietarios sin hipoteca?",
     "2024: {{imputacion_oficial:2024:Propiedad sin hipoteca:opinion}} a "
     "{{imputacion_valor:2024:Propiedad sin hipoteca:valor_1.0}}. En los mismos hogares, el dato oficial da "
     "{{imputacion_oficial:2024:Propiedad sin hipoteca:diferencia}} menos que su opinión. 2025: "
     "{{imputacion_oficial:2025:Propiedad sin hipoteca:opinion}} a "
     "{{imputacion_valor:2025:Propiedad sin hipoteca:valor_1.0}}. En los mismos hogares, el dato oficial da "
     "{{imputacion_oficial:2025:Propiedad sin hipoteca:diferencia}} menos que su opinión",
     "6.3"),
    ("¿Y con hipoteca?",
     "2024: {{imputacion_oficial:2024:Propiedad con hipoteca:opinion}} a "
     "{{imputacion_valor:2024:Propiedad con hipoteca:valor_1.0}}. En los mismos hogares, el dato oficial da "
     "{{imputacion_oficial:2024:Propiedad con hipoteca:diferencia}} menos que su opinión. 2025: "
     "{{imputacion_oficial:2025:Propiedad con hipoteca:opinion}} a "
     "{{imputacion_valor:2025:Propiedad con hipoteca:valor_1.0}}. En los mismos hogares, el dato oficial da "
     "{{imputacion_oficial:2025:Propiedad con hipoteca:diferencia}} menos que su opinión",
     "6.3"),
    ("¿Se repite en encuestas que no se habían usado?",
     "2007 a 2015, opinión frente a dato oficial: {{otras_encuestas:2007-2015:Propiedad sin hipoteca:opinion}} y "
     "{{otras_encuestas:2007-2015:Propiedad sin hipoteca:ine_responde}} sin hipoteca; "
     "{{otras_encuestas:2007-2015:Propiedad con hipoteca:opinion}} y "
     "{{otras_encuestas:2007-2015:Propiedad con hipoteca:ine_responde}} con ella. No es una prueba independiente: la "
     "opinión forma parte del dato oficial",
     "6.3"),
    ("¿Crece el alquiler menos que el valor de la casa?",
     "Entre provincias, {{supuestos:2024:provincias::k}} {{supuestos:2024:provincias::k|intervalo}}. Entre zonas, "
     "{{supuestos:2024:zonas::k}} {{supuestos:2024:zonas::k|intervalo}} en 2024 y {{supuestos:2025:zonas::k}} "
     "{{supuestos:2025:zonas::k|intervalo}} en 2025",
     "6.3 y B.4"),
    ("¿Exageran más su alquiler los propietarios que más ingresan?",
     "No se aprecia: al doblarse los ingresos, {{condiciones_vida:2008:todos:al_doblar|%}} % "
     "{{condiciones_vida:2008:todos:al_doblar|intervalo|%}} respecto a los inquilinos (2008 a 2020). El suelo se rompería "
     "con un 2,5 o un 4 % más",
     "6.3 y B.4"),
    ("¿A quién afecta el error?",
     "Propietarios sin hipoteca, 2025: {{imputacion_oficial:2025:Propiedad sin hipoteca:euros_1|abs|-1}} euros de más al "
     "año en el quintil bajo y {{imputacion_oficial:2025:Propiedad sin hipoteca:euros_5|abs|-1}} de menos en el alto",
     "6.4"),
    ("¿Y si no se imputara?",
     "La elasticidad del conjunto pasaría de {{tenencia:2025:niveles:ingresos:Agregada:A:elasticidad}} a "
     "{{tenencia:2025:niveles:ingresos:Agregada:B:elasticidad}} (2025)",
     "6.5"),
    ("¿Qué ocurre donde el alquiler es un 10 % más caro?",
     "Los inquilinos ocupan un {{municipios_cantidad:Entre zonas:Metros:precio|abs|x10|1}} % menos de metros",
     "6.6"),
]
