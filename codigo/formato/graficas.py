"""Gráficas con el mismo aspecto. Son de matplotlib: lo que esta clase no haga se añade como siempre."""
import matplotlib.pyplot as plt

DISCONTINUA = (0, (4, 3))


class Graficas:
    """Una por trabajo: guarda la carpeta, la letra y los colores de todas sus figuras."""

    def __init__(self, carpeta, letra="Liberation Sans", ancho=7.4, tinta="#191919", suave="#666666", rejilla="#e4e4e4"):
        self.carpeta, self.ancho = carpeta, ancho
        self.tinta, self.suave, self.rejilla = tinta, suave, rejilla
        plt.rcParams.update({
            "font.family": [letra, "Arial", "DejaVu Sans"], "font.size": 9, "text.color": tinta, "axes.labelcolor": suave,
            "xtick.color": suave, "ytick.color": suave, "axes.edgecolor": rejilla, "axes.grid": True,
            "grid.color": rejilla, "grid.linewidth": 0.6, "axes.axisbelow": True, "axes.spines.top": False,
            "axes.spines.right": False, "axes.titlesize": 9.5, "axes.titlelocation": "left",
            "legend.frameon": False, "xtick.major.size": 0, "ytick.major.size": 0})

    def nueva(self, columnas=1, alto=3, ancho=None, **opciones):
        """La figura y sus ejes, en una fila. Las opciones son las de plt.subplots."""
        return plt.subplots(1, columnas, figsize=(ancho or self.ancho, alto), **opciones)

    def punto(self, eje, resultado, y, color, nombre=None, hueco=False, **opciones):
        """Una estimación con su intervalo, en horizontal. Hueco sirve para distinguir dos años del mismo color."""
        eje.plot([resultado["desde"], resultado["hasta"]], [y, y], color=color, lw=2)
        aspecto = {"ms": 7, "markeredgecolor": "white"} | opciones
        eje.plot(resultado["valor"], y, "o", color="white" if hueco else color, label=nombre, **aspecto)

    def linea(self, eje, x, resultados, color, nombre=None, por=1, alfa=0.15, **opciones):
        """Una línea con la banda de su intervalo."""
        eje.fill_between(x, por * resultados["desde"], por * resultados["hasta"], color=color, alpha=alfa, lw=0)
        eje.plot(x, por * resultados["valor"], color=color, lw=2, label=nombre, **opciones)

    def referencia(self, eje, valor, horizontal=False, **opciones):
        """Una línea discontinua en el valor con el que se compara."""
        (eje.axhline if horizontal else eje.axvline)(valor, color=self.suave, lw=1, ls=DISCONTINUA, **opciones)

    def categorias(self, eje, nombres, posiciones=None):
        """Nombres en el eje vertical, de arriba abajo (0, −1, −2...), sin rejilla ni línea que los separe."""
        nombres = list(nombres)
        eje.set_yticks([-i for i in range(len(nombres))] if posiciones is None else posiciones, nombres)
        eje.grid(axis="y", visible=False)
        eje.spines["left"].set_visible(False)

    def leyenda(self, figura, columnas, alto=1.08, x=0.5, colores=None, **opciones):
        """Encima de la figura. Sale de los nombres de todos los ejes, sin repetir, o de colores = {nombre: color}."""
        if colores:
            cosas = [plt.Line2D([], [], color=c, lw=2) for c in colores.values()], list(colores)
        else:
            nombres = {}
            for eje in figura.axes:
                for muestra, nombre in zip(*eje.get_legend_handles_labels()):
                    nombres.setdefault(nombre, muestra)
            cosas = list(nombres.values()), list(nombres)
        figura.legend(*cosas, loc="upper center", ncol=columnas, bbox_to_anchor=(x, alto), **({"fontsize": 8.5} | opciones))

    def guardar(self, figura, nombre):
        self.carpeta.mkdir(parents=True, exist_ok=True)
        figura.savefig(self.carpeta / f"{nombre}.png", dpi=220, facecolor="white", bbox_inches="tight")
        plt.close(figura)
