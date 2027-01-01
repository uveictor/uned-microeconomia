"""Escribe en Word y PDF los textos de paper/, con sus tablas, sus figuras y sus cifras."""
from ajustes import FIGURAS, LETRA_WORD, PAPEL
from formato import Documento
from vivienda.articulo.cifras import cifra
from vivienda.articulo.tablas import TABLAS_DEL_ARTICULO

DOCUMENTO = Documento(PAPEL, FIGURAS, TABLAS_DEL_ARTICULO, cifra, LETRA_WORD)


def main():
    DOCUMENTO.convertir("articulo")
    DOCUMENTO.convertir("guia_teorica")
