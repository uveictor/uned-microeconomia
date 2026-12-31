# UNED - Microeconomía

Dos trabajos de la asignatura de Microeconomía del Máster en Investigación en Economía de la UNED, curso 2026-2027, con todo lo necesario para leer sus cálculos y repetirlos.

![Los dos trabajos, sus cálculos, los cuadernos que los hacen y los datos de los que salen](imagenes/contenido.png)

## Los documentos

| Documento | De qué trata |
|---|---|
| [El modelo de Rotterdam en España](documentos/El_modelo_de_Rotterdam_en_Espana.pdf) | Comentario crítico de García y Velilla (2018), que estiman la demanda de cinco grupos de bienes en España entre 1980 y 2015 |
| [El alquiler que nadie paga](documentos/El_alquiler_que_nadie_paga.pdf) | Si la vivienda es un bien necesario para inquilinos y propietarios, y cómo influye el alquiler que el INE imputa a quien vive en su propia casa. También en [Word](documentos/El_alquiler_que_nadie_paga.docx) |
| [Los cálculos de los dos trabajos](documentos/calculos.pdf) | Cada cálculo, explicado y con su resultado. La primera parte es del comentario y sigue sus mismos apartados. La segunda es de «El alquiler que nadie paga» |

**Para revisar los cálculos basta con leer `calculos.pdf`.** Lo que sigue sirve para repetirlos.

## Cómo se replican los resultados

### 1. Preparar el ordenador

Hace falta [Python](https://www.python.org/downloads/) 3.11 o posterior y conexión a internet. Se descarga este repositorio (botón verde **Code**, **Download ZIP**), se descomprime y se abre un terminal en la carpeta `codigo`.

En Mac o Linux:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows:

```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

`python trabajo.py comprobar` dice si falta algo.

### 2. El modelo de Rotterdam en España

```
jupyter lab comentario/replica.ipynb
```

En el menú se elige **Run** y **Run All Cells**. El cuaderno calcula las tablas, las figuras y las cifras del comentario, con la misma numeración de apartados. Los datos están en `comentario/datos`, salvo la Encuesta de Presupuestos Familiares, que se descarga del INE la primera vez.

La última celda compara las cifras anotadas con las calculadas y da un error si alguna no coincide.

### 3. El alquiler que nadie paga

Los resultados ya están calculados en `outputs/tables` y se ven, en orden, en los cuadernos:

```
jupyter lab notebooks
```

| Cuaderno | Qué tiene |
|---|---|
| `1_articulo.ipynb` | Cada pregunta del trabajo, el programa que la contesta y su resultado |
| `2_anexos.ipynb` | Los resultados de los anexos |
| `3_teoria.ipynb` | El modelo paso a paso, con números que se pueden cambiar. No necesita datos |

Para volver a calcularlo todo desde el principio, incluida la descarga de los datos:

```
python trabajo.py todo
```

Tarda alrededor de media hora en un ordenador con cuatro núcleos. También se puede pedir por partes: `python trabajo.py` enseña los pasos, con lo que hace y lo que tarda cada uno. Los resultados anteriores se sustituyen por los nuevos.

## Qué hay en cada carpeta

```
documentos/              los dos trabajos y calculos.pdf
imagenes/                la imagen de esta página
codigo/
  requirements.txt       lo que hay que instalar
  ajustes.py             años, réplicas, semilla y supuestos: lo que se puede cambiar
  trabajo.py             la orden que repite «El alquiler que nadie paga»
  comentario/            el cuaderno, los datos y las figuras del comentario
  notebooks/             los cuadernos de «El alquiler que nadie paga»
  vivienda/
    datos/               descargar y preparar las encuestas
    calculos/            un programa por resultado
    articulo/            las tablas, las figuras y las cifras del texto
  outputs/               los resultados, en CSV, y las figuras
  paper/                 el texto, la bibliografía y una guía del modelo
  formato/               el aspecto de las tablas, las figuras y los documentos
  datos_publicos/        la descarga de los datos del INE y del Ministerio de Vivienda
  data/                  aquí se guardan los microdatos al descargarlos
```

## De dónde salen los datos

| Fuente | Qué se usa | Cómo se obtiene |
|---|---|---|
| García y Velilla (2018), [MPRA 88785](https://mpra.ub.uni-muenchen.de/88785/) | Las tablas 1 a 5 de su artículo | Incluidas, en `comentario/datos` |
| INE, OCDE, Eurostat y Banco Mundial | Consumo por grupos, renta y población | Incluidas, en `comentario/datos` |
| INE | Encuesta de Presupuestos Familiares, Encuesta de Condiciones de Vida, IPC, alquileres y turismo | Se descargan al ejecutar |
| Ministerio de Vivienda | Alquileres por municipio | Se descargan al ejecutar |

Los microdatos del INE no se incluyen. Si el INE o el Ministerio revisan sus datos, los resultados que se vuelvan a calcular pueden cambiar un poco respecto a los publicados aquí.

## Autoría

Víctor González Ballesteros
