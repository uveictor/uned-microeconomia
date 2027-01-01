# UNED - Microeconomía

Este repositorio contiene **un trabajo principal y dos complementos**:

| | Qué es | Dónde está |
|---|---|---|
| **Trabajo principal** | **El modelo de Rotterdam en España**, comentario crítico de García y Velilla (2018) para la asignatura de Microeconomía del Máster en Investigación en Economía de la UNED, curso 2026-2027 | [PDF](documentos/El_modelo_de_Rotterdam_en_Espana.pdf) |
| Complemento | **El alquiler que nadie paga**, un trabajo propio, aparte de la asignatura, que amplía lo que el principal dice de la vivienda | [PDF](documentos/El_alquiler_que_nadie_paga.pdf) y [Word](documentos/El_alquiler_que_nadie_paga.docx) |
| Complemento | **datos_publicos**, una página web y una librería para consultar y descargar datos oficiales | [Página web](https://uveictor.github.io/datos-publicos/) y [código](https://github.com/uveictor/datos-publicos) |

## 1. El trabajo principal: El modelo de Rotterdam en España

García y Velilla (2018) estiman cómo cambia la demanda de cinco grupos de bienes en España entre 1980 y 2015. El trabajo explica su artículo, revisa sus cálculos, contrasta los supuestos de la teoría y repite las estimaciones con otros datos y otros modelos. La clasificación de los bienes en necesarios y de lujo se mantiene en general. Tienen menos apoyo la evolución de las elasticidades, los efectos de unos precios sobre otros bienes y la idea de que el modelo representa las preferencias de los hogares.

**[Leer el trabajo](documentos/El_modelo_de_Rotterdam_en_Espana.pdf)**

![Resumen visual del trabajo principal: qué comenta, cómo está organizado, las elasticidades de los cinco grupos, qué se mantiene del artículo y la conclusión](imagenes/resumen_principal.png)

## 2. Complemento: El alquiler que nadie paga

El artículo de García y Velilla da una sola cifra para la vivienda. Este trabajo la separa entre inquilinos y propietarios con los datos de la Encuesta de Presupuestos Familiares, y estudia cuánto influye el alquiler que el INE imputa a quien vive en su propia casa. Se puede leer aparte, y el anexo B del trabajo principal lo resume.

**[Leer el complemento](documentos/El_alquiler_que_nadie_paga.pdf)**

![Resumen visual del complemento: el problema con dos vecinos, cómo está organizado, las elasticidades de inquilinos y propietarios, qué encuentra y qué aporta al trabajo principal](imagenes/resumen_alquiler.png)

## 3. Complemento: la web de datos públicos

[datos_publicos](https://uveictor.github.io/datos-publicos/) busca, dibuja y descarga datos del INE, Eurostat, el Banco de España y otras fuentes oficiales desde el navegador, sin instalar nada, y enseña el código de cada consulta. También es una librería de Python. Los programas de este repositorio que descargan datos usan una parte de ella, que ya está incluida en `codigo/datos_publicos`.

[![La página de datos_publicos, con el tipo de interés de las hipotecas y el código que lo descarga](imagenes/web_datos_publicos.png)](https://uveictor.github.io/datos-publicos/)

## Los cálculos

[calculos.pdf](documentos/calculos.pdf) explica cada cálculo y da su resultado. La primera parte es del trabajo principal y sigue sus mismos apartados. La segunda es de «El alquiler que nadie paga».

![Los dos trabajos, sus cálculos, los cuadernos que los hacen y los datos de los que salen](imagenes/contenido.png)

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

### 2. El trabajo principal: El modelo de Rotterdam en España

```
jupyter lab comentario/replica.ipynb
```

En el menú se elige **Run** y **Run All Cells**. El cuaderno calcula las tablas, las figuras y las cifras del comentario, con la misma numeración de apartados. Los datos están en `comentario/datos`, salvo la Encuesta de Presupuestos Familiares, que se descarga del INE la primera vez.

La última celda compara las cifras anotadas con las calculadas y da un error si alguna no coincide.

### 3. El complemento: El alquiler que nadie paga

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
documentos/              el trabajo principal, su complemento y calculos.pdf
imagenes/                las imágenes de esta página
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
