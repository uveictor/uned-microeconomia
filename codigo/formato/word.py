"""El aspecto del Word: estilos APA, tablas sin líneas verticales y número de página."""
import subprocess

import pypandoc
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.paragraph import Paragraph


def estilo(doc, letra, nombre, tamano=12, negrita=None, cursiva=None, antes=0, despues=0, linea=1.5, **parrafo):
    e = next((s for s in doc.styles if s.name == nombre), None) or doc.styles.add_style(nombre, 1)
    e.font.name, e.font.size, e.font.color.rgb = letra, Pt(tamano), RGBColor(0, 0, 0)
    fuentes = e.element.get_or_add_rPr().get_or_add_rFonts()
    for atributo in list(fuentes.attrib):
        if "Theme" in atributo:
            del fuentes.attrib[atributo]
    for atributo in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fuentes.set(qn(atributo), letra)
    e.font.bold, e.font.italic = negrita, cursiva
    f = e.paragraph_format
    f.space_before, f.space_after, f.line_spacing = Pt(antes), Pt(despues), linea
    for clave, valor in parrafo.items():
        setattr(f, clave, valor)


def plantilla(ruta, letra):
    """El .docx del que pandoc copia los estilos."""
    ruta.write_bytes(subprocess.run([pypandoc.get_pandoc_path(), "--print-default-data-file", "reference.docx"],
                                    capture_output=True, check=True).stdout)
    doc = Document(ruta)
    izquierda, centro = WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER
    estilo(doc, letra, "Normal")
    estilo(doc, letra, "Body Text", despues=8, alignment=izquierda)
    estilo(doc, letra, "First Paragraph", despues=8, alignment=izquierda)
    estilo(doc, letra, "Compact", linea=1.15, despues=4)
    estilo(doc, letra, "Title", 20, True, antes=170, despues=12, linea=1.15, alignment=centro)
    estilo(doc, letra, "Subtitle", 14, despues=48, linea=1.15, alignment=centro)
    estilo(doc, letra, "Portada", linea=1.5, alignment=centro)
    estilo(doc, letra, "Heading 1", 15, True, antes=22, despues=8, linea=1.15, keep_with_next=True)
    estilo(doc, letra, "Heading 2", 13, True, antes=16, despues=6, linea=1.15, keep_with_next=True)
    estilo(doc, letra, "Heading 3", 12, True, True, antes=12, despues=4, linea=1.15, keep_with_next=True)
    estilo(doc, letra, "Rótulo", 11, True, antes=14, linea=1.15, keep_with_next=True)
    estilo(doc, letra, "Título de tabla", 11, cursiva=True, despues=6, linea=1.15, keep_with_next=True)
    estilo(doc, letra, "Nota", 9.5, antes=4, despues=16, linea=1.15)
    estilo(doc, letra, "Tabla", 8.5, antes=2, despues=2, linea=1)
    estilo(doc, letra, "Bibliography", despues=6, linea=1.0, left_indent=Cm(1.27), first_line_indent=Cm(-1.27))
    seccion = doc.sections[0]
    seccion.page_width, seccion.page_height = Cm(21), Cm(29.7)
    seccion.left_margin = seccion.right_margin = seccion.top_margin = seccion.bottom_margin = Cm(2.5)
    seccion.header_distance = seccion.footer_distance = Cm(1.25)
    seccion.gutter = 0
    doc.save(ruta)


def borde(elemento, contenedor, lados):
    """Líneas horizontales, sin verticales, como pide APA."""
    caja = OxmlElement(contenedor)
    for lado, grosor in lados.items():
        linea = OxmlElement(f"w:{lado}")
        for clave, valor in (("val", "single" if grosor else "nil"), ("sz", str(grosor)), ("space", "0"),
                             ("color", "000000")):
            linea.set(qn(f"w:{clave}"), valor)
        caja.append(linea)
    elemento.append(caja)


def anchos(tabla, total, limite):
    """Ancho de cada columna, en puntos: que quepa la palabra más larga y, si se puede, todo el texto."""
    minimos, deseados = [], []
    for columna in range(len(tabla.columns)):
        textos = [f.cells[columna].text for f in tabla.rows]
        palabra = max(len(p) for t in textos for p in t.split(" "))
        minimos.append(palabra * 4.4 + 17)
        deseados.append(max(minimos[-1], min(max(map(len, textos)), limite) * 4.4 + 13))
    sobra = total - sum(deseados)
    if sobra >= 0:
        return [d + sobra / len(deseados) for d in deseados]
    margen = sum(deseados) - sum(minimos)
    return [d + sobra * (d - m) / margen for d, m in zip(deseados, minimos)]


def dar_formato(ruta, apaisado=False):
    doc = Document(ruta)
    seccion = doc.sections[0]
    if apaisado:
        seccion.orientation, seccion.page_width, seccion.page_height = 1, Cm(29.7), Cm(21)
    total = (seccion.page_width - seccion.left_margin - seccion.right_margin) / 12700   # puntos
    for tabla in doc.tables:
        tabla.alignment, tabla.autofit = WD_TABLE_ALIGNMENT.CENTER, False
        propiedades = tabla._tbl.tblPr
        for viejo in propiedades.findall(qn("w:tblW")) + propiedades.findall(qn("w:tblLayout")):
            propiedades.remove(viejo)
        ancho = OxmlElement("w:tblW")
        ancho.set(qn("w:w"), str(int(total * 20)))
        ancho.set(qn("w:type"), "dxa")
        propiedades.insert(1, ancho)
        medidas = anchos(tabla, total, 60 if apaisado else 34)
        for rejilla, medida in zip(tabla._tbl.tblGrid.findall(qn("w:gridCol")), medidas):
            rejilla.set(qn("w:w"), str(int(medida * 20)))
        for i, f in enumerate(tabla.rows):
            sin_partir = OxmlElement("w:cantSplit")
            f._tr.get_or_add_trPr().append(sin_partir)
            for celda, medida in zip(f.cells, medidas):
                celda.width = Pt(medida)
                lados = {"top": 8, "bottom": 4} if i == 0 else {"bottom": 8} if i == len(tabla.rows) - 1 else {}
                if lados:
                    for viejo in celda._tc.get_or_add_tcPr().findall(qn("w:tcBorders")):
                        celda._tc.tcPr.remove(viejo)
                    borde(celda._tc.tcPr, "w:tcBorders", lados)
                for parrafo in celda.paragraphs:
                    parrafo.style = doc.styles["Tabla"]
                    if not apaisado:
                        parrafo.paragraph_format.keep_with_next = True   # la tabla no se parte ni se separa de su nota
                    for trozo in parrafo.runs:
                        trozo.font.bold = True if i == 0 else trozo.font.bold

    # Pandoc pone el estilo de las listas detrás de la numeración, y el formato lo pide delante
    for parrafo in doc.paragraphs:
        propio = parrafo._p.pPr
        if propio is not None and propio.pStyle is not None:
            propio.insert(0, propio.pStyle)

    # Aire después de cada lista
    for parrafo, siguiente in zip(doc.paragraphs, doc.paragraphs[1:]):
        if parrafo.style.name == "Compact" and siguiente.style.name != "Compact":
            parrafo.paragraph_format.space_after = Pt(10)

    for tabla in doc.tables:
        siguiente = tabla._tbl.getnext()
        if siguiente.tag == qn("w:p") and Paragraph(siguiente, doc).style.name != "Nota":
            Paragraph(siguiente, doc).paragraph_format.space_before = Pt(12)

    # Número de página arriba a la derecha
    parrafo = seccion.header.paragraphs[0]
    parrafo.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    trozo = parrafo.add_run()
    for tipo, texto in (("begin", None), (None, "PAGE"), ("end", None)):
        nodo = OxmlElement("w:fldChar" if tipo else "w:instrText")
        if tipo:
            nodo.set(qn("w:fldCharType"), tipo)
        else:
            nodo.text = texto
        trozo._r.append(nodo)
    doc.core_properties.language = "es-ES"
    doc.save(ruta)
