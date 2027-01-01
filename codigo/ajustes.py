"""Lo que se puede cambiar del trabajo sin tocar nada más.

Después de cambiar algo: `python trabajo.py todo`. Las cifras de las tablas, las figuras y el texto se
actualizan solas. Las frases, no: si un resultado cambia de sentido, hay que reescribirlas en paper/.
"""
from pathlib import Path

# --- Carpetas ---
RAIZ = Path(__file__).resolve().parent
HOGARES = RAIZ / "data" / "processed" / "hogares.parquet"                    # una fila por hogar, 2024 y 2025
HOGARES_PRECIOS = RAIZ / "data" / "processed" / "hogares_precios.parquet"    # lo mismo con las veinte encuestas
TABLAS = RAIZ / "outputs" / "tables"
FIGURAS = RAIZ / "outputs" / "figures"
GUARDADAS = RAIZ / "outputs" / "replicas"                                    # las réplicas que usan los contrastes
PAPEL = RAIZ / "paper"

# --- Años ---
ANYOS = (2024, 2025)                    # las dos encuestas del análisis principal
ANYOS_PRECIOS = range(2006, 2026)       # el sistema con precios
ANYOS_ENCUESTAS = range(2007, 2026)     # la repetición con otras encuestas
SIN_OPINION = range(2016, 2024)         # en estos años los microdatos no separan la opinión del hogar
ANYOS_ALQUILERES = (2011, 2024)         # primero y último de los alquileres por zona
ANYOS_CONDICIONES = range(2005, 2021)   # Encuesta de Condiciones de Vida con la opinión de los propietarios

# --- Azar ---
SEMILLA = 20261225
# Veces que se repite cada cálculo para saber su margen de error. Con menos va más deprisa y es menos preciso
REPLICAS = {
    "estimar": 1000,            # también descomponer y robustez
    "tenencia": {"monetario": 400, "total": 200, "ingresos": 400},
    "sistema": 480,
    "engel": 400,
    "imputacion": 400,
    "imputacion_oficial": 400,  # también niveles, supuestos y otras_encuestas
    "propietarios": 400,
    "comprobaciones": 400,
    "robustez_tenencia": 100,
    "condiciones_vida": 2000,
    "lugares": 2000,            # provincias y zonas, en supuestos
}
REPARTOS = 200                  # placebo de robustez
SORTEOS = 500                   # placebo de comprobaciones

# --- Supuestos sobre el alquiler de los propietarios (sección 6.3 y Anexo B.4) ---
PESO_OPINION = 0.3                      # lo que pesa la opinión del hogar en el dato del INE, según los microdatos
PESOS_PROBADOS = range(0, 101, 5)       # la prueba por niveles; el artículo enseña 0, 15, 30, 45, 60, 75 y 100
PERDIDAS = (0, 10, 16, 25)              # error al opinar. Kiel y Zabel (1999); Koblyakova et al. (2022), dos; caso extremo
RENDIMIENTOS = (1.0, 0.9, 0.8, 0.7)     # elasticidad del alquiler de mercado al valor de la vivienda
RENTABILIDAD = (0.045, 0.075)           # distritos de más y de menos renta. Banco de España, Documento Ocasional 2432
CONTRATO_RECIENTE = 3                   # años, en la Encuesta de Condiciones de Vida

# --- Aspecto ---
LETRA_WORD = "Times New Roman"
LETRA_FIGURAS = "Liberation Sans"
COLOR = {"A": "#257de0", "B": "#f47230", "C": "#00b894"}    # las tres definiciones de vivienda
TONO = {"Propiedad sin hipoteca": "#257de0", "Propiedad con hipoteca": "#f47230", "Alquiler": "#00b894",
        "Alquiler reducido o cesión": "#8a63d2"}
AMARILLO, MORADO, GRIS = "#f2a600", "#8e5bd0", "#c4c4c4"
