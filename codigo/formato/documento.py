"""De un texto en Markdown a Word y PDF, con las tablas, las figuras y las cifras puestas por el código.

En el texto se escriben marcas entre llaves dobles:

- {{tabla:nombre}} pone la tabla de ese nombre.
- {{figura:nombre:título:nota}} pone la imagen nombre.png con su título y su nota.
- {{rotulo:nombre:título}} numera una tabla escrita a mano, que va justo debajo.
- {{ref:nombre}} escribe «Tabla 3» o «Figura 2». Desde el primer «# Anexo», la numeración es A1, A2...
- Cualquier otra marca es una cifra: la contesta la función que se dé en «cifra».

Usa pandoc, que se instala con requirements.txt. El PDF se compone con Typst, porque LibreOffice estropea las fórmulas.
"""
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

import pandas as pd
import pypandoc
import typst

from formato import word

PANDOC = pypandoc.get_pandoc_path()
PLANTILLAS = Path(__file__).resolve().parent / "plantillas"
LECTURA = "markdown-fancy_lists"    # «(i)» al empezar un párrafo no es una lista


@dataclass
class Tabla:
    """Lo que hay que saber de una tabla. Las filas son listas de textos ya escritos."""
    titulo: str
    cabecera: list
    filas: list
    nota: str = ""
    izquierda: tuple = ()    # columnas de texto, que no van a la derecha como los números; la primera nunca va

    def markdown(self):
        lados = [":--"] + [":--" if c in self.izquierda else "--:" for c in self.cabecera[1:]]
        return "\n".join("| " + " | ".join(f) + " |" for f in (self.cabecera, lados, *self.filas))

    def datos(self):
        """La misma tabla en un DataFrame, para seguir trabajando con ella."""
        return pd.DataFrame(self.filas, columns=self.cabecera)

    def _repr_html_(self):
        """Para que un cuaderno la enseñe con su título y su nota al escribir su nombre."""
        nota = f"\n\n*Nota.* {self.nota}" if self.nota else ""
        texto = f"**{self.titulo}**\n\n{self.markdown()}{nota}"
        return subprocess.run([PANDOC, "-f", LECTURA, "-t", "html", "--mathml"], input=texto,
                              capture_output=True, text=True, check=True).stdout


class Documento:
    """Un trabajo escrito en una carpeta con sus .md y su references.bib.

    figuras es la carpeta de las imágenes; tablas, un diccionario {nombre: función que devuelve una Tabla};
    cifra, una función que recibe lo que hay dentro de una marca y devuelve el texto que la sustituye.
    """

    def __init__(self, carpeta, figuras, tablas=None, cifra=None, letra="Times New Roman"):
        self.carpeta, self.figuras, self.letra = Path(carpeta).resolve(), Path(figuras).resolve(), letra
        self.tablas, self.cifra = tablas or {}, cifra
        self.numeros = {}    # nombre de la tabla o figura: su número en el documento

    # --- las marcas ---

    def numerar(self, texto):
        """Por orden de aparición. Las de los anexos llevan una A delante."""
        self.numeros.clear()
        cuenta, anexo = {"Tabla": 0, "Figura": 0}, ""
        for m in re.finditer(r"^# Anexo|\{\{(tabla|rotulo|figura):(\w+)", texto, re.M):
            if not m[1]:
                if not anexo:
                    cuenta, anexo = {"Tabla": 0, "Figura": 0}, "A"
                continue
            clase = "Figura" if m[1] == "figura" else "Tabla"
            cuenta[clase] += 1
            self.numeros[m[2]] = f"{clase} {anexo}{cuenta[clase]}"

    def rotulo(self, nombre, titulo):
        return (f'::: {{custom-style="Rótulo"}}\n{self.numeros[nombre]}\n:::\n\n'
                f'::: {{custom-style="Título de tabla"}}\n{titulo}\n:::\n\n')

    @staticmethod
    def nota(texto):
        return f'\n\n::: {{custom-style="Nota"}}\n*Nota.* {texto}\n:::\n'

    def tabla(self, nombre):
        t = self.tablas[nombre]()
        return self.rotulo(nombre, t.titulo) + t.markdown() + (self.nota(t.nota) if t.nota else "\n")

    def figura(self, nombre, titulo, nota):
        return self.rotulo(nombre, titulo) + f"![]({self.figuras / nombre}.png){{width=16cm}}\\ " + self.nota(nota)

    def marcas(self, texto):
        """Las referencias a tablas y figuras, y las cifras."""
        texto = re.sub(r"\{\{ref:(\w+)\}\}", lambda m: self.numeros[m[1]].replace(" ", "\u00a0"), texto)
        texto = re.sub(r"\{\{(.+?)\}\}", lambda m: self.cifra(m[1]), texto)
        return texto.replace(" %", "\u00a0%")

    def rellenar(self, texto):
        self.numerar(texto)
        texto = re.sub(r"\{\{rotulo:(\w+):(.+?)\}\}", lambda m: self.rotulo(m[1], m[2]), texto)
        texto = re.sub(r"\{\{tabla:(\w+)\}\}", lambda m: self.tabla(m[1]), texto)
        texto = re.sub(r"\{\{figura:(.+?)\}\}", lambda m: self.figura(*m[1].split(":", 2)), texto)
        return self.marcas(texto)

    # --- las salidas ---

    def pandoc(self, *opciones, **mas):
        # Las citas van delante: el filtro de los estilos necesita la bibliografía ya escrita
        citas = ["--citeproc", "--csl", PLANTILLAS / "apa.csl", "--bibliography", self.carpeta / "references.bib"]
        return subprocess.run([PANDOC, "-f", LECTURA, *citas, *opciones], check=True, text=True, **mas)

    def convertir(self, nombre, apaisado=False):
        """nombre.md pasa a nombre.docx y nombre.pdf, en la misma carpeta."""
        borrador, base = self.carpeta / f".{nombre}.md", self.carpeta / ".plantilla.docx"
        salida = self.carpeta / f"{nombre}.docx"
        borrador.write_text(self.rellenar((self.carpeta / f"{nombre}.md").read_text(encoding="utf-8")), encoding="utf-8")
        word.plantilla(base, self.letra)
        self.pandoc(borrador, "-o", salida, "--reference-doc", base)
        word.dar_formato(salida, apaisado)
        self._pdf(nombre, borrador, apaisado)
        borrador.unlink()
        base.unlink()
        print(salida)

    def _pdf(self, nombre, borrador, apaisado):
        """El mismo texto, compuesto con Typst."""
        titulos = dict(re.findall(r'^(title|subtitle): "(.+)"$', borrador.read_text(encoding="utf-8"), re.M))
        cuerpo = self.pandoc(borrador, "-t", "typst", "--wrap=none", "--lua-filter", PLANTILLAS / "estilos.lua",
                             capture_output=True).stdout
        # Lo que Pandoc 3.1 escribe y Typst ya no entiende, o compone mal
        for viejo, nuevo in (
                (r"#scale\(x: \d+%, y: \d+%\)\[(\w+\.[lr])\]", r"\1"),
                (r"bracket\.l (.+?) bracket\.r", r"lr([\1])"), (r"paren\.l (.+?) paren\.r", r"lr((\1))"),
                (r"#h\(-1em\) ", ""), (r"(#image\(.+?\))~", r"\1"), (r"(\w+)\^\(‾\)", r"overline(\1)"),
                (r"(#(?:emph|strong)\[[^\]]*\]);", r"\1;;"),    # Typst se come el primer punto y coma
                (r"(#(?:emph|strong)\[[^\]]*\])\(", r"\1;(")):
            cuerpo = re.sub(viejo, nuevo, cuerpo)
        texto = (PLANTILLAS / "documento.typ").read_text(encoding="utf-8")
        for clave, valor in (("titulo", titulos["title"]), ("subtitulo", titulos["subtitle"]),
                             ("apaisado", str(apaisado).lower()), ("letra_tabla", "8.5pt"), ("body", cuerpo)):
            texto = texto.replace(f"${clave}$", valor)
        fuente = self.carpeta / f".{nombre}.typ"
        fuente.write_text(texto, encoding="utf-8")
        typst.compile(fuente, output=self.carpeta / f"{nombre}.pdf", root="/")
        fuente.unlink()

    def html(self, texto):
        """Un trozo ya relleno, para enseñarlo en un cuaderno."""
        return self.pandoc("-t", "html", "--mathml", "-M", "suppress-bibliography=true",
                           input=texto, capture_output=True).stdout
