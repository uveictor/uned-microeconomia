"""La única orden del trabajo.

    python trabajo.py                 lista de pasos, con lo que hace y lo que tarda cada uno
    python trabajo.py comprobar       mira si está instalado todo lo que hace falta
    python trabajo.py todo            todo, de principio a fin
    python trabajo.py datos           un bloque: datos, resultados o documentos
    python trabajo.py engel graficos  solo esos pasos, en ese orden
"""
import importlib
import importlib.util
import os
import sys
import time

# Un hilo por proceso. Los cálculos ya se reparten entre procesos, y si además cada uno abre varios hilos
# se estorban: con cuatro núcleos tarda más de diez veces más. Tiene que ir antes de cargar numpy
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

# Bloque: {paso: (módulo, minutos, qué hace)}. El orden importa: cada paso usa lo que dejan los anteriores
PASOS = {
    "datos": {
        "preparar": ("vivienda.datos.preparar", 1, "Descarga las encuestas de 2024 y 2025 y deja una fila por hogar"),
        "preparar_precios": ("vivienda.datos.preparar_precios", 3, "Lo mismo con las encuestas de 2006 a 2025 y el IPC"),
        "auditar": ("vivienda.datos.auditar", 1, "Comprueba los datos y escribe el diccionario de variables"),
        "describir": ("vivienda.datos.describir", 1, "Características de los hogares"),
    },
    "resultados": {
        "descomponer": ("vivienda.calculos.descomponer", 1, "Brecha entre quintiles, dentro de cada tenencia y por composición"),
        "estimar": ("vivienda.calculos.estimar", 5, "Curvas de Engel con las tres definiciones de vivienda"),
        "robustez": ("vivienda.calculos.robustez", 1, "Lo anterior con otras decisiones"),
        "tenencia": ("vivienda.calculos.tenencia", 5, "El modelo central: AIDS con elección de tenencia"),
        "sistema": ("vivienda.calculos.sistema", 1, "AIDS con trece bienes"),
        "engel": ("vivienda.calculos.engel", 1, "Forma de la curva y efecto renta de lo que ya se posee"),
        "imputacion": ("vivienda.calculos.imputacion", 2, "Qué se pierde al imputar por medias (Proposición 5)"),
        "comprobaciones": ("vivienda.calculos.comprobaciones", 1, "Perfiles, celdas al azar, primera etapa y logit"),
        "robustez_tenencia": ("vivienda.calculos.robustez_tenencia", 3, "El modelo central con otras decisiones"),
        "contrastes": ("vivienda.calculos.contrastes", 1, "Las hipótesis H1 a H6"),
        "precios": ("vivienda.calculos.precios", 1, "Sistema con el IPC de cada comunidad"),
        "municipios": ("vivienda.calculos.municipios", 1, "Sistema con los alquileres de cada zona"),
        "propietarios": ("vivienda.calculos.propietarios", 1, "Propietarios con el alquiler de su zona"),
        "metodo_ine": ("vivienda.calculos.metodo_ine", 1, "Deduce de los microdatos cómo imputa el INE"),
        "imputacion_oficial": ("vivienda.calculos.imputacion_oficial", 2, "Ese método, aplicado a los inquilinos y corregido"),
        "niveles": ("vivienda.calculos.niveles", 2, "Lo anterior con otros pesos y errores"),
        "supuestos": ("vivienda.calculos.supuestos", 1, "Los supuestos del rango de los propietarios"),
        "condiciones_vida": ("vivienda.calculos.condiciones_vida", 1, "El suelo del rango, con otra encuesta"),
        "otras_encuestas": ("vivienda.calculos.otras_encuestas", 2, "Lo mismo en las encuestas de 2007 a 2025"),
        "turismo": ("vivienda.calculos.turismo", 1, "El turismo como instrumento, que no sirve"),
    },
    "documentos": {
        "graficos": ("vivienda.articulo.graficos", 1, "Dibuja las figuras"),
        "escribir": ("vivienda.articulo.documentos", 1, "Escribe el artículo y la guía teórica en Word y PDF"),
    },
}
TODOS = {nombre: paso for bloque in PASOS.values() for nombre, paso in bloque.items()}


def lista():
    print(__doc__)
    for bloque, pasos in PASOS.items():
        print(f"{bloque} (unos {sum(p[1] for p in pasos.values())} minutos)")
        for nombre, (_, minutos, que) in pasos.items():
            print(f"  {nombre:20}{minutos:>2} min  {que}")


def comprobar():
    """Dice qué falta por instalar."""
    librerias = ("numpy", "pandas", "pyarrow", "scipy", "matplotlib", "requests", "openpyxl", "docx", "typst", "pypandoc",
                 "nbconvert", "datos_publicos")
    faltan = [n for n in librerias if not importlib.util.find_spec(n)]
    print(f"Falta {', '.join(faltan)}: pip install -r requirements.txt" if faltan
          else f"Está todo, con Python {sys.version.split()[0]}.")


def hacer(nombres):
    for nombre in nombres:
        inicio = time.time()
        print(f"--- {nombre}: {TODOS[nombre][2]}", flush=True)
        importlib.import_module(TODOS[nombre][0]).main()
        print(f"    {time.time() - inicio:.0f} segundos", flush=True)


def main(ordenes):
    if not ordenes:
        lista()
    elif ordenes == ["comprobar"]:
        comprobar()
    elif ordenes == ["todo"]:
        hacer(TODOS)
    elif len(ordenes) == 1 and ordenes[0] in PASOS:
        hacer(PASOS[ordenes[0]])
    elif raros := [o for o in ordenes if o not in TODOS]:
        print(f"No conozco: {', '.join(raros)}. Los pasos son:\n")
        lista()
    else:
        hacer(ordenes)


if __name__ == "__main__":    # los cálculos se reparten entre varios procesos, y sin esta línea se repetirían
    main(sys.argv[1:])
