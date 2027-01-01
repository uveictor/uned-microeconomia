"""Los gráficos del artículo. Cada función se llama como su imagen y como la marca del texto: {{figura:grafico_teoria:...}}.

Los colores están en ajustes.py. Las piezas que se repiten (un punto con su intervalo, la leyenda, la línea de
referencia) son de formato/graficas.py.
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from datos_publicos.zonas import TAMANOS

from ajustes import AMARILLO, ANYOS, ANYOS_ALQUILERES, COLOR, FIGURAS, GRIS, LETRA_FIGURAS, MORADO, PESO_OPINION, TABLAS, TONO
from formato import Graficas, eje_con_coma
from vivienda.articulo.cifras import RESULTADOS
from vivienda.calculos.estimar import mcp
from vivienda.calculos.municipios import VERSIONES, ZONA, leer_zonas, precios_de_zona
from vivienda.calculos.precios import cargar as cargar_con_precios
from vivienda.calculos.precios import controles, efectos
from vivienda.calculos.teoria import cuota_sin_imputar, elasticidad_imputada
from vivienda.comun import REGIMENES, cargar, cuantiles

NOMBRE = {"A": "A. Con todo el alquiler imputado", "B": "B. Sin el de la vivienda principal",
          "C": "C. Sin ningún alquiler imputado"}
G = Graficas(FIGURAS, LETRA_FIGURAS)
TINTA, SUAVE, REJILLA = G.tinta, G.suave, G.rejilla
EJE = {"monetario": "gasto monetario", "ingresos": "ingresos"}


def grafico_curvas_engel():
    """Medias por ventiles de gasto y curva cuadrática ajustada, sin controles."""
    df = cargar(2025)
    figura, ejes = G.nueva(3, alto=3, sharey=True)
    for eje, grupo in zip(ejes, REGIMENES):
        parte = df[df["grupo"] == grupo]
        w = parte["peso"].to_numpy()
        for definicion, letra in (("A", ""), ("B", "_b"), ("C", "_c")):
            if grupo == "Alquiler" and definicion != "A":
                continue   # las tres casi coinciden
            gasto = parte[f"gasto{letra}"].to_numpy()
            cuota = 100 * parte[f"vivienda{letra}"].to_numpy() / gasto
            z = np.log(gasto)
            tramo = np.searchsorted(cuantiles(z, w, np.arange(1, 20) / 20), z, side="left")
            peso = np.bincount(tramo, w)
            eje.scatter(np.exp(np.bincount(tramo, w * z) / peso), np.bincount(tramo, w * cuota) / peso,
                        s=14, color=COLOR[definicion], edgecolor="white", linewidth=0.5, zorder=3)
            x = np.column_stack([np.ones(len(z)), z, z ** 2])
            beta = mcp(x, cuota, w)
            eje_x = np.linspace(*cuantiles(z, w, [0.02, 0.98]), 80)
            eje.plot(np.exp(eje_x), beta[0] + beta[1] * eje_x + beta[2] * eje_x ** 2, lw=2,
                     color=COLOR[definicion], label=NOMBRE[definicion])
        eje.set(title=grupo, xscale="log", ylim=(0, 70), xlabel="Gasto anual (miles de €)")
        eje.set_xticks([10000, 20000, 40000, 80000], ["10", "20", "40", "80"])
        eje.minorticks_off()
        eje.set_xlim(5500, 110000)
    ejes[2].text(20000, 58, "A, B y C casi coinciden:\nse dibuja solo A", color=SUAVE, fontsize=8)
    ejes[0].set_ylabel("Cuota de vivienda (%)")
    G.leyenda(figura, 3, columnspacing=1.2)
    figura.tight_layout()
    G.guardar(figura, "grafico_curvas_engel")


def grafico_teoria():
    """Las proposiciones 1 y 2, dibujadas con las elasticidades estimadas para los propietarios."""
    figura, (izquierda, derecha) = G.nueva(2, alto=3.2)
    m = np.exp(np.linspace(np.log(8), np.log(80), 120))
    alfa, beta = 0.86, -0.15
    izquierda.plot(m, 100 * (alfa + beta * np.log(m)), color=COLOR["A"], lw=2)
    izquierda.plot(m, 100 * cuota_sin_imputar(alfa, beta, m, 0.12 * m), color=COLOR["C"], lw=2)
    izquierda.plot(m, 100 * cuota_sin_imputar(alfa, beta, m, 3.0), color=COLOR["B"], lw=2)
    izquierda.text(12, 54, "AIDS, con imputado", color=TINTA, fontsize=8)
    izquierda.text(29, 14, "Dotación\nproporcional", color=TINTA, fontsize=8, ha="right")
    izquierda.text(8.2, 25, "Dotación fija", color=TINTA, fontsize=8)
    izquierda.set(xscale="log", xlabel="Gasto de cada definición (miles de €)", ylabel="Cuota de vivienda (%)",
                  title="Proposición 2", ylim=(0, 65))
    izquierda.set_xticks([10, 20, 40, 80], ["10", "20", "40", "80"])
    izquierda.minorticks_off()
    t = RESULTADOS["tenencia"].query(
        "anyo == 2025 and eje == 'ingresos' and lugar == 'Agregada' and que == 'Propiedad sin hipoteca'")
    v = t.set_index("medida")["valor"]
    s = np.linspace(0, 1, 100)
    distancia = (1 - s) * v["eje_B"] + s * v["eje_imputado"] - v["eje_resto"]
    derecha.plot(100 * s, distancia, color=TINTA, lw=2)
    G.referencia(derecha, 0, horizontal=True)
    observado = v["peso_imputado"]
    for x, texto, color, dx, dy in ((v["umbral"], "Umbral", SUAVE, 2, 0.015),
                                    (observado, "Observado, con\nel imputado (A)", COLOR["A"], -3, -0.075),
                                    (0, "Sin el imputado (B)", COLOR["B"], 4, 0.004)):
        y = (1 - x) * v["eje_B"] + x * v["eje_imputado"] - v["eje_resto"]
        derecha.plot(100 * x, y, "o", color=color, ms=8, markeredgecolor="white", clip_on=False, zorder=4)
        derecha.text(100 * x + dx, y + dy, texto, fontsize=8, color=TINTA, ha="right" if dx < 0 else "left")
    derecha.text(99, 0.012, "de lujo", ha="right", fontsize=8, color=SUAVE)
    derecha.text(99, -0.024, "necesario", ha="right", fontsize=8, color=SUAVE)
    derecha.set(xlabel="Parte imputada del gasto en vivienda (%)", title="Proposición 1", xlim=(0, 100),
                ylabel="Ventaja sobre el resto del gasto")
    derecha.yaxis.set_major_formatter(eje_con_coma)
    figura.tight_layout()
    G.guardar(figura, "grafico_teoria")


def grafico_probabilidades():
    df = RESULTADOS["tenencia_curvas"].query("anyo == 2025 and medida == 'probabilidad'")
    figura, ejes = G.nueva(2, alto=3.1, sharey=True)
    for eje, recursos in zip(ejes, ("ingresos", "monetario")):
        for grupo in REGIMENES:
            linea = df[(df["eje"] == recursos) & (df["que"] == grupo)]
            G.linea(eje, 100 * linea["percentil"], linea, TONO[grupo], por=100, alfa=0.18)
        eje.set(title=f"Según los {EJE[recursos]}" if recursos == "ingresos" else f"Según el {EJE[recursos]}",
                xlabel="Percentil de recursos por unidad de consumo", ylim=(0, 65), xlim=(5, 95))
    ejes[0].set_ylabel("Probabilidad estimada (%)")
    G.leyenda(figura, 4, colores=TONO, columnspacing=1.2)
    figura.tight_layout()
    G.guardar(figura, "grafico_probabilidades")


def grafico_margenes():
    """Elasticidad a lo largo de los ingresos, y qué parte de su distancia a uno es composición."""
    df = RESULTADOS["tenencia_curvas"].query("anyo == 2025 and eje == 'ingresos'")
    figura, ejes = G.nueva(3, alto=3.1, sharey=True)
    titulos = ("Elasticidad gasto", "Aportación intensiva", "Aportación de la composición")
    for eje, medida, titulo in zip(ejes, ("elasticidad", "brecha_intensivo", "brecha_composicion"), titulos):
        for d in "ABC":
            linea = df[(df["que"] == d) & (df["medida"] == medida)]
            G.linea(eje, 100 * linea["percentil"], linea, COLOR[d], alfa=0.18)
        G.referencia(eje, 1 if medida == "elasticidad" else 0, horizontal=True)
        eje.set(title=titulo, xlabel="Percentil de ingresos", xlim=(5, 95))
        eje.yaxis.set_major_formatter(eje_con_coma)
    G.leyenda(figura, 3, colores={NOMBRE[d]: COLOR[d] for d in "ABC"}, columnspacing=1.2)
    figura.tight_layout()
    G.guardar(figura, "grafico_margenes")


def grafico_regimenes():
    df = RESULTADOS["tenencia"].query("eje == 'ingresos' and lugar == 'Agregada'")
    figura, ejes = G.nueva(2, alto=3.2, sharey=True)
    for eje, anyo in zip(ejes, ANYOS):
        for i, grupo in enumerate(["Todos", *REGIMENES[:3]]):
            for j, d in enumerate("ABC"):
                que, medida = (d, "elasticidad") if grupo == "Todos" else (grupo, f"elasticidad_{d}")
                f = df[(df["anyo"] == anyo) & (df["que"] == que) & (df["medida"] == medida)].iloc[0]
                y = -(i + (j - 1) * 0.22)
                G.punto(eje, f, y, COLOR[d], NOMBRE[d] if i == 0 else None)
        G.referencia(eje, 1)
        eje.set(title=str(anyo), xlim=(0.1, 1.5), xlabel="Elasticidad gasto")
        eje.xaxis.set_major_formatter(eje_con_coma)
        G.categorias(eje, ["Todos", *REGIMENES[:3]])
    G.leyenda(figura, 3, columnspacing=1.2)
    figura.tight_layout()
    G.guardar(figura, "grafico_regimenes")


def grafico_sistema():
    df = RESULTADOS["sistema"].query("anyo == 2025 and medida == 'elasticidad'")
    orden = df[df["definicion"] == "A"].sort_values("valor")["bien"].tolist()
    figura, eje = G.nueva(alto=4.1, ancho=7)
    for y, bien in enumerate(orden):
        fila = df[df["bien"] == bien].set_index("definicion")["valor"]
        eje.plot([fila.min(), fila.max()], [y, y], color=REJILLA, lw=2, zorder=1)
        for d, forma in zip("ABC", "osD"):
            eje.plot(fila[d], y, forma, color=COLOR[d], ms=6.5, markeredgecolor="white", zorder=3,
                     label=NOMBRE[d] if y == 0 else None)
    G.referencia(eje, 1)
    G.categorias(eje, orden, range(len(orden)))
    eje.set(xlabel="Elasticidad gasto", xlim=(0.35, 2.1))
    eje.xaxis.set_major_formatter(eje_con_coma)
    G.leyenda(figura, 3, 1.0, columnspacing=1.2)
    G.guardar(figura, "grafico_sistema")


def grafico_imputacion():
    """Proposición 5: a la izquierda, inquilinos; a la derecha, propietarios."""
    figura, (izquierda, derecha) = G.nueva(2, alto=3.3, gridspec_kw={"width_ratios": [1, 1.1]})
    df = RESULTADOS["imputacion_lambda"].query("anyo == 2025").set_index(["imputacion", "medida"])
    verdadera, cuota = df.xs("verdadera", level=1).iloc[0][["valor", "cuota"]]
    parte = np.linspace(0, 0.8, 100)
    izquierda.plot(parte, elasticidad_imputada(verdadera, cuota, parte), color=REJILLA, lw=2.5, zorder=1)
    izquierda.plot(0, verdadera, "o", color=TINTA, ms=7, markeredgecolor="white")
    izquierda.annotate("Alquiler que pagan", (0, verdadera), (8, 3), textcoords="offset points", fontsize=8)
    rotulos = {"Media de la zona": ("Media de la zona", (-6, -13), "right"),
               "Media de la zona y superficie": ("Zona y superficie", (8, -6), "left"),
               "Regresión hedónica": ("Hedónica", (6, 6), "left"),
               "Precio medio por m²": ("Precio por m²", (-7, -11), "right"),
               "Precio medio por m² y declarado": ("Precio por m² y declarado", (6, 5), "left")}
    for nombre, (texto, lugar, lado) in rotulos.items():
        punto = df.loc[(nombre, "lambda"), "valor"], df.loc[(nombre, "imputada"), "valor"]
        izquierda.plot(*punto, "o", color=COLOR["A"], ms=7, markeredgecolor="white")
        izquierda.annotate(texto, punto, lugar, textcoords="offset points", fontsize=8, ha=lado)
    izquierda.set(title="Inquilinos: cinco formas de imputar", xlabel="Covarianza perdida, λ", ylabel="Elasticidad medida",
                  xlim=(-0.04, 0.88), ylim=(0.1, 0.8))
    izquierda.xaxis.set_major_formatter(eje_con_coma)

    df = RESULTADOS["imputacion_valor"].set_index(["anyo", "grupo", "medida"])
    casos = [(g, a) for g in REGIMENES[:2] for a in ANYOS]
    for y, (grupo, anyo) in enumerate(casos):
        for medida, altura, color, nombre in (("ine", 0.13, COLOR["A"], "Alquiler imputado del INE"),
                                              ("valor_1.0", -0.13, AMARILLO, "Proporcional al valor declarado")):
            f = df.loc[(anyo, grupo, medida)]
            G.punto(derecha, f, altura - y, color, nombre if y == 0 else None)
    G.referencia(derecha, 1, ymin=0.09)
    G.categorias(derecha, [f"{g.replace('Propiedad ', '').capitalize()}, {a}" for g, a in casos])
    derecha.set(title="Propietarios: INE y valor declarado", xlabel="Elasticidad gasto", xlim=(0.55, 1.15), ylim=(-3.9, 0.5))
    derecha.xaxis.set_major_formatter(eje_con_coma)
    derecha.legend(loc="lower center", ncol=2, fontsize=7.5, bbox_to_anchor=(0.42, -0.02), columnspacing=1, handlelength=1)
    izquierda.yaxis.set_major_formatter(eje_con_coma)
    figura.tight_layout()
    G.guardar(figura, "grafico_imputacion")


def grafico_precios():
    """El precio relativo del alquiler y su efecto sobre los demás bienes (proposición 6)."""
    figura, (izquierda, derecha) = G.nueva(2, alto=3.3, gridspec_kw={"width_ratios": [1.1, 1]})
    p = pd.read_csv(TABLAS / "precios_comunidad.csv", dtype={"ccaa": str}).query("ccaa < '18'")
    relativo = p.assign(r=p["alquiler"] / p["resto"]).pivot(index="anyo", columns="comunidad", values="r")
    relativo = 100 * relativo / relativo.iloc[0]
    final = relativo.iloc[-1]
    izquierda.plot(relativo, color=GRIS, lw=1)
    for nombre, color in ((final.idxmax(), COLOR["A"]), (final.idxmin(), COLOR["B"])):
        izquierda.plot(relativo[nombre], color=color, lw=2)
        izquierda.annotate(nombre.replace("Rioja, La", "La Rioja"), (2025, final[nombre]), (4, -3),
                           textcoords="offset points", fontsize=8)
    izquierda.set(title="Alquiler respecto a otros bienes, 2006 = 100", xlim=(2006, 2025), xticks=range(2006, 2026, 6))
    izquierda.grid(axis="x", visible=False)

    d = RESULTADOS["precios_demas_bienes"].query("variante == 'Principal'").set_index(["medida", "bien"])
    nombres = {"energia": "Energía", "alimentos": "Alimentos", "transporte": "Transporte", "resto": "Resto"}
    for quien, altura, color in (("Inquilinos", 0.13, AMARILLO), ("Propietarios", -0.13, COLOR["A"])):
        for y, bien in enumerate(nombres):
            f = d.loc[(quien, bien)]
            G.punto(derecha, f, altura - y, color, quien if y == 0 else None)
    G.referencia(derecha, 0, ymin=0.12, zorder=1)
    G.categorias(derecha, nombres.values())
    derecha.set(title="Efecto del alquiler sobre los demás bienes", xlabel="Elasticidad, dado lo gastado en ellos",
                ylim=(-4.1, 0.5))
    derecha.xaxis.set_major_formatter(eje_con_coma)
    derecha.legend(loc="lower center", ncol=2, fontsize=8, bbox_to_anchor=(0.42, -0.02), columnspacing=1, handlelength=1)
    figura.tight_layout(w_pad=3)
    G.guardar(figura, "grafico_precios")


def grafico_municipios():
    """La elasticidad precio de los inquilinos, con el IPC y con los alquileres municipales."""
    figura, izquierda = G.nueva(alto=2.2, ancho=5.4)
    ipc = RESULTADOS["precios_elasticidades"].query("medida == 'hicks' and bien == 'alquiler'")
    zona = RESULTADOS["municipios_elasticidades"].query("medida == 'hicks_alquiler' and bien == 'alquiler'")
    casos = [("IPC de la\ncomunidad", ipc.set_index("variante").loc["Gasto instrumentado"], SUAVE),
             *((f"Alquiler municipal,\n{v.lower()}", f, COLOR["A"]) for v, f in zona.set_index("version").iterrows())]
    for y, (_, f, color) in enumerate(casos):
        G.punto(izquierda, f, -y, color)
    G.referencia(izquierda, 0, zorder=1)
    G.categorias(izquierda, [c[0] for c in casos])
    izquierda.set(xlabel="Elasticidad precio compensada", ylim=(-2.6, 0.5))
    izquierda.xaxis.set_major_formatter(eje_con_coma)
    figura.tight_layout()
    G.guardar(figura, "grafico_municipios")


def grafico_peso():
    """El peso de la opinión en el alquiler imputado se ve en las cifras redondas."""
    d = RESULTADOS["metodo_ine_peso"]
    figura, eje = G.nueva(alto=2.5, ancho=6.2)
    for anyo, color in ((2024, COLOR["A"]), (2025, COLOR["B"])):
        x = d[d["anyo"] == anyo]
        eje.plot(100 * x["peso"], 100 * x["redondas"], color=color, lw=2, label=str(anyo),
                 ls="-" if anyo == 2024 else (0, (4, 2)))
    eje.text(33, 62, "30 %: siete de cada diez propietarios resultan\nhaber contestado un múltiplo exacto de 50 €",
             fontsize=8.5, va="center")
    eje.set(xlabel="Peso que se supone a la opinión del hogar (%)", ylabel="Respuestas redondas (%)", ylim=(-2, 80), xlim=(5, 95))
    eje.legend(loc="upper right", ncol=2, fontsize=8.5)
    G.guardar(figura, "grafico_peso")


def grafico_medidas():
    """La elasticidad de los propietarios, medida de cinco maneras."""
    oficial, zona, valor = (RESULTADOS[n].set_index(["anyo", "grupo", "medida"])
                            for n in ("imputacion_oficial", "propietarios", "imputacion_valor"))
    medidas = ((oficial, "ine_todos", COLOR["A"], "Dato del INE"), (oficial, "opinion", SUAVE, "Opinión del hogar"),
               (oficial, "corregida", COLOR["C"], "INE corregido"),
               (zona, "corregida", MORADO, "Alquiler de la zona, corregido"),
               (valor, "valor_1.0", AMARILLO, "Valor declarado"))
    figura, ejes = G.nueva(2, alto=3, sharex=True, sharey=True)
    for eje, g in zip(ejes, REGIMENES[:2]):
        for k, (datos, medida, color, nombre) in enumerate(medidas):
            for j, anyo in enumerate(ANYOS):
                f, y = datos.loc[(anyo, g, medida)], -k + 0.16 - 0.32 * j
                G.punto(eje, f, y, color, hueco=anyo == 2024, markeredgecolor=color, ms=6, mew=1.6)
        G.referencia(eje, 1, zorder=1)
        eje.set(title=g, xlabel="Elasticidad gasto", ylim=(-4.6, 0.6))
        G.categorias(eje, [m[3] for m in medidas])
        eje.xaxis.set_major_formatter(eje_con_coma)
    puntos = [plt.Line2D([], [], marker="o", ls="", color=SUAVE, markerfacecolor=c, ms=6, mew=1.6) for c in ("white", SUAVE)]
    figura.legend(puntos, ["2024", "2025"], loc="upper center", ncol=2, bbox_to_anchor=(0.6, 1.05), fontsize=8.5)
    figura.tight_layout(w_pad=1.5)
    G.guardar(figura, "grafico_medidas")


def grafico_quintiles():
    """Euros al año que el dato oficial pone de más o de menos, por quintil de ingresos."""
    d = RESULTADOS["imputacion_oficial"].query("anyo == 2025").set_index(["grupo", "medida"])["valor"]
    casos = (("Alquiler", "Inquilinos: se puede comprobar", (("euros_reales", COLOR["A"], "Diferencia real"),
                                                             ("euros", COLOR["C"], "La que predice la corrección"))),
             (REGIMENES[0], "Propietarios sin hipoteca", (("euros_opinion", SUAVE, "Según la opinión del hogar"),
                                                          ("euros", COLOR["C"], None))),
             (REGIMENES[1], "Propietarios con hipoteca", (("euros_opinion", SUAVE, None), ("euros", COLOR["C"], None))))
    figura, ejes = G.nueva(3, alto=2.7, sharey=True)
    for eje, (g, titulo, series) in zip(ejes, casos):
        for j, (medida, color, nombre) in enumerate(series):
            eje.bar(np.arange(1, 6) + 0.4 * j - 0.2, [d[(g, f"{medida}_{k}")] for k in range(1, 6)], 0.37,
                    color=color, label=nombre)
        eje.axhline(0, color=SUAVE, lw=1)
        eje.set(title=titulo, xticks=range(1, 6), xlabel="Quintil de ingresos")
        eje.grid(axis="x", visible=False)
    ejes[0].set_ylabel("Falta (+) o sobra (−), €/año")
    ejes[0].yaxis.set_major_formatter(lambda v, _: f"{v:.0f}".replace("-", "−"))
    G.leyenda(figura, 3, 1.09, x=0.52)
    figura.tight_layout()
    G.guardar(figura, "grafico_quintiles")


def grafico_niveles():
    """La elasticidad de los propietarios según lo que pese su opinión en el alquiler imputado."""
    d = RESULTADOS["niveles"].query("anyo == 2025")
    figura, ejes = G.nueva(2, alto=3, sharex=True, sharey=True)
    for eje, g in zip(ejes, REGIMENES[:2]):
        for medida, color, nombre in (("corregida", COLOR["C"], "Corregida"), ("peso", COLOR["A"], "Sin corregir")):
            f = d[(d["grupo"] == g) & (d["medida"] == medida)]
            G.linea(eje, f["nivel"], f, color, nombre)
        G.referencia(eje, 1, horizontal=True, zorder=1)
        eje.axvline(100 * PESO_OPINION, color=SUAVE, lw=1, zorder=1)
        eje.text(32, 0.53, "30 %: el deducido", fontsize=8)
        eje.set(title=g, xlabel="Peso de la opinión del hogar (%)", ylim=(0.5, 1.35), xlim=(0, 100))
        eje.yaxis.set_major_formatter(eje_con_coma)
    ejes[0].set_ylabel("Elasticidad gasto")
    G.leyenda(figura, 2, 1.06, x=0.53)
    figura.tight_layout(w_pad=1.5)
    G.guardar(figura, "grafico_niveles")


def grafico_encuestas():
    """El dato del INE frente a lo que pagan los inquilinos y a lo que opinan los propietarios, año a año."""
    d = RESULTADOS["otras_encuestas"]
    d = d[d["periodo"].str.len() == 4].assign(anyo=lambda x: x["periodo"].astype(int))
    figura, ejes = G.nueva(3, alto=2.9, sharex=True, sharey=True)
    for eje, g, mejor in zip(ejes, ("Alquiler", *REGIMENES[:2]), ("verdadera", "opinion", "opinion")):
        eje.axvspan(2015.5, 2023.5, color="#eceff2", lw=0, zorder=0)
        for medida, color, nombre in ((mejor, COLOR["C"], "Lo que pagan o lo que opinan"), ("ine", COLOR["A"], "Método del INE")):
            f = d[(d["grupo"] == g) & (d["medida"] == medida)].set_index("anyo").reindex(range(2007, 2026))
            G.linea(eje, f.index, f, color, nombre, marker="o", ms=3)
        G.referencia(eje, 1, horizontal=True, zorder=1)
        eje.set(title="Inquilinos" if g == "Alquiler" else g, xticks=(2008, 2016, 2024), ylim=(0.2, 1.1))
        eje.yaxis.set_major_formatter(eje_con_coma)
    ejes[1].text(2019.5, 0.25, "sin opinión", ha="center", fontsize=8)
    ejes[0].set_ylabel("Elasticidad gasto")
    G.leyenda(figura, 2, 1.07, x=0.53)
    figura.tight_layout(w_pad=1)
    G.guardar(figura, "grafico_encuestas")


def grafico_ejemplo():
    """Dos hogares que viven igual, según se cuente o no la casa propia. Cifras inventadas."""
    figura, ejes = G.nueva(2, alto=2.5, sharey=True)
    for eje, titulo, casa in zip(ejes, ("Lo que pagan", "Lo que consumen"), (0, 800)):
        for y, vivienda in ((1, 800), (0, casa)):
            eje.barh(y, 1600, color="#c9d3dd", height=0.5, label="Resto de su consumo" if y else None)
            eje.barh(y, vivienda, left=1610, color=COLOR["A"], height=0.5, label="Vivienda" if y else None)
            eje.text(1600 + vivienda + 50, y, f"Vivienda: {100 * vivienda / (1600 + vivienda):.0f} %", va="center", fontsize=8.5)
        eje.set(title=titulo, xlim=(0, 3300), xlabel="Euros al mes")
        eje.set_yticks([1, 0], ["Iván, inquilino", "Ana, propietaria"])
        eje.grid(axis="y", visible=False)
    G.leyenda(figura, 2, 1.1)
    figura.tight_layout()
    G.guardar(figura, "grafico_ejemplo")


def grafico_mecanismos():
    """Con datos inventados: por qué la composición y la imputación por medias cambian la elasticidad."""
    figura, (izquierda, derecha) = G.nueva(2, alto=3.2)
    x = np.linspace(0, 1, 50)
    duenos, inquilinos = 15.0, 35.0
    izquierda.axhline(inquilinos, color=TONO["Alquiler"], lw=2)
    izquierda.axhline(duenos, color=TONO["Propiedad sin hipoteca"], lw=2)
    izquierda.plot(x, inquilinos - (0.5 + 0.3 * x) * (inquilinos - duenos), color=TINTA, lw=2.5)
    izquierda.text(0.02, 36, "Inquilinos: 35 %, siempre", fontsize=8)
    izquierda.text(0.02, 11.8, "Propietarios sin imputar: 15 %, siempre", fontsize=8)
    izquierda.text(0.45, 23.5, "Media: de 25 % a 19 %", fontsize=8)
    izquierda.set(title="Composición: nadie cambia y la media baja", ylim=(0, 45), xlim=(0, 1), ylabel="Cuota de vivienda (%)")
    izquierda.set_xticks([0.08, 0.92], ["Ingresos bajos\n50 % propietarios", "Ingresos altos\n80 % propietarios"])
    izquierda.grid(axis="x", visible=False)

    ingresos, alquiler = np.array([1500, 2000, 2500, 3000]), np.array([600, 700, 800, 900])
    derecha.plot(ingresos, alquiler, color=COLOR["A"], lw=2, marker="o", ms=7, markeredgecolor="white")
    derecha.plot(ingresos, np.full(4, alquiler.mean()), color=COLOR["B"], lw=2, marker="o", ms=7, markeredgecolor="white")
    derecha.text(2850, 815, "Alquiler\nque pagan", fontsize=8)
    derecha.text(1480, 772, "Media que se imputa", fontsize=8)
    derecha.set(title="Imputación: la media borra la relación", ylim=(500, 1000), xlim=(1400, 3200),
                xlabel="Ingresos del hogar (€ al mes)", ylabel="Alquiler (€ al mes)")
    figura.tight_layout(w_pad=2.5)
    G.guardar(figura, "grafico_mecanismos")


def grafico_zonas():
    """El alquiler por metro de cada comunidad y tamaño de municipio, en 2024."""
    z = leer_zonas(ANYOS_ALQUILERES[1], ANYOS_ALQUILERES[1]).reset_index()
    ancha = z.pivot(index="Comunidad", columns="municipio", values="valor")
    ancha = ancha.loc[ancha.mean(axis=1).sort_values().index]
    tonos = dict(zip("54321", ("#b7d3f6", "#86b6ef", "#4a90e2", "#1c5cab", "#0d366b")))
    figura, eje = G.nueva(alto=4.6, ancho=7)
    for y, (_, f) in enumerate(ancha.iterrows()):
        eje.plot([f.min(), f.max()], [y, y], color=REJILLA, lw=2, zorder=1)
        for t, color in tonos.items():
            eje.plot(f[t], y, "o", color=color, ms=7, markeredgecolor="white", zorder=3,
                     label=TAMANOS[t][0].replace(" habitantes", "").replace(".", "\u00a0") if y == 0 else None)
    G.categorias(eje, [CORTO.get(c, c) for c in ancha.index], range(len(ancha)))
    eje.set(xlabel="Alquiler mediano, euros al mes por metro cuadrado", xlim=(0, None))
    G.leyenda(figura, 5, 0.97, fontsize=8, title="Habitantes del municipio", title_fontsize=8, columnspacing=1, handletextpad=0.2)
    G.guardar(figura, "grafico_zonas")


CORTO = {"Madrid, Comunidad de": "Madrid", "Navarra, Comunidad Foral de": "Navarra", "Murcia, Región de": "Murcia",
         "Asturias, Principado de": "Asturias", "Balears, Illes": "Baleares", "Comunitat Valenciana": "C. Valenciana",
         "Rioja, La": "La Rioja", "Castilla - La Mancha": "Castilla-La Mancha"}


def grafico_metros():
    """Metros y alquiler por metro del inquilino, según el alquiler de su zona, a igualdad de lo demás.

    Las dos variables se limpian de los controles, los efectos fijos y el gasto previsto por los ingresos. La
    pendiente de la recta es, así, la elasticidad de la tabla de precio y cantidad.
    """
    df, precio = cargar_con_precios(), precios_de_zona(leer_zonas(*ANYOS_ALQUILERES), "Entre zonas")["alquiler"]
    df = df[(df["grupo"] == "Alquiler") & (df["principal"] > 0) & df["ingreso_intervalo"].notna() & df["superficie"].notna()]
    celdas = pd.MultiIndex.from_frame(df[ZONA])
    df, celdas = df[celdas.isin(precio.index)], celdas[celdas.isin(precio.index)]
    unicas = celdas.unique()
    fijos = efectos(unicas, VERSIONES["Entre zonas"])[unicas.get_indexer(celdas)]
    w, p = df["peso"].to_numpy(float), precio.loc[celdas].to_numpy()
    ln = {c: np.log(df[c].to_numpy(float)) for c in ("superficie", "principal", "gasto", "ingreso_intervalo", "uc")}
    z = np.column_stack([controles(df), fijos])

    def limpio(y, x):
        return y - x @ np.linalg.pinv((x * w[:, None]).T @ x, rcond=1e-11) @ (x.T @ (w * y))

    x = np.column_stack([z, p, ln["ingreso_intervalo"] - ln["uc"]])
    gasto = ln["gasto"] - ln["uc"]
    z = np.column_stack([z, gasto - limpio(gasto, x)])
    p = limpio(p, z)
    tramo = np.searchsorted(cuantiles(p, w, np.arange(1, 15) / 15), p, side="left")
    peso = np.bincount(tramo, w)
    figura, ejes = G.nueva(2, alto=3.1, sharex=True, sharey=True)
    por_metro = ln["principal"] - np.log(12) - ln["superficie"]
    for eje, y, titulo, color in ((ejes[0], por_metro, "Alquiler por metro que paga", COLOR["B"]),
                                  (ejes[1], ln["superficie"], "Metros de su vivienda", COLOR["A"])):
        y = limpio(y, z)
        pendiente = np.average(p * y, weights=w) / np.average(p * p, weights=w)
        eje.scatter(100 * np.bincount(tramo, w * p) / peso, 100 * np.bincount(tramo, w * y) / peso, s=30, color=color,
                    edgecolor="white", linewidth=0.6, zorder=3)
        recta = 100 * np.array([p.min(), p.max()]).clip(-0.22, 0.22)
        eje.plot(recta, pendiente * recta, color=color, lw=2)
        eje.set(title=titulo, xlabel="Alquiler de su zona (% sobre lo esperado)")
        eje.text(0.96, 0.06 if pendiente > 0 else 0.9, f"Elasticidad: {pendiente:.2f}".replace(".", ",").replace("-", "−"),
                 transform=eje.transAxes, ha="right", fontsize=8.5)
        eje.xaxis.set_major_formatter(eje_con_coma)
        eje.yaxis.set_major_formatter(eje_con_coma)
    ejes[0].set_ylabel("% sobre lo esperado")
    figura.tight_layout()
    G.guardar(figura, "grafico_metros")


def grafico_renta():
    d = RESULTADOS["efecto_renta"].query("anyo == 2025").set_index(["grupo", "medida"])
    figura, eje = G.nueva(alto=2.5, ancho=6.6)
    casos = (("sin_dotacion", 0.19, GRIS, "Si pagara toda su vivienda"),
             ("con_dotacion", -0.19, COLOR["A"], "Contando la que posee"))
    for y, g in enumerate(reversed(REGIMENES[:3])):
        for medida, altura, color, nombre in casos:
            f = -10 * d.loc[(g, medida)]["valor"]
            eje.barh(y + altura, f, height=0.34, color=color, label=nombre if y == 0 else None)
            eje.text(f + 0.04, y + altura, f"{f:.1f} %".replace(".", ","), va="center", fontsize=8.5)
    eje.set_yticks(range(3), list(reversed(REGIMENES[:3])))
    eje.set(xlabel="Vivienda que se deja de consumir si el alquiler sube un 10 % (%)", xlim=(0, 2.8))
    eje.xaxis.set_major_formatter(eje_con_coma)
    eje.grid(axis="y", visible=False)
    G.leyenda(figura, 2, 1.06, x=0.55)
    G.guardar(figura, "grafico_renta")


# Lo que dibuja `python trabajo.py graficos`
GRAFICOS = {nombre: funcion for nombre, funcion in list(globals().items()) if nombre.startswith("grafico_")}


def main():
    RESULTADOS.olvidar()    # por si se acaban de calcular otra vez
    for dibujar in GRAFICOS.values():
        dibujar()
