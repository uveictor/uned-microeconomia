"""Las tablas del artículo. Cada función devuelve una Tabla y se llama como la marca del texto: {{tabla:lambda}}.

Para cambiar una tabla (su título, sus columnas, su nota) basta con tocar su función. El número lo pone el documento
y el aspecto, formato/.
"""
import pandas as pd

from ajustes import ANYOS
from formato import Tabla, con_intervalo, intervalo, num
from vivienda.articulo.cifras import RESULTADOS, cifra, fila
from vivienda.comun import REGIMENES

# Columnas de texto, que van a la izquierda
IZQUIERDA = ("Régimen", "Def.", "Imputado que se retira", "Definición", "Contenido", "Uso", "Contraste",
             "Resultado", "Modelo", "Quiénes")
CASOS = [(a, g) for g in REGIMENES[:2] for a in ANYOS]
NIVELES = (0, 15, 30, 45, 60, 75, 100)


def tabla(titulo, cabecera, filas, nota, fuente="microdatos de la EPF (INE, 2025, 2026a)", izquierda=IZQUIERDA):
    return Tabla(titulo, cabecera, filas, f"{nota} Elaboración propia con {fuente}.", izquierda)


def tenencia(anyo, eje, lugar, que, medida, modelo="niveles"):
    return fila("tenencia", anyo=anyo, eje=eje, lugar=lugar, que=que, medida=medida, modelo=modelo)


def comprobacion(cual, **filtros):
    return fila("comprobaciones", comprobacion=cual, **filtros)


def oficial(anyo, grupo, medida):
    return fila("imputacion_oficial", anyo=anyo, grupo=grupo, medida=medida)


def nivel(anyo, grupo, medida, cual):
    return fila("niveles", anyo=anyo, grupo=grupo, medida=medida, nivel=cual)


def tabla_descriptivos():
    df = RESULTADOS["descriptivos"].query("anyo == 2025").set_index("grupo")
    variables = [("Hogares en la muestra", "muestra", 0, 1), ("Peso en la población (%)", "peso_poblacion", 1, 100),
                 ("Gasto total (€)", "gasto", 0, 1), ("Gasto monetario (€)", "gasto_monetario", 0, 1),
                 ("Alquiler imputado principal (€)", "imputado", 0, 1),
                 ("Cuota de vivienda, A (%)", "cuota_a", 1, 100), ("Cuota de vivienda, B (%)", "cuota_b", 1, 100),
                 ("Cuota de vivienda, C (%)", "cuota_c", 1, 100), ("Edad del sustentador", "edad", 1, 1),
                 ("Miembros del hogar", "miembros", 1, 1), ("Superficie (m²)", "superficie", 0, 1)]
    filas = [[nombre, *(num(df.loc[g, c] * k, d) for g in df.index)] for nombre, c, d, k in variables]
    return tabla("Características de los hogares por régimen de tenencia, 2025",
                 ["", "Todos", "Propiedad sin hipoteca", "Propiedad con hipoteca", "Alquiler",
                  "Alquiler reducido o cesión"], filas,
                 "Medias por hogar, ponderadas. Importes anuales. La cuota es la media de las cuotas de "
                 "cada hogar y no coincide con la cuota agregada que publica el INE.")


def tabla_descomposicion():
    df = RESULTADOS["descomposicion"].query("definicion != 'B-A'")
    filas = []
    for orden in df["quintiles_de"].unique():
        for definicion in "AB":
            celdas = [orden if definicion == "A" else "", definicion]
            for anyo in ANYOS:
                partes = [fila("descomposicion", anyo=anyo, quintiles_de=orden, definicion=definicion, parte=p)
                          for p in ("brecha", "dentro", "composicion")]
                celdas += [f"{num(partes[0]['pp'], 1)}\u00a0{intervalo(partes[0], 1)}",
                           *(num(p["pp"], 1) for p in partes[1:])]
            filas.append(celdas)
    return tabla("Diferencia de cuota de vivienda entre el quintil 5 y el 1, y su descomposición",
                 ["Quintiles de", "Def.", "Brecha 2024", "Dentro", "Comp", "Brecha 2025", "Dentro",
                  "Comp"], filas,
                 "Puntos porcentuales. Entre corchetes, intervalo de confianza del 95 % por *bootstrap*. "
                 "Dentro: variación dentro de cada régimen. Comp: composición por tenencia. El gasto "
                 "total equivalente es el criterio del INE.")


def tabla_elasticidades():
    filas = []
    for anyo in ANYOS:
        for estimador, nombre in (("lineal", "mínimos cuadrados"), ("instrumentada", "instrumentada")):
            filas.append([f"**{anyo}, {nombre}**", "", "", ""])
            for grupo in ("Todos", *REGIMENES):
                filas.append([grupo, *(con_intervalo(fila("elasticidades", anyo=anyo, definicion=d,
                                                   estimador=estimador, grupo=grupo)) for d in "ABC")])
            tenencia = "dentro" if estimador == "lineal" else "dentro_instrumentada"
            filas.append(["Todos, con tenencia como control",
                          *(con_intervalo(fila("elasticidades", anyo=anyo, definicion=d, estimador=tenencia,
                                        grupo="Todos")) for d in "ABC")])
        filas.append([f"**{anyo}, eje común de gasto monetario**", "", "", ""])
        filas.append(["Todos", *(con_intervalo(fila("elasticidades", anyo=anyo, definicion=d,
                                             estimador="eje_monetario", grupo="Todos")) for d in "ABC")])
    return tabla("Elasticidad gasto de la vivienda por definición y régimen de tenencia",
                 ["", "A. Todo el imputado", "B. Sin vivienda principal", "C. Sin imputado"], filas,
                 "Cuota lineal en el logaritmo del gasto, con controles, evaluada en la cuota media. Entre "
                 "corchetes, intervalo de confianza del 95 % por *bootstrap* ({{replicas:estimar}} réplicas). En la "
                 "versión instrumentada, el instrumento es el logaritmo de los ingresos. En el eje común se estima el "
                 "gasto en vivienda en euros según el gasto monetario, por pseudoverosimilitud de Poisson; su "
                 "nivel no es comparable con el de las otras filas.")


def tabla_perfiles():
    filas = []
    for d in "ABC":
        for grupo in REGIMENES[:3]:
            celdas = [d if grupo == REGIMENES[0] else "", grupo]
            celdas += [num(comprobacion("perfiles", anyo=a, grupo=grupo, definicion=d, medida=p)["valor"])
                       for a in ANYOS for p in ("P20", "P50", "P80")]
            celdas.append(num(100 * comprobacion("perfiles", anyo=2025, grupo=grupo, definicion=d,
                                                 medida="fuera_de_rango")["valor"], 1))
            filas.append(celdas)
    return tabla("Elasticidad gasto de cada régimen al mismo nivel de gasto",
                 ["Def.", "Régimen", "P20 2024", "P50 2024", "P80 2024", "P20 2025", "P50 2025", "P80 2025",
                  "Fuera (%)"], filas,
                 "Cuota lineal en el logaritmo del gasto, estimada en cada régimen y evaluada con las "
                 "características medias de toda la muestra. P20, P50 y P80 son los percentiles del gasto por "
                 "unidad de consumo de toda la población, los mismos euros para los tres regímenes. Fuera: "
                 "hogares de 2025 con una cuota prevista que no está entre 0 y 1.")


METODOS = ("Media de la zona", "Media de la zona y superficie", "Regresión hedónica", "Precio medio por m²",
           "Precio medio por m² y declarado")


def tabla_lambda():
    filas = []
    for metodo in METODOS:
        f = [fila("imputacion_lambda", anyo=a, imputacion=metodo, medida=m)
             for a in ANYOS for m in ("lambda", "imputada")]
        filas.append([metodo, *(con_intervalo(x) for x in f)])
    ciertas = [con_intervalo(fila("imputacion_lambda", anyo=a, imputacion=METODOS[0], medida="verdadera")) for a in ANYOS]
    filas.append(["**Alquiler que pagan**", "0", ciertas[0], "0", ciertas[1]])
    return tabla("Inquilinos: covarianza perdida y elasticidad con cinco formas de imputar",
                 ["Alquiler que se usa", "*λ* 2024", "Elasticidad 2024", "*λ* 2025", "Elasticidad 2025"], filas,
                 "*λ*: parte de la covarianza entre el alquiler y los ingresos que se pierde al imputar. Zona: "
                 "comunidad autónoma y tamaño de municipio. Superficie: tercios. La regresión hedónica usa zona, "
                 "entorno, tipo y antigüedad del edificio, habitaciones y superficie. La última forma promedia el precio "
                 "medio con el alquiler verdadero. Elasticidad según los ingresos, definición A. Intervalos del "
                 "95 % por *bootstrap* ({{replicas:imputacion}} réplicas).")


def tabla_valor():
    filas = []
    for anyo in ANYOS:
        for i, g in enumerate(REGIMENES[:2]):
            f = [fila("imputacion_valor", anyo=anyo, grupo=g, medida=m)
                 for m in ("ine", "valor_1.0", "diferencia_1.0", "lambda_1.0", "lambda_umbral")]
            filas.append([str(anyo) if i == 0 else "", g, *(con_intervalo(x) for x in f)])
    return tabla("Propietarios: elasticidad con el alquiler del INE y con el valor declarado de la vivienda",
                 ["Año", "Régimen", "Con el INE", "Con el valor", "Diferencia", "*λ*", "*λ*°"], filas,
                 "Definición A, según los ingresos. Con el valor: alquiler proporcional al que el hogar da a su vivienda, "
                 "con la misma media por zona que el del INE. *λ*: parte de la covarianza que falta en el del INE. *λ*°: "
                 "la que haría falta para que la elasticidad fuera uno. Hogares que declaran el valor. Intervalos del "
                 "95 % por *bootstrap* ({{replicas:imputacion}} réplicas).")


def tabla_sensibilidad():
    filas = []
    for g in REGIMENES[:2]:
        for i, (nombre, medida) in enumerate((
                ("Alquiler del INE", "ine"), ("Valor, *η* = 1", "valor_1.0"), ("Valor, *η* = 0,9", "valor_0.9"),
                ("Valor, *η* = 0,8", "valor_0.8"), ("Valor, *η* = 0,7", "valor_0.7"),
                ("INE, Poisson", "ine_ppml"), ("Valor, *η* = 1, Poisson", "ppml_1.0"),
                ("INE, todos los hogares", "ine_todos"), ("Valor, *η* = 1, sin filtro", "sin_filtro"))):
            f = [fila("imputacion_valor", anyo=a, grupo=g, medida=medida) for a in ANYOS]
            filas.append([g if i == 0 else "", nombre,
                          *(num(x["valor"]) if pd.isna(x["desde"]) else con_intervalo(x) for x in f)])
    return tabla("Propietarios: la elasticidad según la relación entre alquiler y valor",
                 ["Régimen", "Alquiler que se usa", "2024", "2025"], filas,
                 "*η* es la elasticidad del alquiler de mercado al valor de la vivienda: con *η* menor que uno, las casas "
                 "caras se alquilan por una parte menor de su valor. Sin filtro: incluye los valores de menos de 200 "
                 "o más de 15 000 euros por metro cuadrado. Intervalos del 95 % por *bootstrap* "
                 "({{replicas:imputacion}} réplicas).",
                 izquierda=("Alquiler que se usa",))


def tabla_intracelda():
    casos = (("Alquiler", "pagado", "Alquiler pagado, inquilinos"),
             (REGIMENES[0], "INE", "Imputado del INE, sin hipoteca"), (REGIMENES[0], "valor", "Valor declarado, sin hipoteca"),
             (REGIMENES[1], "INE", "Imputado del INE, con hipoteca"), (REGIMENES[1], "valor", "Valor declarado, con hipoteca"))
    filas = []
    for anyo in ANYOS:
        for i, (grupo, origen, nombre) in enumerate(casos):
            f = [comprobacion("intracelda", anyo=anyo, grupo=grupo, definicion=origen, medida=m)
                 for m in ("total", "entre", "dentro", "azar")]
            filas.append([str(anyo) if i == 0 else "", nombre,
                          *(f"{num(100 * x['valor'], 1)} {intervalo(x, 1, 100)}" for x in f)])
    return tabla("Relación del alquiler con los ingresos, entre celdas y dentro de ellas",
                 ["Año", "Alquiler", "Total", "Entre celdas", "Dentro", "Al azar"], filas,
                 "Covarianza del alquiler con el logaritmo de los ingresos, sin lo que explican los controles, partida por "
                 "el alquiler medio y multiplicada por cien. Celda: comunidad autónoma, tamaño de municipio y tercio de "
                 "superficie. Al azar: media y rango central del 95 % de {{sorteos}} repartos del alquiler entre los "
                 "hogares de cada celda. Los demás intervalos son del 95 % por *bootstrap* "
                 "({{replicas:comprobaciones}} réplicas).",
                 izquierda=("Alquiler",))


def tabla_robustez():
    df = RESULTADOS["robustez"].query("anyo == 2025")
    filas = []
    for variante in df["variante"].unique():
        f = {d: fila("robustez", anyo=2025, variante=variante, definicion=d) for d in "ABC"}
        filas.append([variante, num(f["A"]["hogares"], 0),
                      *(f"{num(f[d]['elasticidad'])} {intervalo(f[d])}" for d in "ABC")])
    return tabla("Elasticidad gasto de la vivienda con otras decisiones, 2025",
                 ["Variante", "Hogares", "A", "B", "C"], filas,
                 "Cuota lineal, todos los hogares. Intervalos del 95 % con errores robustos a "
                 "heterocedasticidad, que toman la cuota media como dada.")


CORTOS = {"ingresos": "Ingresos", "total": "Gasto total", "monetario": "Gasto monetario"}


def tabla_tenencia():
    """La elasticidad agregada y sus dos márgenes, por eje de recursos."""
    filas = []
    for eje in CORTOS:
        for d in "ABC":
            celdas = [CORTOS[eje] if d == "A" else "", d]
            for anyo in ANYOS:
                celdas += [con_intervalo(tenencia(anyo, eje, "Agregada", d, "elasticidad")),
                           *(num(tenencia(anyo, eje, "Agregada", d, f"brecha_{m}")["valor"])
                             for m in ("intensivo", "composicion"))]
            filas.append(celdas)
    return tabla("Elasticidad gasto de la vivienda con elección de tenencia y sus dos márgenes",
                 ["Recursos", "Def.", "Elasticidad 2024", "Intens.", "Comp.", "Elasticidad 2025",
                  "Intens.", "Comp."], filas,
                 "La elasticidad es uno más el margen intensivo más el de composición. Gasto por régimen "
                 "por pseudoverosimilitud de Poisson y tenencia por logit multinomial, sobre los mismos "
                 "recursos por unidad de consumo. Entre corchetes, intervalo de confianza del 95 % por "
                 "*bootstrap* ({{replicas:tenencia:ingresos}} réplicas; {{replicas:tenencia:total}} con el gasto total).")


def tabla_central():
    """Lo mismo, solo según los ingresos."""
    filas = []
    for d, nombre in zip("ABC", ("**A.** Todo el imputado (INE)", "**B.** Sin la vivienda principal", "**C.** Sin imputado")):
        celdas = [nombre]
        for anyo in ANYOS:
            celdas += [con_intervalo(tenencia(anyo, "ingresos", "Agregada", d, "elasticidad")),
                       *(num(tenencia(anyo, "ingresos", "Agregada", d, f"brecha_{m}")["valor"])
                         for m in ("intensivo", "composicion"))]
        filas.append(celdas)
    return tabla("Elasticidad gasto de la vivienda en el conjunto de los hogares y sus dos partes",
                 ["Qué se cuenta", "Elasticidad 2024", "Intens.", "Comp.", "Elasticidad 2025", "Intens.", "Comp."], filas,
                 "Según los ingresos por unidad de consumo. La elasticidad es uno más la parte intensiva (Intens.) más "
                 "la de composición (Comp.). Entre corchetes, intervalo del 95 % por *bootstrap* "
                 "({{replicas:tenencia:ingresos}} réplicas).")


def tabla_regimenes():
    filas = []
    for anyo in ANYOS:
        for i, g in enumerate(REGIMENES[:3]):
            f = [str(anyo) if i == 0 else "", g]
            f += [con_intervalo(tenencia(anyo, "ingresos", "Agregada", g, f"elasticidad_{d}")) for d in "ABC"]
            f += [num(tenencia(anyo, "ingresos", "Agregada", g, m)["valor"]) if i < 2 else "—"
                  for m in ("peso_imputado", "umbral")]
            filas.append(f)
    return tabla("Elasticidad gasto dentro de cada régimen y umbral de la Proposición 1, según los "
                 "ingresos", ["Año", "Régimen", "A", "B", "C", "*s*", "*s*\\*"], filas,
                 "*s* es la parte imputada de la vivienda principal en el gasto en vivienda. *s*\\* es la "
                 "parte desde la que un bien de lujo sin imputar pasa a ser necesario; un valor negativo "
                 "indica que ya es necesario sin imputar. Intervalos del 95 % por *bootstrap* "
                 "({{replicas:tenencia:ingresos}} réplicas).")


def tabla_sistema():
    bienes = list(dict.fromkeys(RESULTADOS["sistema"].query("medida == 'elasticidad'")["bien"]))
    filas = []
    for b in bienes:
        f = [fila("sistema", anyo=2025, definicion=d, bien=b, medida="elasticidad") for d in "ABC"]
        razones = ["—", "—"] if b == "Vivienda y suministros" else [
            con_intervalo(fila("sistema", anyo=2025, definicion=d, bien=b, medida="razon")) for d in "BC"]
        cuota = fila("sistema", anyo=2025, definicion="A", bien=b, medida="cuota")["valor"]
        filas.append([b, num(100 * cuota, 1), *(num(x["valor"]) for x in f), *razones])
    comunes = [con_intervalo(fila("sistema", anyo=2025, definicion=d, bien="Todos", medida="factor_comun")) for d in "BC"]
    filas.append(["**Factor común**", "", "", "", "", *comunes])
    return tabla("Curvas de Engel del AIDS con trece bienes, 2025",
                 ["Bien", "Cuota A (%)", "A", "B", "C", "Razón B/A", "Razón C/A"], filas,
                 "Elasticidades gasto en la cuota media. Cuota lineal en el logaritmo del gasto por unidad "
                 "de consumo de cada definición, con controles. La media ponderada de las trece "
                 "elasticidades es uno en las tres columnas. Intervalos del 95 % por *bootstrap* ({{replicas:sistema}} "
                 "réplicas).")


def tabla_cierre():
    filas = []
    for anyo in ANYOS:
        for i, g in enumerate(REGIMENES[:3]):
            f = [fila("cierre", anyo=anyo, grupo=g, medida=m)
                 for m in ("A_datos", "A_si_C_lineal", "C_datos", "C_si_A_lineal")]
            filas.append([str(anyo) if i == 0 else "", g, *(f"{num(x['valor'], 3)} {intervalo(x, 3)}" for x in f)])
    return tabla("Curvatura de la cuota de vivienda, observada y prevista por la dotación",
                 ["Año", "Régimen", "A, datos", "A, si C es lineal", "C, datos", "C, si A es lineal"], filas,
                 "Coeficiente del cuadrado del logaritmo del gasto por unidad de consumo de cada definición, con "
                 "controles. «Si C es lineal» supone que el AIDS se cumple en el gasto monetario y añade la "
                 "dotación esperada; «si A es lineal», que se cumple en el gasto completo y la resta. Intervalos "
                 "del 95 % por *bootstrap* ({{replicas:engel}} réplicas).")


def tabla_imputacion():
    filas = []
    for anyo in ANYOS:
        for caso in ("Verdadero", "Media de la celda"):
            f = [fila("imputacion_inquilinos", anyo=anyo, alquiler=caso, medida=m)
                 for m in ("elasticidad_ingresos", "elasticidad_dotacion", "A_datos", "C_si_A_lineal", "C_datos")]
            filas.append([str(anyo) if caso == "Verdadero" else "", caso, *(con_intervalo(x) for x in f[:2]),
                          *(f"{num(x['valor'], 3)} {intervalo(x, 3)}" for x in f[2:])])
    return tabla("Inquilinos: qué cambia si su alquiler se sustituye por una media",
                 ["Año", "Alquiler", "Elasticidad A", "Dotación", "Curvatura A", "C, si A es lineal", "Curvatura C"],
                 filas, "Alquiler principal tratado como si fuera imputado: el que paga cada hogar y la media de los "
                 "inquilinos de la misma comunidad, tamaño de municipio y tercio de superficie. Elasticidad A: "
                 "según los ingresos. Dotación: elasticidad del alquiler al resto del gasto monetario. El gasto C "
                 "no incluye el alquiler. Intervalos del 95 % por *bootstrap* ({{replicas:engel}} réplicas).",
                 izquierda=("Alquiler",))


def tabla_efecto_renta():
    filas = []
    for anyo in ANYOS:
        for g in ("Todos", *REGIMENES[:3]):
            filas.append([str(anyo) if g == "Todos" else "", g,
                          *(con_intervalo(fila("efecto_renta", anyo=anyo, grupo=g, medida=m))
                            for m in ("sin_dotacion", "con_dotacion", "compensado"))])
    return tabla("Efecto renta de una subida del alquiler sobre la vivienda consumida",
                 ["Año", "Régimen", "Si todo se paga", "Con dotación", "Diferencia"], filas,
                 "Término de renta de la ecuación de Slutsky en elasticidades: variación porcentual del "
                 "consumo de vivienda por cada 1 % que sube el alquiler, sin contar el efecto sustitución, "
                 "que un solo corte no identifica. Definición A. Intervalos del 95 % por *bootstrap* "
                 "({{replicas:engel}} réplicas).")


def tabla_formas():
    filas = []
    for d in "ABC":
        for modelo in ("LES y Rotterdam", "AIDS", "QUAIDS"):
            f = [fila("formas_engel", anyo=a, definicion=d, modelo=modelo) for a in ANYOS]
            filas.append([d if modelo.startswith("LES") else "", modelo, *(num(x["r2"], 4) for x in f),
                          *(num(f[1][p]) for p in ("P20", "P50", "P80"))])
    return tabla("Ajuste de la curva de Engel de tres modelos de demanda",
                 ["Def.", "Modelo", "R² 2024", "R² 2025", "P20", "P50", "P80"], filas,
                 "Regresiones ponderadas de la cuota de vivienda con los mismos controles. LES y Rotterdam: "
                 "inversa del gasto. AIDS: logaritmo. QUAIDS: logaritmo y su cuadrado. P20, P50 y P80: "
                 "elasticidad de 2025 en esos percentiles del gasto por unidad de consumo.")


def tabla_robustez_tenencia():
    dueno, filas = REGIMENES[0], []
    for v in RESULTADOS["robustez_tenencia"]["variante"].unique():
        f = {(q, m): fila("robustez_tenencia", anyo=2025, variante=v, que=q, medida=m)
             for q, m in (("A", "elasticidad"), ("B", "elasticidad"), ("C", "elasticidad"),
                          ("B", "composicion"), (dueno, "elasticidad_B"))}
        filas.append([v, *(con_intervalo(x) for x in f.values())])
    return tabla("El modelo con elección de tenencia, con otras decisiones, 2025",
                 ["Variante", "A", "B", "C", "Composición, B", "Sin hipoteca, B"], filas,
                 "Según los ingresos por unidad de consumo. Composición: derivada logarítmica del gasto en "
                 "vivienda debida al cambio de tenencia. La última columna es la elasticidad B de los "
                 "propietarios sin hipoteca. Intervalos del 95 % por *bootstrap* ({{replicas:robustez_tenencia}} réplicas).")


def tabla_aids():
    filas = []
    for d in "ABC":
        for i, g in enumerate(REGIMENES):
            filas.append([d if i == 0 else "", g] + [
                con_intervalo(fila("tenencia", anyo=2025, eje="monetario", modelo="aids", lugar="Agregada", que=g,
                            medida=f"{m}_{d}")) for m in ("beta", "elasticidad")] + [
                "0 (referencia)" if i == 0 else
                con_intervalo(fila("tenencia", anyo=2025, eje="monetario", modelo="aids", lugar="Agregada", que=g,
                            medida=f"theta_{d}"))])
    return tabla("Parámetros del AIDS con tenencia, 2025",
                 ["Def.", "Régimen", "*β*", "Elasticidad", "*θ*"], filas,
                 "*β*: pendiente de la cuota. *θ*: coeficiente del logaritmo del gasto en el logit, respecto a "
                 "la propiedad sin hipoteca. El gasto es el de cada definición, por unidad de consumo. "
                 "Intervalos del 95 % por *bootstrap* ({{replicas:tenencia:monetario}} réplicas).")


BIENES = {"alquiler": "Alquiler", "energia": "Energía", "alimentos": "Alimentos", "transporte": "Transporte",
          "resto": "Resto"}


def tabla_precios():
    def celda(medida, bien):
        f = fila("precios_elasticidades", variante="Principal", medida=medida, bien=bien)
        return f"{num(f['valor'])} ({num(f['error'])})"

    medidas = ("cuota", "gasto", "marshall", "hicks", "marshall_alquiler", "hicks_alquiler")
    hogares = RESULTADOS["precios_elasticidades"].query("variante == 'Principal'")["hogares"].iloc[0]
    return tabla("El AIDS con precios: elasticidades de los inquilinos, 2006–2025",
                 ["Bien", "Cuota", "Gasto", "Precio propio, *e*", "Precio propio, *e*\\*", "Alquiler, *e*",
                  "Alquiler, *e*\\*"],
                 [[nombre, *(celda(m, bien) for m in medidas)] for bien, nombre in BIENES.items()],
                 "Entre paréntesis, el error típico por *jackknife* de comunidades. *e*: elasticidad de Marshall. "
                 "*e*\\*: elasticidad compensada. Homogeneidad y simetría impuestas. Efectos fijos de comunidad y "
                 f"de año. {num(hogares, 0)} hogares. Precios: IPC de cada comunidad (INE, 2026b).")


def tabla_precios_demas():
    quienes = ("Inquilinos", "Propietarios")
    filas = [[nombre, *(con_intervalo(fila("precios_demas_bienes", variante="Principal", medida=q, bien=bien)) for q in quienes)]
             for bien, nombre in list(BIENES.items())[1:]]
    hogares = [num(fila("precios_contrastes", variante="Principal", sistema=q, contraste="Precio del alquiler")["hogares"], 0)
               for q in quienes]
    filas.append(["Los cuatro a la vez", *(cifra(f"precios_contrastes.p:Principal:{q}:Precio del alquiler|p") for q in quienes)])
    return tabla("Efecto del precio del alquiler sobre los demás bienes",
                 ["Bien", *quienes], filas,
                 "Elasticidad *κ* de la Proposición 6: respuesta de cada bien al alquiler, dados los otros precios y "
                 "lo gastado en los cuatro. Intervalos del 95 % por *jackknife* de comunidades. Contraste conjunto: "
                 f"*F*(3, 14). {hogares[0]} inquilinos y {hogares[1]} propietarios.")


def tabla_cantidad():
    versiones = ("Entre zonas", "En el tiempo")
    filas = []
    for medida, nombre in (("Alquiler por metro", "Alquiler por metro que paga"), ("Metros", "Metros de vivienda"),
                           ("Alquiler", "Alquiler al mes")):
        filas.append([nombre, *(con_intervalo(fila("municipios_cantidad", version=v, medida=medida, bien="precio"))
                                for v in versiones),
                      con_intervalo(fila("municipios_cantidad", version=versiones[0], medida=medida, bien="gasto"))])
    filas.append(["Vivienda en el AIDS, compensada", *(con_intervalo(fila(
        "municipios_elasticidades", version=v, medida="hicks_alquiler", bien="alquiler")) for v in versiones), ""])
    hogares = num(fila("municipios_cantidad", version=versiones[0], medida="Metros", bien="precio")["hogares"], 0)
    return tabla("Inquilinos: respuesta al alquiler de su zona, 2011–2024",
                 ["Qué responde", "Al precio, entre zonas", "Al precio, en el tiempo", "Al gasto"], filas,
                 "Elasticidades. Las tres primeras filas son regresiones en logaritmos, con el gasto instrumentado con "
                 f"los ingresos ({hogares} hogares que declaran la superficie). La última es la elasticidad compensada "
                 "del AIDS. Entre zonas: efectos fijos de comunidad por año y del tamaño del municipio. En el tiempo: "
                 "efectos fijos de zona y de año. Intervalos del 95 % por *jackknife* de comunidades. Precios: "
                 "Ministerio de Vivienda y Agenda Urbana (2026).")


def tabla_propietarios():
    filas = []
    for anyo in ANYOS:
        for i, g in enumerate(REGIMENES[:2]):
            f = [fila("propietarios", anyo=anyo, grupo=g, medida=m) for m in ("ine", "de_zona", "corregida")]
            f += [fila("imputacion_valor", anyo=anyo, grupo=g, medida="valor_1.0"),
                  fila("propietarios", anyo=anyo, grupo=g, medida="lambda_umbral")]
            filas.append([str(anyo) if i == 0 else "", g, *(con_intervalo(x) for x in f)])
    parte = {a: con_intervalo(fila("propietarios", anyo=a, grupo="Alquiler", medida="lambda")) for a in ANYOS}
    return tabla("Propietarios: elasticidad con el alquiler de su zona, corregida con los inquilinos",
                 ["Año", "Régimen", "INE", "Precio de la zona", "Corregida", "Valor declarado", "*λ*°"], filas,
                 "Definición A, según los ingresos. Precio de la zona: alquiler por metro de la zona por los metros de la "
                 "vivienda. Corregida: con la ecuación (9) y la *λ* que el mismo método tiene en los inquilinos, "
                 f"{parte[2024]} en 2024 y {parte[2025]} en 2025. *λ*°: la que haría falta para que la elasticidad fuera "
                 "uno. La columna del valor declarado, de la {{ref:valor}}, usa solo a quienes lo declaran. Intervalos "
                 "del 95 % por *bootstrap* ({{replicas:propietarios}} réplicas), con la *λ* reestimada en cada una.")


def tabla_medidas():
    filas = []
    for anyo in ANYOS:
        for i, g in enumerate(REGIMENES[:2]):
            f = (oficial(anyo, g, "ine_todos"), oficial(anyo, g, "opinion"), oficial(anyo, g, "corregida"),
                 fila("propietarios", anyo=anyo, grupo=g, medida="corregida"),
                 fila("imputacion_valor", anyo=anyo, grupo=g, medida="valor_1.0"))
            filas.append([str(anyo) if i == 0 else "", g, *(con_intervalo(x) for x in f)])
    return tabla("Propietarios: entre qué valores está la elasticidad de la vivienda",
                 ["Año", "Régimen", "Dato del INE", "Suelo: opinión", "INE corregido", "Zona, corregido", "Techo: valor"],
                 filas,
                 "Definición A, según los ingresos. Opinión: el alquiler que el hogar cree que pagaría, en quienes "
                 "responden. INE corregido: con la ecuación (9) y la *λ* de los inquilinos parecidos. "
                 "Zona, corregido: alquiler municipal "
                 "por metros, corregido igual. Valor: alquiler proporcional al valor declarado. Intervalos del 95 % por "
                 "*bootstrap* ({{replicas:imputacion_oficial}} réplicas).")


def tabla_metodo_ine():
    d = RESULTADOS["metodo_ine_estratos"]
    filas = []
    for (tamano, zona), f in d.groupby(["tamano", "zona_ine"], sort=False):
        f = f.set_index("anyo")
        filas.append([tamano if zona == 1 else "", str(zona),
                      *(x for a in ANYOS for x in (num(f.loc[a, "precio"]), num(f.loc[a, "hogares"], 0),
                                                          num(f.loc[a, "opinion"], 0)))])
    parte = d.groupby("anyo")["reconstruido"].first()
    return tabla("Los dieciocho precios del método del INE, deducidos de los microdatos",
                 ["Superficie", "Zona", "€/m² 2024", "Hogares", "Opinión", "€/m² 2025", "Hogares", "Opinión"],
                 filas,
                 "Propietarios. Zona: de la más barata (1) a la más cara (6). Precio y opinión, al mes; "
                 "la opinión es la mediana. "
                 f"Se reconstruye el {num(100 * parte[2024], 0)} % de los hogares en 2024 y el "
                 f"{num(100 * parte[2025], 0)} % en "
                 "2025. El INE no publica estos precios: son una deducción de este trabajo.")


def tabla_parecidos():
    filas = []
    e = RESULTADOS["imputacion_oficial_equilibrio"].set_index(["anyo", "grupo", "cuando"])
    for anyo in ANYOS:
        f = [oficial(anyo, "Alquiler", m) for m in ("lambda_hogar", "verdadera", "medida_hogar")]
        filas.append([str(anyo), "Todos", *(con_intervalo(x) for x in f), "", ""])
        for g in REGIMENES[:2]:
            f = [oficial(anyo, g, m) for m in ("lambda", "inquilinos_verdadera", "inquilinos_medida")]
            filas.append(["", f"Parecidos a {g.replace('Propiedad', 'propietarios')}", *(con_intervalo(x) for x in f),
                          num(oficial(anyo, g, "efectivos")["valor"], 0),
                          f"{num(e.loc[(anyo, g, 'antes'), 'media'])} → {num(e.loc[(anyo, g, 'después'), 'media'])}"])
    return tabla("Lo que pierde el método del INE en los inquilinos, según a quién se parecen",
                 ["Año", "Quiénes", "*λ*", "Verdadera", "Con el método", "Efectivos", "Desajuste"],
                 filas,
                 "Verdadera: elasticidad con el alquiler que pagan. Con el método: con el del INE reconstruido. "
                 "Los pesos salen de "
                 "un logit con edad, hogar, estudios, trabajo, ingresos, lugar y casa. Efectivos: tamaño efectivo "
                 "de la muestra. "
                 "Desajuste: diferencia media entre los dos grupos en esos rasgos, en desviaciones típicas, "
                 "antes y después.")


def tabla_prueba():
    d = RESULTADOS["imputacion_oficial"]
    grupos = [g for g in d["grupo"].unique() if g not in ("Alquiler", "Prueba", *REGIMENES)]
    filas = [[g, *(num(oficial(a, g, m)["valor"]) for a in ANYOS for m in ("verdadera", "medida", "corregida"))]
             for g in grupos]
    filas.append(["**Error medio**", *(x for a in ANYOS for x in (
        "", num(oficial(a, "Prueba", "error_medida")["valor"]), num(oficial(a, "Prueba", "error_corregida")["valor"])))])
    return tabla("¿Funciona la corrección? Inquilinos corregidos con lo aprendido de los demás",
                 ["Grupo", "Verdadera 2024", "Medida", "Corregida", "Verdadera 2025", "Medida", "Corregida"],
                 filas,
                 "Verdadera: con el alquiler que pagan. Medida: con el método del INE reconstruido. "
                 "Corregida: con la *λ* de los "
                 "inquilinos que no son del grupo. Error medio: distancia media a la verdadera, sin signo.")


def tabla_niveles():
    def filas(medida, cuales, titulo):
        yield [f"**{titulo}**", "", "", "", ""]
        for k in cuales:
            f = [nivel(a, g, medida, k) for a, g in CASOS]
            yield [f"{k} %", *(f"**{con_intervalo(x)}**" if x["hasta"] >= 1 else con_intervalo(x) for x in f)]

    return tabla("Propietarios: la elasticidad de la vivienda con distintos niveles",
                 ["Nivel", "Sin hipoteca, 2024", "Sin hipoteca, 2025", "Con hipoteca, 2024", "Con hipoteca, 2025"],
                 [*filas("corregida", NIVELES, "Peso de la opinión en el dato del INE"),
                  *filas("perdida", (0, 10, 16, 25), "Error de los hogares al opinar")],
                 "En negrita, los casos en los que el intervalo incluye el uno y no se puede afirmar que sea un bien "
                 "necesario. Arriba, el dato del INE corregido con los inquilinos parecidos si el peso fuera el de "
                 "cada fila; el deducido es el 30 %. Abajo, la elasticidad con la opinión del hogar si esta perdiera "
                 "esa parte de la relación con los ingresos. Un 1,00 sin negrita es un número algo menor, "
                 "redondeado. Definición A. Intervalos del 95 % por *bootstrap* ({{replicas:imputacion_oficial}} réplicas).")


def tabla_niveles_peso():
    casos = [(2024, "Alquiler"), (2025, "Alquiler"), *CASOS]
    return tabla("La elasticidad sin corregir, según lo que pese la opinión del hogar",
                 ["Peso", "Inquilinos 2024", "Inquilinos 2025", "Sin hipoteca 2024", "Sin hipoteca 2025",
                  "Con hipoteca 2024", "Con hipoteca 2025"],
                 [[f"{k} %", *(num(nivel(a, g, "peso", k)["valor"]) for a, g in casos)] for k in NIVELES],
                 "Alquiler imputado rehecho con cada peso y la misma media. En los inquilinos la opinión se sustituye por "
                 "lo que pagan, así que el 100 % es la elasticidad verdadera. Propietarios que opinan. Definición A.")


def tabla_escalera():
    """El rango de los propietarios según cuántos supuestos se acepten."""
    def valor(caso, tabla, medida):
        return num(fila(tabla, anyo=caso[0], grupo=caso[1], medida=medida)["valor"])
    sin = ("supuestos", "sin_direccion_desde"), ("supuestos", "sin_direccion_hasta")
    oficial, opinion = ("imputacion_oficial", "ine_todos"), ("imputacion_oficial", "opinion")
    escalones = (("Solo que el alquiler esté entre el 4,5 y el 7,5 % del valor", *sin),
                 ("Y que la media por estrato oculte relación con los ingresos", oficial, sin[1]),
                 ("Y que quien más ingresa no exagere más su alquiler", opinion, sin[1]),
                 ("Y que las casas caras no renten más", opinion, ("imputacion_valor", "valor_1.0")))
    return tabla("El rango de los propietarios según lo que se suponga",
                 ["Lo que se supone", "Sin hipoteca, 2024", "Sin hipoteca, 2025",
                  "Con hipoteca, 2024", "Con hipoteca, 2025"],
                 [[nombre, *(f"{valor(c, *a)} a {valor(c, *b)}" for c in CASOS)]
                  for nombre, a, b in escalones],
                 "Cada fila añade un supuesto a las anteriores. En la primera se busca, entre todos los repartos posibles, "
                 "el que da la menor y la mayor elasticidad; los dos porcentajes son las rentabilidades medias de los "
                 "distritos con más y con menos renta [@khametshin2024, p. 38]. Definición A. Sin el error de la muestra, "
                 "que se ve en la figura siguiente.")


def tabla_supuestos():
    """Las comprobaciones con datos españoles."""
    def f(anyo, parte, grupo, medida):
        d = RESULTADOS["supuestos"].query("anyo == @anyo and parte == @parte and medida == @medida")
        d = d if grupo is None else d[d["grupo"] == grupo]
        return con_intervalo(d.iloc[0]) if len(d) else "—"
    k = [(n, p, None, m) for n, p in (("Entre provincias", "provincias"), ("Entre zonas de la encuesta", "zonas"),
                                      ("Casa a casa, en la misma zona", "casas")) for m in ("k", "k_inversa")]
    filas = [["**Techo: cuánto crece el alquiler si el valor crece un 1 %**", "", ""]]
    filas += [[n + (", regresión inversa" if m == "k_inversa" else ""), f(2024, p, g, m), f(2025, p, g, m)] for n, p, g, m in k]
    for titulo, medida in (("**Suelo: cuánto crece si el alquiler de mercado de la zona es un 1 % mayor**", "pendiente"),
                           ("**Cuánto se aleja del alquiler de mercado si los ingresos crecen un 1 %**", "exceso")):
        filas.append([titulo, "", ""])
        filas += [[n, f(2024, "opinion", g, medida), f(2025, "opinion", g, medida)] for n, g in (
            ("Opinión de los propietarios", "Propietarios"), ("Lo que pagan los inquilinos", "Alquiler"),
            ("Diferencia", "Diferencia"))]
    return tabla("Los supuestos del rango, con datos españoles", ["Comprobación", "2024", "2025"], filas,
                 "Elasticidades. En provincias, alquiler y valor tasado por metro del Ministerio de Vivienda; en "
                 "zonas, el mismo "
                 "alquiler y el valor que declaran los propietarios. La regresión inversa sirve de límite "
                 "superior cuando los dos "
                 "datos tienen error. El último bloque no estaba en las reglas previas. Intervalos del 95 % por "
                 "*bootstrap* de "
                 "provincias, de zonas o de hogares.",
                 "datos del Ministerio de Vivienda (2026) y microdatos de la EPF (INE, 2025, 2026a)")


def tabla_condiciones_vida():
    """El suelo del rango con la Encuesta de Condiciones de Vida, por series de años sin hogares repetidos."""
    def f(serie, contratos, medida):
        r = fila("condiciones_vida", serie=serie, contratos=contratos, medida=medida)
        return f"{num(r['valor'], 3)} {intervalo(r, 3)}"
    filas = []
    for contratos, titulo in (("todos", "Todos los inquilinos"), ("recientes", "Inquilinos con contrato de hasta tres años")):
        filas.append([f"**{titulo}**", "", "", ""])
        filas += [[", ".join(str(a) for a in range(s, 2021, 4)),
                   *(f(s, contratos, m) for m in ("propietarios", "inquilinos", "diferencia"))] for s in (2008, 2005, 2006, 2007)]
    return tabla("Cuánto crece el alquiler con los ingresos: opinión del propietario y pago del inquilino",
                 ["Encuestas", "Propietarios", "Inquilinos", "Diferencia"], filas,
                 "Elasticidad del alquiler respecto a la renta disponible por unidad de consumo, entre viviendas de "
                 "igual año, comunidad, urbanización, tipo y número de habitaciones. La primera serie es la principal. "
                 "Dentro de cada una no se repiten hogares; entre ellas, sí. Intervalos del 95 % por *bootstrap* de "
                 "hogares, con {{replicas:condiciones_vida}} réplicas.",
                 "microdatos de la Encuesta de Condiciones de Vida (INE, 2020)")


def tabla_encuestas():
    """Año a año, lo que se puede repetir con las encuestas que no se habían usado."""
    def v(periodo, grupo, medida):
        d = RESULTADOS["otras_encuestas"].query("periodo == @periodo and grupo == @grupo and medida == @medida")
        return d.iloc[0] if len(d) else None
    def n(x):
        return "—" if x is None else num(x["valor"])
    filas = []
    for periodo in [*map(str, range(2007, 2026)), "2007-2015", "2016-2023"]:
        solo = v(periodo, "Método", "solo_media")
        filas.append([periodo.replace("-", "–"), "—" if solo is None else num(100 * solo["valor"], 0),
                      n(v(periodo, "Alquiler", "verdadera")), n(v(periodo, "Alquiler", "ine")),
                      *(n(v(periodo, g, m)) for g in REGIMENES[:2] for m in ("ine", "opinion"))])
    return tabla("Las encuestas de 2007 a 2025, una a una",
                 ["Año", "Solo media (%)", "Inquilinos, lo que pagan", "Inquilinos, método del INE", "Sin hipoteca, INE",
                  "Sin hipoteca, opinión", "Con hipoteca, INE", "Con hipoteca, opinión"], filas,
                 "«Solo media» es la parte de los propietarios cuyo alquiler por metro se repite exactamente en "
                 "casas de al menos "
                 "tres tamaños. Entre 2016 y 2023 no hay rastro de la opinión y no se puede separar. A los "
                 "inquilinos se les aplica el "
                 "método de cada año. Definición A, según los ingresos. Las cifras de 2024 y 2025 difieren algo "
                 "de las del texto "
                 "porque aquí el dato del INE se calcula con los hogares en los que se separan las dos partes. "
                 "La caída de los inquilinos en "
                 "2021 se debe sobre todo a un hogar con mucho gasto e ingresos declarados muy bajos.")


def tabla_tercios():
    filas = []
    for g, medidas in (("Alquiler", (("verdadera", "Lo que pagan"),)),
                       *((g, (("ine", "Dato del INE"), ("opinion", "Opinión"), ("corregida", "INE corregido")))
                         for g in REGIMENES[:2])):
        for i, (m, nombre) in enumerate(medidas):
            for j, a in enumerate(ANYOS):
                filas.append([("Inquilinos" if g == "Alquiler" else g) if i + j == 0 else "", nombre if j == 0 else "", str(a),
                              *(con_intervalo(nivel(a, g, f"tercio_{m}", k)) for k in (1, 2, 3))])
    return tabla("La elasticidad de la vivienda por tercios de ingresos",
                 ["Régimen", "Medida", "Año", "Tercio bajo", "Tercio medio", "Tercio alto"], filas,
                 "Tercios de los ingresos por unidad de consumo dentro de cada régimen. La corrección usa la misma *λ* en "
                 "los tres. Definición A. Intervalos del 95 % por *bootstrap* ({{replicas:imputacion_oficial}} réplicas).")


def tabla_precios_variantes():
    def p(variante, sistema, contraste):
        valor = fila("precios_contrastes", variante=variante, sistema=sistema, contraste=contraste)["p"]
        return "< 0,001" if valor < 0.001 else num(valor, 3)

    filas = []
    for v in RESULTADOS["precios_elasticidades"]["variante"].unique():
        f = fila("precios_elasticidades", variante=v, medida="hicks", bien="alquiler")
        filas.append([v, f"{num(f['valor'])} ({num(f['error'])})",
                      *(p(v, "Inquilinos", c) for c in ("Homogeneidad", "Simetría", "Homogeneidad y simetría")),
                      *(p(v, q, "Precio del alquiler") for q in ("Inquilinos", "Propietarios"))])
    return tabla("El sistema con precios, con otras decisiones",
                 ["Variante", "Alquiler, *e*\\*", "Homog.", "Simetría", "Las dos", "*κ* = 0, inquilinos",
                  "*κ* = 0, propietarios"], filas,
                 "Segunda columna: elasticidad compensada del alquiler y su error típico. Las demás son valores *p* sin "
                 "corregir. Principal: efectos fijos de año. Tendencia común: polinomio de segundo grado y variables "
                 "para 2020, 2021 y los cambios de base. Tendencias propias: una por comunidad, con los efectos de "
                 "año. Gasto instrumentado: con los ingresos. El IPVA cubre de 2011 a 2024, sin Navarra ni el País Vasco.")


def tabla_turismo():
    medidas = ("Primera etapa", "Metros, forma reducida", "Ingresos de los inquilinos", "Metros de los propietarios")
    filas = []
    for v in RESULTADOS["turismo"]["variante"].unique():
        f = [fila("turismo", variante=v, medida=m) for m in medidas]
        filas.append([v, con_intervalo(f[0]), num(f[0]["F"], 1), *(con_intervalo(x) for x in f[1:])])
    return tabla("El turismo como instrumento del alquiler, 2011–2024",
                 ["Variante", "Alquiler de la zona", "*F*", "Metros, inquilinos", "Ingresos, inquilinos",
                  "Metros, propietarios"], filas,
                 "Efecto del instrumento (peso de la vivienda secundaria en 2011 por el logaritmo de las noches de hotel "
                 "de extranjeros en España) sobre cada variable, en logaritmos. Efectos fijos de zona y de año, controles "
                 "del hogar y, salvo en su propia columna, ingresos. "
                 "Intervalos del 95 % y *F* por *jackknife* de quince "
                 "comunidades. La última variante se añadió después de ver las demás. Datos del instrumento: "
                 "INE, tablas 3456 (Censo de 2011) y 2074 "
                 "(Encuesta de Ocupación Hotelera).")


def tabla_muestra():
    filas = [[str(f["anyo"]) if f["grupo"] == "Todos" else "", f["grupo"],
              *(num(f[c], 0) for c in ("hogares", "efectivo", "con_ingresos", "efectivo_ingresos",
                                       "con_otra_vivienda"))] for _, f in RESULTADOS["muestra_efectiva"].iterrows()]
    return tabla("Muestra y tamaño efectivo por régimen de tenencia",
                 ["Año", "Régimen", "Hogares", "Efectivos", "Con ingresos", "Efectivos con ingresos",
                  "Con otra vivienda"], filas,
                 "Tamaño efectivo de Kish: el cuadrado de la suma de los pesos entre la suma de sus "
                 "cuadrados.")


def tabla_diccionario():
    filas = [[f["variable"], f["contenido"], f["uso"]] for _, f in RESULTADOS["diccionario"].iterrows()]
    return tabla("Variables de la encuesta y uso que se les da",
                 ["Variable", "Contenido", "Uso"], filas, "Nombres del diseño de registro del INE.")


# Lo que busca el documento cuando encuentra {{tabla:nombre}}
TABLAS_DEL_ARTICULO = {nombre.removeprefix("tabla_"): funcion for nombre, funcion in list(globals().items())
                       if nombre.startswith("tabla_")}
