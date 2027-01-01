---
title: "El alquiler que nadie paga"
subtitle: "¿Es la vivienda un bien necesario, o lo parece por cómo se cuenta la casa propia? El sistema casi ideal de demanda con datos de España"
lang: es-ES
---

::: {custom-style="Portada"}
Víctor González Ballesteros

Diciembre de 2026
:::

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Resumen {.unnumbered}

Tres de cada cuatro hogares españoles viven en una casa por la que no pagan alquiler, y la estadística les apunta uno: el *alquiler imputado*. ¿Es la vivienda un bien necesario, uno que pesa menos en el presupuesto cuando el hogar gasta más, o solo lo parece por ese alquiler que nadie paga? Las dos cosas: lo es para los inquilinos, y la forma de imputar hace que lo parezca más de lo que es.

Se amplía el sistema casi ideal de demanda (AIDS) con la vivienda en propiedad y se deducen seis proposiciones, que se contrastan con la Encuesta de Presupuestos Familiares (39 109 observaciones en 2024 y 2025) y con alquileres municipales. Un bien es necesario si su elasticidad gasto es menor que uno. En los inquilinos es {{tenencia:2025:niveles:ingresos:Agregada:Alquiler:elasticidad_A}} en 2025. Con el método del INE, tal como se deduce de los microdatos, se mediría {{imputacion_oficial:2025:Alquiler:medida_hogar}}: más de un tercio de la necesidad aparente es medida.

El alquiler verdadero de los propietarios no se conoce, así que se da un rango. Si solo se supone hacia dónde van los errores, su elasticidad está en 2025 entre {{imputacion_oficial:2025:Propiedad sin hipoteca:opinion}} y {{imputacion_valor:2025:Propiedad sin hipoteca:valor_1.0}} sin hipoteca y entre {{imputacion_oficial:2025:Propiedad con hipoteca:opinion}} y {{imputacion_valor:2025:Propiedad con hipoteca:valor_1.0}} con ella. Con ese supuesto, el dato oficial se queda corto. En los mismos hogares da {{imputacion_oficial:2025:Propiedad sin hipoteca:diferencia}} y {{imputacion_oficial:2025:Propiedad con hipoteca:diferencia}} puntos menos que la opinión de los dueños, y {{imputacion_oficial:2024:Propiedad sin hipoteca:diferencia}} y {{imputacion_oficial:2024:Propiedad con hipoteca:diferencia}} en 2024. La diferencia aparece también en nueve encuestas anteriores, aunque las dos medidas no son independientes: según se deduce de los microdatos, el dato oficial combina un 30 % de esa opinión y un 70 % de precio medio. Los resultados son descriptivos.

**Palabras clave:** sistema casi ideal de demanda, curva de Engel, elasticidad gasto, alquiler imputado, régimen de tenencia, error de medida.

**Clasificación JEL:** D11, D12, R21, C35.

# Abstract {.unnumbered}

::: {lang=en}
Three out of four Spanish households live in a home for which they pay no rent, and official statistics assign them one anyway: the *imputed rent*. Is housing a necessity, a good whose budget share falls as a household spends more, or does it only look like one because of that rent nobody pays? Both: it is a necessity for tenants, and imputation makes it look more so than it is.

The almost ideal demand system (AIDS) is extended to owner-occupied housing and six propositions are derived and tested with the Spanish Household Budget Survey (39,109 observations in 2024 and 2025) and with municipal rents. A good is a necessity if its expenditure elasticity is below one. For tenants it is 0.69 in 2025. The official method, as inferred from the microdata, would yield 0.52: over a third of the apparent necessity is measurement.

The true rent of owners is unknown, so a range is given. Assuming only the direction of the errors, their elasticity in 2025 lies between 0.85 and 1.02 without a mortgage and between 0.80 and 0.97 with one. Under that assumption the official figure falls short. For the same households it is 0.05 and 0.06 points below the one based on their own opinion, and 0.08 and 0.07 in 2024. The gap also appears in nine earlier surveys, although the two measures are not independent: as inferred from the microdata, the official figure combines 30% of that opinion and 70% average price. The results are descriptive.

**Keywords:** almost ideal demand system, Engel curve, imputed rent, housing tenure, measurement error.

:::

# 1. Introducción

## 1.1. Dos vecinos

Iván y Ana viven en el mismo edificio, en dos pisos iguales. Iván paga 800 euros de alquiler y gasta otros 1600 al mes en todo lo demás. Ana terminó de pagar su piso hace años y también gasta 1600 euros en lo demás. ¿Cuánta vivienda consume cada uno?

Si se mira lo que pagan, Iván dedica a la vivienda un tercio de su gasto y Ana, nada. Si se mira cómo viven, consumen lo mismo ({{ref:grafico_ejemplo}}). La diferencia no está en sus gustos ni en su nivel de vida, sino en cuándo pagó cada uno. Es un ejemplo inventado, pero describe a buena parte del país: tres de cada cuatro hogares españoles son propietarios de la casa en la que viven.

{{figura:grafico_ejemplo:Dos hogares que viven igual:Ejemplo con cifras inventadas. A la izquierda se cuenta lo que cada hogar paga al mes. A la derecha se añade a Ana el alquiler que tendría su piso. Elaboración propia.}}

El Instituto Nacional de Estadística (INE) resuelve el problema como lo haría un economista. Añade al consumo de Ana el alquiler que pagaría por un piso como el suyo, es decir, el alquiler imputado [@ine2022]. La razón es el coste de oportunidad: quien ocupa su casa renuncia a alquilarla, y esa renta perdida es lo que le cuesta vivir en ella. Deaton y Zaidi [-@deaton2002] recomiendan lo mismo cuando se quiere medir el nivel de vida.

La cifra no es pequeña. La vivienda y sus suministros suponen de media el {{sistema:2025:A:Vivienda y suministros:cuota|%}} % del gasto de un hogar si se cuentan todos los alquileres imputados, y el {{sistema:2025:C:Vivienda y suministros:cuota|%}} % si no se cuenta ninguno. Más de la mitad del peso de la vivienda en los presupuestos españoles es, por tanto, un gasto que nadie hace y que alguien estima.

## 1.2. La pregunta

Los manuales llaman *necesario* al bien cuyo peso en el presupuesto baja cuando el hogar gasta más, y *de lujo* a aquel cuyo peso sube. La vivienda suele ponerse como ejemplo de lo primero, y la idea viene de lejos: Stigler [-@stigler1954] cuenta que ya en el siglo XIX se discutía si el gasto en alquiler crece menos que la renta. Los datos oficiales parecen confirmarlo. En 2025, los hogares españoles destinaron a vivienda, agua y energía el 33,2 % de su gasto, y los que menos gastan le dedicaron una parte mucho mayor que los que más [@ine2026nota].

Pero ese dato mezcla un gasto que se observa, el de Iván, con otro que se calcula, el de Ana. De ahí la pregunta de este trabajo:

> **¿Es la vivienda un bien necesario, o lo parece por la forma en que se cuenta la casa de los propietarios?**

La respuesta que se va a dar es que ocurren las dos cosas, y que se puede medir cuánto hay de cada una. En los inquilinos, con una cifra. En los propietarios, solo con un rango, porque su alquiler verdadero no se observa y el trabajo demuestra que no se puede deducir de sus datos.

La pregunta importa por tres motivos. El primero es teórico. Los sistemas de demanda que se estudian en microeconomía suponen que el gasto total es la suma de lo que se compra y que las cantidades se observan. Con la vivienda en propiedad no se cumple ni una cosa ni la otra. El segundo es estadístico: el alquiler imputado entra en el consumo, en los índices de desigualdad y en las comparaciones entre hogares, y conviene saber qué arrastra consigo. El tercero es práctico. Saber quién se empobrece cuando suben los alquileres exige saber quién consume vivienda y quién la posee.

## 1.3. Qué aporta el trabajo

El punto de partida es el sistema casi ideal de demanda de Deaton y Muellbauer [-@deaton1980], conocido como AIDS por sus siglas en inglés. Es uno de los modelos más usados para estimar cómo reparten los hogares su presupuesto. El trabajo hace con él tres cosas.

**Lo amplía.** Al modelo se le añaden, uno a uno, los rasgos que distinguen a Ana de Iván: posee una casa (una *dotación*), ha elegido comprar en lugar de alquilar (la *tenencia*) y su alquiler no se observa (la *imputación*). En cada paso se demuestra qué propiedades de la teoría se conservan y cuáles se pierden. El resultado son seis proposiciones.

**Lo contrasta.** Cada proposición tiene una consecuencia que puede fallar en los datos, y se comprueba con hogares españoles. Algunas se cumplen y otras no. Las que no se cumplen también se cuentan.

**Lo convierte en una herramienta.** La quinta proposición da una fórmula para saber cuánto se equivoca una elasticidad calculada con alquileres imputados, y permite corregirla. Hace falta un solo dato, que se puede medir en los inquilinos. Para aplicarla al dato oficial, el trabajo deduce de los propios microdatos cómo calcula el INE el alquiler imputado, incluido un peso que su metodología no publica. Por lo que se ha podido comprobar en fuentes abiertas, esa combinación de teoría y corrección no se había aplicado antes a la vivienda (sección 2.5).

## 1.4. Qué se encuentra

1. **Para los inquilinos, la vivienda es un bien necesario.** Si su gasto total crece un 10 %, el que dedican a vivienda crece un 6,9 %. Como pagan un alquiler de verdad, no depende de ninguna imputación.
2. **El método del INE la hace parecer más necesaria de lo que es.** El INE no publica todos los detalles, así que se han deducido de los microdatos. Si a esos mismos inquilinos se les cambia el alquiler por el que les daría el método así reconstruido, la elasticidad pasa de {{imputacion_oficial:2025:Alquiler:verdadera}} a {{imputacion_oficial:2025:Alquiler:medida_hogar}}. Más de un tercio de la necesidad que se vería sería efecto de la medida.
3. **Con los propietarios ocurre lo mismo, y solo se puede dar un rango.** Si solo se supone la dirección de los errores, en 2025 va de {{imputacion_oficial:2025:Propiedad sin hipoteca:opinion}} a {{imputacion_valor:2025:Propiedad sin hipoteca:valor_1.0}} sin hipoteca y de {{imputacion_oficial:2025:Propiedad con hipoteca:opinion}} a {{imputacion_valor:2025:Propiedad con hipoteca:valor_1.0}} con ella. Con hipoteca, lo más probable es que la vivienda sea necesaria. Sin ella, va de algo necesaria a neutra. En los mismos hogares, el dato oficial da {{imputacion_oficial:2025:Propiedad sin hipoteca:diferencia}} y {{imputacion_oficial:2025:Propiedad con hipoteca:diferencia}} puntos menos que la opinión de los dueños. Ocurre también en las nueve encuestas de 2007 a 2015, pero no es una prueba independiente, porque esa opinión forma parte del dato oficial.
4. **El error no es igual para todos.** A los propietarios con menos ingresos que otros hogares parecidos se les apunta más vivienda de la que consumen, y a los que ingresan más, menos.
5. **No imputar sería peor.** La elasticidad del conjunto bajaría de {{tenencia:2025:niveles:ingresos:Agregada:A:elasticidad}} a {{tenencia:2025:niveles:ingresos:Agregada:B:elasticidad}} sin que ningún hogar cambie, solo porque hay más propietarios entre los que más ingresan.
6. **Donde el alquiler es más caro, los inquilinos viven en menos espacio.** Un precio un 10 % mayor va con un {{municipios_cantidad:Entre zonas:Metros:precio|abs|x10|1}} % menos de metros.

## 1.5. Cómo leer el artículo

La sección 2 repasa lo que ya se sabe. La 3 construye el modelo paso a paso y contiene la explicación de seis proposiciones. La 5 sostiene la respuesta, y la 1 y la 4 la completan. De la 2, la 3 y la 6 el texto da solo la idea. Sus enunciados exactos y todas las demostraciones están en el Anexo A y no hacen falta para seguir el argumento. Las secciones 4 y 5 explican los datos y el método, y por qué se ha elegido cada uno. La 6 da los resultados. Los apartados 6.1 a 6.4 contestan a la pregunta principal y los dos siguientes la completan. La 7 los pone a prueba. Quien tenga poco tiempo puede leer la 3.9, la 4.4 y de la 6.1 a la 6.4. Las tres últimas discuten qué significan, qué no permiten decir y por dónde se podría seguir.

# 2. Lo que ya se sabe

La pregunta de este trabajo tiene más de siglo y medio, y no está cerrada. Este repaso recorre cuatro líneas de estudio, de los primeros trabajos a los más recientes, y en cada una explica qué se toma de ella y qué queda sin resolver. La {{ref:literatura}} lo resume.

{{rotulo:literatura:De dónde sale cada decisión de este trabajo}}

| Pregunta | Trabajos que la abren | Trabajos recientes | Qué se decide aquí |
|:---|:----|:----|:-----|
| ¿Cómo reparte un hogar su gasto? | Working (1943), Stone (1954), Deaton y Muellbauer (1980a) | Lewbel y Pendakur (2009), Comin et al. (2021) | Usar el AIDS y comprobar si su recta basta |
| ¿Es necesaria la vivienda? | Schwabe, en Stigler (1954); Polinsky (1977) | Albouy et al. (2016), Finlay y Williams (2025) | Medir los recursos con los ingresos y separar a los inquilinos |
| ¿Cómo se cuenta la casa propia? | Deaton y Zaidi (2002), Arévalo y Ruiz-Castillo (2006) | Ceriani et al. (2023), Diamond y Diamond (2024) | Comparar tres definiciones y medir el error de imputar |
| ¿Quién compra y quién alquila? | Rosen (1979), King (1980) | Dustmann et al. (2022), List (2023) | Modelar la tenencia junto con la demanda |

::: {custom-style="Nota"}
*Nota.* Selección de los trabajos comentados en esta sección. Elaboración propia.
:::

## 2.1. Los modelos de demanda: de una recta a un sistema

La historia empieza con una regularidad. Working [-@working1943] observó que la parte del presupuesto que se dedica a un bien cambia en línea recta con el logaritmo del gasto, y Leser [-@leser1963] comprobó que esa forma funcionaba mejor que otras con datos de familias. Era una descripción sin teoría detrás. Stone [-@stone1954] hizo lo contrario: partió de la teoría y estimó el primer sistema completo, el lineal de gasto (LES), que cumple todas sus restricciones porque las impone. El modelo de Rotterdam [@theil1965] se diseñó para contrastarlas en lugar de imponerlas.

El AIDS [@deaton1980] reunió las dos tradiciones. Parte de una función de gasto coherente con la teoría, que además permite pasar de los hogares al conjunto [@muellbauer1975], y llega a la recta de Working y Leser. Por eso es el punto de partida natural aquí: la pregunta de si un bien es necesario se convierte en el signo de un solo parámetro.

Después se ha discutido sobre todo si esa recta basta. Lewbel [-@lewbel1991] mostró que algunos datos piden más flexibilidad, y Banks et al. [-@banks1997] añadieron al AIDS un término cuadrático, el QUAIDS, para los bienes que pasan de lujo a necesarios al crecer el gasto. El sistema EASI de Lewbel y Pendakur [-@lewbel2009] admite curvas de cualquier forma. La cuestión sigue viva fuera de los estudios de consumo: Comin et al. [-@comin2021] concluyen que buena parte del paso de la agricultura a los servicios se debe a que la demanda no crece al mismo ritmo en todos los bienes. De este debate se toma una precaución. Antes de atribuir una curva a los gustos hay que descartar que venga de los datos, y la sección 3 muestra dos maneras en que eso ocurre con la vivienda.

Otros tres trabajos aportan ideas que aquí se usan mucho. López Álvarez y Alviar Ramírez [-@lopez2001] ordenan las condiciones que debe cumplir toda función de demanda y recuerdan que un mismo bien puede ser normal para unos consumidores e inferior para otros: la clase depende de quién consume. Lorenzo [-@lorenzo1988] estima tres modelos para España y advierte de que, cuando una restricción falla, la culpa puede ser de la ecuación y no de la teoría. Sulgham [-@sulgham2006] da un ejemplo claro: la carne de vacuno es de lujo en su AIDS estático y necesaria en el dinámico.

La vivienda encaja mal en estos sistemas. Ramajo Hernández [-@ramajo] señala el motivo de fondo: el gasto total es la suma de los gastos que se quieren explicar, y un error en uno de ellos aparece a los dos lados de la ecuación. Lewbel [-@lewbel1996] lo desarrolla formalmente. El alquiler imputado lleva ese problema al extremo, porque se estima para todos los propietarios. La mayoría de las aplicaciones lo evitan dejando la vivienda fuera. Así lo hacen Banks et al. [-@banks1997], que usan la tenencia solo como característica del hogar, y Blundell et al. [-@blundell1993], que se limitan a bienes no duraderos. Hacerlo tiene base teórica: si un consumo está decidido de antemano, las demandas de los demás se pueden estudiar condicionadas a él [@pollak1969; @deaton1981]. El precio es renunciar a explicar la partida más grande del presupuesto. Bilbao Terol [-@bilbao2004] sí estima un AIDS de la vivienda, pero como grupo aparte: sus elasticidades dicen cómo se reparte el gasto *dentro* de ella y no cuánto se le dedica.

## 2.2. ¿Es la vivienda un bien necesario?

En 1868, el estadístico alemán Hermann Schwabe comparó sueldos y alquileres en Berlín y concluyó que, cuanto más pobre es una familia, mayor es la parte de sus ingresos que gasta en vivienda. Es la «ley de Schwabe», hermana de la de Engel para los alimentos [@stigler1954]. Desde entonces se discute si es cierta y de qué tamaño es el efecto.

El primer gran desacuerdo fue de método. En los años setenta, los estudios con hogares daban elasticidades renta bajas, y los que comparaban ciudades, altas. Polinsky [-@polinsky1977] mostró que parte de la distancia se debía a omitir el precio de la vivienda, que sesga las dos cifras en sentidos opuestos, y situó el valor verdadero en torno a 0,75. Goodman y Kawai [-@goodman1984] encontraron otra causa: con los ingresos del año, la elasticidad de los propietarios era de unos 0,32, y con los ingresos permanentes subía a 0,57. Mayo [-@mayo1981] y Zabel [-@zabel2004] repasan esas diferencias e insisten en lo difícil que es definir el servicio que da una casa. La lección es que la respuesta depende de cómo se midan los recursos y la vivienda. Por eso aquí se presentan los resultados con varias medidas de cada cosa.

Los trabajos recientes tampoco coinciden, y al ordenarlos se ve un patrón. Los que valoran la casa de los propietarios con el alquiler que ellos mismos declaran obtienen cifras cercanas a uno: 1,02 en Røed Larsen [-@roed2002] y 0,99 en la versión previa de Aguiar y Bils [-@aguiar2015], los dos con datos de Estados Unidos. Los que solo usan inquilinos se quedan claramente por debajo. Albouy et al. [-@albouy2016] la sitúan en torno a dos tercios, y Finlay y Williams [-@finlay2025] encuentran que un 10 % más de gasto reduce la cuota un 2,5 %, lo que equivale a una elasticidad de 0,75. Furbach [-@furbach2025] llega a algo parecido en Alemania. En los extremos, Davis y Ortalo-Magné [-@davis2011] defienden que la cuota es casi constante entre ciudades, lo que apuntaría a una elasticidad de uno, y Røed Larsen [-@roed2014] estima 0,32 para propietarios noruegos con respecto a la renta bruta.

No es una discusión de especialistas. Si la vivienda es un bien necesario, una subida de los alquileres golpea más a quien menos tiene. Grossmann et al. [-@grossmann2021] parten de esa ley para calcular cuánto bienestar pierde cada grupo, y Couture et al. [-@couture2024], para explicar por qué los hogares ricos vuelven al centro de las ciudades y desplazan a los pobres. En España, el alquiler se llevaba en 2022 el 43,1 % de la renta bruta del inquilino mediano del quintil más pobre, frente al 31,9 % en la Unión Europea [@khametshin2024].

Que el resultado cambie según se use a inquilinos o a propietarios, y según cómo se mida la casa de estos, es justo lo que este artículo intenta explicar.

## 2.3. Qué hacer con el alquiler imputado

Hay acuerdo en que conviene imputarlo y poco acuerdo en cómo. Deaton y Zaidi [-@deaton2002] recomiendan incluir el valor de uso de la vivienda, pero admiten que, donde casi nadie alquila, puede ser preferible dejarla fuera para todos. Mancini y Vecchi [-@mancini2022] actualizan esas guías. Balcázar et al. [-@balcazar2017] comparan los métodos y no encuentran uno mejor que los demás. En España, Arévalo y Ruiz-Castillo [-@arevalo2006] compararon lo que los propietarios dicen que vale su alquiler con lo que predice un modelo, y hallaron diferencias agregadas moderadas.

La decisión afecta a cifras que se citan a menudo. Contar el alquiler imputado reduce casi siempre la desigualdad medida [@frick2010], aunque separa más a propietarios e inquilinos [@list2023]. En España, el índice de Gini de la renta bruta baja de 0,404 a 0,370 [@ballesteros2022]. También cambia a quién se considera pobre. Norris y Pendakur [-@norris2013] lo muestran para los mayores de Canadá, Ceriani et al. [-@ceriani2023] para cuatro países en desarrollo, y Conde-Ruiz y Pinto [-@conderuiz2026] calculan que la pobreza en España pasa del 19,5 % al 23,5 % si se descuenta lo que cuesta acceder a la vivienda.

Casi todos esos estudios se preguntan si hay que imputar. Muy pocos, qué estropea la imputación. El más revelador es reciente. Diamond y Diamond [-@diamond2024] comparan alquileres reales de Estados Unidos con los que predice un modelo a partir de las características visibles de la casa. El modelo se pasa un 25 % en el cuarto de viviendas más baratas y se queda un 25 % corto en el de las más caras. La imputación acerca a todos a la media.

Qué ocurre cuando un dato rellenado así entra en una regresión se conoce en otro campo. Hirsch y Schumacher [-@hirsch2004] estudiaron encuestas laborales en las que faltan salarios y se rellenan con los de trabajadores parecidos. Si al rellenar no se tiene en cuenta un rasgo, por ejemplo la afiliación sindical, la diferencia salarial asociada a ese rasgo se acerca a cero. Bollinger y Hirsch [-@bollinger2006] dedujeron la fórmula del sesgo y una corrección. Aquí se lleva esa idea a la demanda: si se imputan alquileres sin mirar los ingresos, se borra parte de la relación entre ingresos y vivienda. Hay una dificultad añadida, y es que el alquiler imputado está también en el gasto total.

## 2.4. Comprar o alquilar

Decidir si se compra y decidir cuánta vivienda se consume son dos caras de la misma elección. Rosen [-@rosen1979] las estimó juntas para estudiar los impuestos, y Lee y Trost [-@lee1978], para corregir el sesgo de comparar a propietarios con inquilinos como si fueran iguales. En King [-@king1980] las dos decisiones salen de la misma función de utilidad, y Dubin y McFadden [-@dubin1984] extendieron el método a otros bienes. El modelo de la sección 3.8 sigue esa línea porque permite que la tenencia cambie con los recursos sin salir de la teoría. Henderson y Ioannides [-@henderson1983] añadieron que una casa se compra para vivir y también para invertir. Ese segundo motivo no está en el modelo de este artículo, y se tiene en cuenta al interpretar los resultados.

En España, Jaén y Molina [-@jaen1994] analizaron la tenencia y la demanda en Andalucía. Colom y Molés [-@colom1999; -@colom2003] obtuvieron elasticidades renta de entre 0,29 y 0,65 para los propietarios de 1990 y 1991, y más tarde compararon qué había cambiado en diez años [@colom2008]. Barrios García y Rodríguez Hernández [-@barrios2008] añadieron el tipo de vivienda. Manrique y Ojah [-@manrique2003] separaron la vivienda principal de la secundaria y concluyeron que ambas son bienes necesarios. Se volverá sobre ese resultado, porque aquí las segundas viviendas se comportan de otra manera.

La tenencia ha vuelto al centro del debate con la subida de los alquileres. Dustmann et al. [-@dustmann2022] estudian por qué ha crecido tanto el peso de la vivienda en los hogares pobres de Alemania y encuentran que el paso de propietarios a inquilinos explica poco. En España, los hogares que alquilan a precio de mercado pasaron del 10,4 % en 2007 al 15,4 % en 2023 [@khametshin2024]. Cuando cambia la proporción de propietarios, cambia también la media del país, y conviene no confundirlo con un cambio en la conducta.

## 2.5. El hueco

Los trabajos más próximos cubren cada uno una parte. Baigorri y Ledesma [-@baigorri2019] estiman para España un AIDS y un Rotterdam con series de 1980 a 2015 en los que el alquiler real y el imputado son bienes distintos, y obtienen elasticidades de 0,757 y 0,760; no preguntan qué pasa si el imputado se quita ni distinguen quién lo tiene. García y Velilla [-@garcia2018] obtienen 0,4 para vivienda y energía con un Rotterdam de cinco grupos. Su cifra dice cómo cambia el consumo de todo el país de un año a otro, con propietarios e inquilinos juntos, y las de este trabajo, en qué se diferencian unos hogares de otros, así que no tienen por qué coincidir. Bover et al. [-@bover2017] estiman un sistema cuadrático con la misma encuesta que aquí se usa, sin la vivienda. Con datos agregados están los trabajos de Fernández-Kranz y Hon [-@fernandez2006] y Romero Jordán et al. [-@romero2006].

Puestas una al lado de otra, las cuatro líneas dejan un espacio. Quienes estudian la demanda saben que la vivienda de los propietarios se mide mal y suelen apartarla. Quienes estudian la imputación saben que comprime los alquileres, pero miran la desigualdad, la pobreza o la rentabilidad de la casa. No se ha localizado ningún trabajo que una las dos cosas: que deduzca qué le hace el alquiler imputado a un sistema de demanda, y que separe en la elasticidad lo que hacen los hogares, lo que se debe a la mezcla de propietarios e inquilinos y lo que se debe a la medición. Esta afirmación tiene un límite: se ha buscado en fuentes abiertas, sin acceso a Scopus ni a Web of Science.

Tampoco se parte de cero. Trasladar un sistema de demanda en una cantidad fija es una idea de Pollak y Wales [-@pollak1981] y Bollino [-@bollino1987]; la elección conjunta viene de los años setenta, y el sesgo por imputar medias se conoce en los salarios. **Lo propio de este trabajo es reunir esas piezas en el AIDS, deducir qué implican para la clase de un bien y convertirlas en contrastes y en una corrección.**

# 3. La teoría, paso a paso

Esta sección empieza con el modelo en su forma habitual y le añade un ingrediente cada vez. Los apartados siguen el mismo orden: qué se pregunta, qué se puede demostrar y qué habría que ver en los datos. Las Proposiciones 1, 4 y 5 llevan a la respuesta y se explican enteras, con un ejemplo. De las Proposiciones 2, 3 y 6, que la completan, se da la idea; el enunciado exacto está en el Anexo A.

## 3.1. Necesario o de lujo

La *elasticidad gasto* de un bien, $\varepsilon$, dice cuánto crece lo que se gasta en él cuando el gasto total del hogar crece un 1 %. Si vale 0,7, un hogar que gasta un 10 % más dedica un 7 % más a ese bien. Como el bien crece menos que el presupuesto, su peso baja. De ahí la definición: un bien es **necesario** si $0<\varepsilon<1$ y **de lujo** si $\varepsilon>1$. Con $\varepsilon=1$ su peso es siempre el mismo.

Conviene no confundir esas palabras con su uso corriente. Que un bien sea de lujo en este sentido no significa que se pueda vivir sin él, sino que su parte del presupuesto aumenta con el gasto.

La relación entre el gasto total y la parte dedicada a un bien es su *curva de Engel*. Si baja, el bien es necesario; si sube, es de lujo.

## 3.2. Por qué el AIDS

Se han considerado cuatro modelos de demanda ({{ref:modelos}}). La elección se hizo pensando en la pregunta y no en cuál es mejor en general.

{{rotulo:modelos:Cuatro modelos de demanda ante la misma pregunta}}

| Modelo | Cómo cambia el gasto en un bien | A favor | En contra |
|:---|:----|:-----|:-----|
| LES | Crece en línea recta con el presupuesto | Incluye cantidades mínimas, que se parecen a una dotación | Obliga a que toda elasticidad tienda a uno al crecer el gasto |
| Rotterdam | De cada euro más, una parte fija va al bien | Permite contrastar la teoría directamente | Necesita seguir los cambios en el tiempo y precios que varíen |
| **AIDS** | **Su peso cambia en línea recta con el logaritmo del gasto** | **Admite bienes necesarios y de lujo, y esa parte se estima con una sola encuesta** | **Para los efectos de los precios hacen falta varios años** |
| QUAIDS | Como el AIDS, con una curva | Un bien puede cambiar de clase al crecer el gasto | La curva puede venir de otras causas, como se verá |

::: {custom-style="Nota"}
*Nota.* LES: Stone [-@stone1954]. Rotterdam: Theil [-@theil1965]. AIDS: Deaton y Muellbauer [-@deaton1980]. QUAIDS: Banks et al. [-@banks1997]. Elaboración propia.
:::

El AIDS se elige por tres razones. Deja que los datos digan si un bien es necesario o de lujo, que es lo que se quiere averiguar. Parte de una función de gasto escrita de forma explícita, y eso permite añadirle una casa y ver qué ocurre con cada propiedad. Y la parte que depende del gasto se puede estimar con una sola encuesta. Los otros tres no desaparecen: el LES y el Rotterdam sirven de comparación en la Proposición 2, y el QUAIDS, en los datos.

## 3.3. El AIDS en una ecuación

Un hogar elige servicios de vivienda $h$, cuyo precio $p_h$ es el alquiler de mercado, y otros bienes $q$, con precios $p_1,\dots,p_n$. Se supone, como en el modelo básico, que el hogar decide como una unidad, que toma los precios como dados y que no planifica a largo plazo. Sus preferencias se resumen en la función de gasto, que dice cuánto dinero $c$ hace falta para alcanzar un nivel de bienestar $u$:

$$\ln c(u,p) = \ln a(p) + u\,b(p),$$

donde $\ln a(p) = \alpha_0 + \sum_k \alpha_k \ln p_k + \tfrac12 \sum_k\sum_j \gamma_{kj} \ln p_k \ln p_j$ y $b(p)=\beta_0\prod_k p_k^{\beta_k}$. El término $a(p)$ se puede leer como el coste de vivir con lo mínimo, y $b(p)$, como lo que cuesta añadir bienestar [@deaton1980]. El lema de Shephard permite pasar de esa función a la parte del presupuesto que recibe cada bien, su cuota $w_i$:

$$w_i = \alpha_i + \sum_j \gamma_{ij}\ln p_j + \beta_i \ln\frac{x}{a(p)}. \qquad (1)$$

La ecuación tiene tres piezas. $\alpha_i$ es el peso de partida. Las $\gamma_{ij}$ recogen cómo cambia ese peso con los precios. Y $\beta_i$ indica qué ocurre cuando crece el gasto real $x/a(p)$: si es negativa, el peso baja y el bien es necesario. La elasticidad gasto se obtiene enseguida:

$$\varepsilon_i = 1+\frac{\beta_i}{w_i}.$$

Un ejemplo ayuda a leerla. Si la vivienda pesa un 33 % y su $\beta$ es −0,10, la elasticidad es $1-0{,}10/0{,}33\approx0{,}70$. Un hogar que duplica su gasto reduce el peso de la vivienda en siete puntos, porque $-0{,}10\times\ln 2\approx-0{,}07$.

La teoría pone condiciones a esos parámetros. Las cuotas deben sumar uno, lo que exige $\sum_i\alpha_i=1$ y $\sum_i\beta_i=\sum_i\gamma_{ij}=0$ (*aditividad*). Si todos los precios y el gasto se multiplican por el mismo número, nada debe cambiar, y por eso $\sum_j\gamma_{ij}=0$ (*homogeneidad*). Los efectos cruzados, una vez compensada la pérdida de poder de compra, deben ser iguales en los dos sentidos: $\gamma_{ij}=\gamma_{ji}$ (*simetría*). Y al encarecerse un bien, su demanda compensada no puede subir (*negatividad*). Son las condiciones que López Álvarez y Alviar Ramírez [-@lopez2001] piden a toda función de demanda.

Dos relaciones más se usarán después. La *agregación de Engel*, $\sum_i w_i\varepsilon_i=1$, dice que no todos los bienes pueden ser necesarios a la vez. La *ecuación de Slutsky*, $e_{ij}=e^{*}_{ij}-w_j\varepsilon_i$, separa el efecto de un precio en dos: el de sustitución, $e^{*}_{ij}$, y el de renta, que es el empobrecimiento que causa la subida.

Con una sola encuesta los precios casi no varían, y de (1) solo queda la relación entre cuota y gasto. Eso es una curva de Engel y no un AIDS completo. Por eso las preguntas sobre el gasto se responden con las encuestas de 2024 y 2025, y las preguntas sobre los precios, con veinte años de encuestas.

## 3.4. Una casa propia son dos presupuestos

Ana posee una casa. En el modelo eso se escribe como una dotación $\bar h$ de servicios de vivienda, y lo que valdría alquilarla es el alquiler imputado, $I=p_h\bar h$. Sea $M$ lo que paga de su bolsillo por todo lo que compra. Su consumo se puede describir de dos maneras:

$$p_h h + p'q = M + I \equiv X, \qquad\qquad p_h(h-\bar h) + p'q = M. \qquad (2)$$

La primera cuenta toda la vivienda que consume y la suma a su gasto. La segunda solo cuenta la vivienda que paga. Con las cifras del ejemplo, $X$ son 2400 euros y $M$ son 1600. Las dos ecuaciones describen la misma situación: una es la otra con $I$ a los dos lados.

A partir de aquí se usan tres definiciones, que conviene retener porque aparecen en todo el artículo:

- **Definición A:** se cuenta todo el alquiler imputado. Es la del INE.
- **Definición B:** se quita el de la vivienda principal en propiedad. Se conserva el de las segundas viviendas.
- **Definición C:** se quita todo el alquiler imputado.

Se escribe $H$ para el gasto en vivienda de cada definición, $z$ para el gasto en los demás bienes y $s=I/H_A$ para la parte de la vivienda que es imputada. Además, $e_K$ es lo que crece cualquier magnitud $K$ cuando los recursos del hogar crecen un 1 %.

## 3.5. Primera pregunta: ¿puede cambiar la clase de un bien según cómo se cuente?

Parece natural pensar que sí, y que ocurre porque al imputar aumenta el gasto total, que es el denominador de la cuota. La Proposición 1 dice que la conclusión es correcta y el motivo, no.

> **Proposición 1 (clase del bien).** Si el gasto total de la definición $d$ crece con los recursos, la elasticidad gasto de la vivienda es $\varepsilon_d = e_{H_d}/e_{X_d}$ y cumple
>
> $$\varepsilon_d - 1 = \frac{(1-w_d)\,(e_{H_d}-e_z)}{e_{X_d}}. \qquad (3)$$
>
> Por tanto: (i) la vivienda es de lujo si y solo si crece más deprisa que los demás bienes, sea cual sea el denominador; (ii) las elasticidades de todos los demás bienes cambian en la misma proporción al cambiar de definición, y sus razones no varían; (iii) si $e_I<e_z<e_{H_B}$, la vivienda es de lujo sin el imputado y necesaria con él si y solo si
>
> $$s > s^{*} = \frac{e_{H_B}-e_z}{e_{H_B}-e_I}. \qquad (4)$$

La clave está en (i). El gasto en comida, ropa o transporte es el mismo se impute o no. La vivienda es de lujo si crece más deprisa que esos otros bienes, y el denominador no interviene. Lo que puede cambiar la clase es qué vivienda se cuenta.

**Un ejemplo.** Un propietario gasta al mes 200 euros en suministros y mantenimiento, consume 600 de alquiler imputado y dedica 1200 al resto. Cuando sus recursos suben un 10 %, esas partidas crecen un 6, un 2 y un 4 %. Sin imputar, su vivienda son los 200 euros, que crecen un 6 %, más que el resto: es de lujo, con una elasticidad de 1,40. Con el imputado son 800 euros que crecen un 3 %, menos que el resto: es necesaria, con una elasticidad de 0,83. El cambio ocurre porque el imputado, que crece despacio, pesa el 75 % de su vivienda, más que el umbral de la ecuación (4), que aquí es del 50 %.

**Qué buscar en los datos.** Que la elasticidad cambie de una definición a otra, que en algún grupo cruce el uno y que las elasticidades de los otros bienes cambien todas en la misma proporción.

## 3.6. Segunda pregunta: ¿en cuál de los dos presupuestos se cumple el AIDS?

Quien estima un AIDS con una encuesta elige, a veces sin pensarlo, un gasto total. La Proposición 2 muestra que la elección tiene consecuencias.

> **Proposición 2 (dos presupuestos).** Si la casa propia vale lo mismo gaste lo que gaste el hogar, el AIDS no puede cumplirse a la vez en el gasto completo y en el gasto pagado. Si su valor crece en la misma proporción que el gasto, sí. El LES admite una dotación fija sin cambiar de forma, y el Rotterdam, solo en parte.

La intuición está en cómo tratan los modelos una suma. En el LES, el gasto en un bien es una recta en el presupuesto, y si a los dos lados de una recta se les resta una cantidad fija sigue saliendo una recta. El AIDS usa el logaritmo del gasto, y el logaritmo de una suma no es la suma de los logaritmos. Si la casa vale lo mismo gaste lo que gaste el hogar, una curva que es recta en un presupuesto se dobla en el otro. La parte izquierda de la {{ref:grafico_teoria}} lo dibuja.

{{figura:grafico_teoria:El alquiler imputado y la curva de Engel:A la izquierda, la cuota con el alquiler imputado es una recta (parámetros ilustrativos) y se compara con la cuota sin imputar, con una dotación proporcional al gasto y con otra fija. A la derecha, cuánto más crece la vivienda que los demás bienes según qué parte sea imputada, con las elasticidades estimadas para los propietarios sin hipoteca en 2025. Elaboración propia.}}

**Por qué importa.** Encontrar una curva de Engel doblada suele tomarse como señal de que las preferencias son más complejas y hace falta un QUAIDS. La proposición añade otra explicación posible: que la curva se doble porque parte del gasto es una casa que ya se tenía.

**Qué buscar en los datos.** Que la curva de los inquilinos sea recta, puesto que no poseen nada, y la de los propietarios no.

## 3.7. Tercera pregunta: ¿siguen valiendo las restricciones de la teoría?

> **Proposición 3 (restricciones).** Si el propietario puede comprar y vender servicios de vivienda al alquiler de mercado: (i) contar su casa en el consumo y en el gasto, o en ninguno de los dos, respeta todas las restricciones de la teoría; (ii) contarla solo en uno rompe la simetría; (iii) el efecto renta de una subida del alquiler sobre la vivienda es $-(w-w_I)\,\varepsilon$, donde $w_I=I/X$ es la parte del gasto que es imputada.

El apartado (ii) avisa de un error fácil, porque la encuesta ofrece las dos cifras en el mismo fichero. El (iii) tiene una lectura económica directa. Si sube el alquiler, Iván se empobrece: con el mismo dinero puede comprar menos. A Ana también le sube el coste de su vivienda, pero en la misma medida sube lo que vale la suya, y su efecto renta es casi nulo. Ese efecto se puede calcular sin observar cambios de precios, porque depende solo de cuotas y elasticidades gasto.

La proposición supone que Ana puede ajustar cuánta vivienda consume. Si mudarse le resulta muy costoso, seguirá en su casa aunque ya no sea la que elegiría. En ese caso $h$ está fijada en $\bar h$ y las demandas de los demás bienes dependen de esa cantidad [@pollak1969; @neary1980]. Hay, por tanto, dos historias posibles sobre los propietarios. Si ajustan su vivienda, el AIDS debería cumplirse en el gasto completo $X$. Si no la ajustan y la vivienda es separable de lo demás, debería cumplirse en el gasto pagado $M$.

## 3.8. Cuarta pregunta: ¿qué ocurre al mezclar propietarios e inquilinos?

Hasta ahora cada hogar tenía su régimen. En la realidad se elige, y la elección depende de los recursos. Se distinguen cuatro regímenes $r$: propiedad sin hipoteca, propiedad con hipoteca, alquiler, y alquiler reducido o cesión. La utilidad que da cada uno es la del AIDS más lo que el hogar valora ese régimen por sí mismo:

$$v_r = \frac{\ln x - \ln a_r(p)}{b_r(p)} + \mu_r(Z) + \xi_r. \qquad (5)$$

$\mu_r(Z)$ depende de características como la edad, y $\xi_r$ recoge lo que no se observa. Como ninguna de las dos cambia con el gasto, dentro de cada régimen se sigue cumpliendo un AIDS. Con el supuesto habitual sobre $\xi_r$ (una distribución de valor extremo), la probabilidad de elegir cada régimen es un logit multinomial. Demanda y elección salen de la misma función, como en King [-@king1980] y Dubin y McFadden [-@dubin1984], y por eso el logit no es un añadido ajeno al modelo.

> **Proposición 4 (AIDS con tenencia).** La cuota media de los hogares con características $Z$ es $W=\sum_r p_r w_r$. Su elasticidad es
>
> $$\varepsilon = 1+\frac{1}{W}\Big[\underbrace{\sum_r p_r\beta_r}_{\text{intensivo}} + \underbrace{\mathrm{Cov}_p(\theta,w)}_{\text{composición}}\Big], \qquad (6)$$
>
> y su curvatura, $d^2W/d(\ln x)^2 = 2\,\mathrm{Cov}_p(\theta,\beta)+\mathrm{E}_p[(\theta-\bar\theta)^2(w-W)]$. El margen de composición es nulo si $\theta_r$ o $w_r$ son iguales en todos los regímenes.

La elasticidad del conjunto tiene, pues, dos partes. La **intensiva** es lo que cambia la vivienda de los hogares de cada régimen cuando crecen sus recursos. La de **composición** aparece porque, al crecer los recursos, cambia la proporción de propietarios.

**Un ejemplo.** Sin contar el alquiler imputado, los inquilinos dedican a vivienda el 35 % de su gasto y los propietarios, el 15 %, sean ricos o pobres. Entre los hogares de ingresos bajos hay un 50 % de propietarios, y entre los de ingresos altos, un 80 %. La cuota media es del 25 % en los primeros y del 19 % en los segundos. Visto desde fuera, la vivienda parece un bien necesario, aunque ningún hogar reduce su cuota al enriquecerse (parte izquierda de la {{ref:grafico_mecanismos}}).

{{figura:grafico_mecanismos:Dos efectos que no proceden del comportamiento de los hogares:Ejemplos con cifras inventadas. A la izquierda, la cuota de vivienda sin alquiler imputado cuando solo cambia la proporción de propietarios. A la derecha, cuatro inquilinos de la misma zona y con los mismos metros, y la media que se les imputaría. Elaboración propia.}}

La proposición tiene un corolario que separa la contabilidad del comportamiento.

> **Corolario 1 (parte contable).** Sobre un eje común de recursos, las probabilidades de tenencia, el gasto en los demás bienes y la vivienda pagada no cambian con la definición. La diferencia de crecimiento entre dos definiciones es
>
> $$e_{H_A}-e_{H_d} = s\,(e_I-e_{H_d}) = s\,\big[(W_I-W_d)+(C_I-C_d)\big], \qquad (7)$$
>
> donde $W$ y $C$ son las partes intensiva y de composición del crecimiento de cada magnitud.

Ningún hogar vive de otra manera porque el INE le atribuya un alquiler. Por eso, toda la diferencia entre dos definiciones es contabilidad, y (7) la reparte entre las dos partes. Las diferencias *entre regímenes* son otra cosa: pueden deberse a los gustos, a la dotación, al acceso al crédito o a qué hogares acaban en cada uno.

## 3.9. Quinta pregunta: ¿qué se pierde al imputar un alquiler?

Esta es la parte más importante del trabajo. Hasta aquí el alquiler imputado era el verdadero. En realidad es una estimación, y suele hacerse con medias: a cada casa se le atribuye el precio de otras parecidas.

Volvamos a un ejemplo. Cuatro inquilinos viven en la misma zona, en pisos con los mismos metros. Ingresan 1500, 2000, 2500 y 3000 euros y pagan 600, 700, 800 y 900. Quien ingresa más paga más, porque su piso es mejor: más luminoso, reformado o en mejor calle. Si no se conocieran sus alquileres y se les imputara la media, 750 euros a todos, el total sería correcto. Pero la relación con los ingresos habría desaparecido (parte derecha de la {{ref:grafico_mecanismos}}). Un investigador que solo viera la media concluiría que la vivienda no responde a los ingresos.

Para medir esa pérdida, sea $h$ el alquiler verdadero, $\hat h$ el imputado, con la misma media, y $\tilde t$ el logaritmo de los recursos descontado lo que explican las características del hogar. La elasticidad se define aquí con covarianzas,

$$\varepsilon=\frac{\mathrm{E}[H\tilde t]/\mathrm{E}[H]}{\mathrm{E}[X\tilde t]/\mathrm{E}[X]},$$

con las dos positivas; $\hat\varepsilon$ es la que se obtiene con el alquiler imputado, y $w=\mathrm{E}[H]/\mathrm{E}[X]$. La **covarianza perdida** es la parte de la relación entre vivienda y recursos que desaparece al imputar:

$$\lambda=\frac{\mathrm{E}[(h-\hat h)\,\tilde t]}{\mathrm{E}[H\,\tilde t]}. \qquad (8)$$

Si $\lambda=0$ no se pierde nada. Si $\lambda=0{,}5$, se pierde la mitad.

> **Proposición 5 (imputación).** Si $w\varepsilon<1$ y $\lambda<1$:
>
> (i) La elasticidad medida y la verdadera cumplen
>
> $$\hat\varepsilon=\frac{\varepsilon\,(1-\lambda)}{1-\lambda w\varepsilon}, \qquad \varepsilon=\frac{\hat\varepsilon}{1-\lambda(1-w\hat\varepsilon)}, \qquad (9)$$
>
> y $\hat\varepsilon$ disminuye con $\lambda$.
>
> (ii) Si $\hat h$ es la media de $h$ en cada celda $G$, lo que se pierde es la covarianza dentro de las celdas: $\lambda=\mathrm{E}[\mathrm{Cov}(h,\tilde t\mid G)]/\mathrm{E}[H\tilde t]$. Si se promedia con el alquiler verdadero, con peso $\omega$ para este, $\lambda$ se multiplica por $1-\omega$.
>
> (iii) Un bien que parece necesario ($\hat\varepsilon<1$) es en realidad de lujo si y solo si
>
> $$\lambda>\lambda^{\circ}=\frac{1-\hat\varepsilon}{1-w\hat\varepsilon}. \qquad (10)$$
>
> (iv) Con los recursos, el gasto en los demás bienes, las celdas y el alquiler imputado, $\lambda$ no está identificado. Una vivienda racionada en la media de su celda y una vivienda elegida libremente e imputada por esa media generan los mismos datos.
>
> (v) Si el alquiler imputado no responde al gasto, la cuota medida tiene pendiente $-\hat w$ y curvatura $+\hat w$ en el logaritmo del gasto, aunque la verdadera sea lineal.

**Cómo se usa.** Tómese una elasticidad verdadera de 0,69, una cuota del 33 % y un método que pierde el 48 % de la covarianza, que son valores parecidos a los que se encontrarán en los inquilinos. La fórmula (9) da $0{,}69\times0{,}52/(1-0{,}48\times0{,}33\times0{,}69)\approx0{,}40$. La vivienda parece mucho más necesaria de lo que es. La segunda parte de (9) hace el camino inverso: con la elasticidad medida y $\lambda$ se recupera la verdadera.

Cada apartado tiene su papel. El (i) es una identidad algebraica, así que siempre se cumple; lo que hay que averiguar con datos es cuánto vale $\lambda$. El (ii) explica de dónde sale: de las diferencias entre hogares de una misma celda, que la media borra. El (iii) da el valor de $\lambda$ a partir del cual un bien que parece necesario no lo es. El (iv) es una advertencia seria. Con los datos de los propietarios no hay forma de averiguar $\lambda$, por grande que sea la muestra, porque una casa que no se ha podido cambiar y una casa mal medida dejan el mismo rastro. Hace falta información de fuera, y aquí se usan tres fuentes: los inquilinos, de los que se conoce el alquiler, lo que los propietarios creen que pagarían y el valor que dan a su casa. Ninguna basta para fijar una cifra, pero juntas acotan un rango. El (v) añade que la imputación también puede doblar la curva de Engel, con lo que imita el efecto de la Proposición 2.

**Qué valor tiene.** La fórmula sirve para cualquier bien que se imputa con medias y convierte una sospecha («la imputación suaviza los datos») en una cifra que se puede calcular, corregir y discutir.

## 3.10. Sexta pregunta: ¿mueve el alquiler las compras de los demás bienes?

Para saber si los propietarios ajustan su vivienda se puede mirar en otro sitio: lo que hacen con el resto de su gasto cuando sube el alquiler.

> **Proposición 6 (precio del alquiler).** Tómense hogares que gastan lo mismo en todo lo que no es vivienda. (i) Si la vivienda está fijada, una subida del alquiler no cambia el reparto de ese gasto entre los demás bienes. (ii) Si la vivienda se elige, sí lo cambia, salvo que sea *separable*, es decir, que cuánta vivienda se consume no influya en cómo se reparte lo demás.

La ventaja es que aquí no entra ningún alquiler imputado, así que el contraste no hereda el problema anterior. El límite es la salvedad de (ii): si nada cambia, puede ser porque la casa está fijada o porque la vivienda es separable del resto. Los inquilinos ayudan a distinguirlo, porque ellos sí eligen cuánta vivienda alquilan. Si el alquiler moviera sus otras compras y no las de los propietarios, la explicación de la vivienda fijada ganaría peso.

## 3.11. Qué añade cada proposición y qué se contrasta

La {{ref:aporte}} separa lo que ya estaba en la literatura de lo que añade este trabajo.

{{rotulo:aporte:Qué añade cada proposición}}

| Proposición | Punto de partida | Qué se añade | Para qué sirve |
|:--|:----|:-----|:-----|
| 1. Clase del bien | Agregación de Engel [@lopez2001] | La clase no depende del denominador, y hay un umbral $s^{*}$ | Saber cuándo una definición convierte un lujo en necesidad |
| 2. Dos presupuestos | LES, Rotterdam y AIDS [@lorenzo1988]; traslación [@pollak1981] | Qué modelos admiten una casa ya pagada y cuáles no | No confundir la dotación con las preferencias |
| 3. Restricciones | Slutsky, homogeneidad y simetría [@lopez2001] | Qué se conserva, qué se rompe al mezclar definiciones y el efecto renta del propietario | Calcular quién se empobrece con una subida |
| 4. Tenencia | Elección conjunta [@king1980; @dubin1984] | Separación exacta en parte intensiva y de composición | Leer una elasticidad agregada |
| 5. Imputación | Error de medida [@lewbel1996]; salarios imputados [@hirsch2004; @bollinger2006] | Fórmula del sesgo, umbral $\lambda^{\circ}$ y resultado de no identificación | Medir y corregir el efecto de imputar |
| 6. Precio del alquiler | Demandas condicionales [@pollak1969] | Un contraste de la vivienda fijada que no usa alquileres imputados | Buscar pruebas fuera del alquiler imputado |

::: {custom-style="Nota"}
*Nota.* Elaboración propia. La relación completa con los trabajos de partida está en la {{ref:trazabilidad}}, en el Anexo C.
:::

De las proposiciones salen diez hipótesis. La {{ref:hipotesis}} indica qué resultado lleva a aceptar cada una, de modo que el lector pueda juzgar si la regla se ha respetado.

{{rotulo:hipotesis:Las hipótesis y cuándo se aceptan}}

| Hipótesis | Sale de | Se acepta si |
|:------|:---|:------|
| **H1.** La elasticidad cambia con la definición | Prop. 1, Cor. 1 | Se rechaza que sea igual en A, B y C en los dos años |
| **H2.** Propietarios e inquilinos tienen elasticidades distintas | Prop. 4 | Se rechaza la igualdad; si solo ocurre en B, se atribuye a la medición |
| **H3.** La composición influye en la cifra del conjunto | Prop. 4 | Se rechaza que sea nula y su signo es estable |
| **H4.** La definición puede cambiar la clase del bien | Prop. 1 | La elasticidad pasa de menor a mayor que uno, y las dos son significativas |
| **H5.** Los demás bienes cambian todos en la misma proporción | Prop. 1 | No se rechaza la igualdad de doce razones |
| **H6.** La curva de Engel no se dobla por las preferencias, sino (a) por mezclar regímenes o (b) por la dotación | Props. 2 y 4 | La curvatura es la que genera cada causa, y el contraste acierta con los inquilinos |
| **H7.** Imputar oculta parte de la relación con los recursos | Prop. 5 | $\lambda>0$ en inquilinos y propietarios, en los dos años |
| **H8.** Los inquilinos cumplen las restricciones de la teoría | Ecuación (1) | No se rechazan, y el contraste podría haberlas rechazado |
| **H9.** El alquiler no mueve las otras compras de los propietarios | Prop. 6 | No se rechaza en propietarios y sí en inquilinos |
| **H10.** Los inquilinos demandan menos vivienda si es más cara | Negatividad | El intervalo de los metros queda bajo cero en las dos comparaciones |

::: {custom-style="Nota"}
*Nota.* Nivel de significación del 5 %. H1 a H6, con la corrección de Holm por contrastes múltiples. Elaboración propia.
:::

H7 es la central. H1 a H6 dicen qué pasa si se cuenta de otra forma, y H8 a H10 comprueban lo que el modelo implica para los precios. No todas tienen el mismo valor como prueba. H1 a H4 estaban en el plan inicial y H5 y H6a se deducen de las proposiciones. H6b, H7, H8 y H9, y la forma de leer H2, se añadieron o precisaron con parte de los resultados a la vista, y son exploratorias. H10 y la corrección de los propietarios se escribieron en el repositorio, con su regla de decisión, antes de estimarlas. El rango de los propietarios y el reparto entre necesidad real y medida se añadieron al final, con los resultados de 2024 y 2025 ya vistos. Por eso se han vuelto a probar, con la predicción escrita antes, en encuestas que no se habían usado (sección 6.3).

# 4. Datos y fuentes

## 4.1. De dónde sale cada dato

Todas las fuentes son oficiales y públicas ({{ref:fuentes}}). Ninguna basta por sí sola. La encuesta de presupuestos dice qué consume cada hogar, pero no cuánto cuesta el alquiler donde vive. Los índices de precios dicen cuánto han subido los alquileres, pero no cuáles son más altos. Los alquileres municipales completan lo que falta.

{{rotulo:fuentes:Fuentes, qué aporta cada una y para qué se usa}}

| Fuente | Qué contiene | Años | Para qué se usa |
|:-----|:-----|:--|:-----|
| Encuesta de Presupuestos Familiares, INE [-@ine2025; -@ine2026datos] | Gasto por productos, ingresos, vivienda y composición de cada hogar | 2024 y 2025 | Elasticidad gasto, tenencia e imputación (Proposiciones 1 a 5) |
| La misma encuesta, ediciones anteriores | Lo mismo, con cambios de clasificación | 2006 a 2025 | Sistema con precios (Proposición 6) y repetición de la 5 |
| Encuesta de Condiciones de Vida, INE [-@ine2020ecv] | Alquiler que pagaría el dueño e ingresos | 2005 a 2020 | Comprobar un supuesto (sección 6.3) |
| Índice de Precios de Consumo, INE [-@ine2026ipc] | Cuánto cambia el precio de cada grupo en cada comunidad | 2006 a 2025 | Precios de los cinco bienes |
| Alquileres municipales, Ministerio de Vivienda [@mivau2026] | Mediana del alquiler y de los metros, de las declaraciones de la renta | 2011 a 2024 | Nivel del alquiler donde vive cada hogar |
| Índice de alquileres con datos fiscales, INE [-@ine2026ipva] | Cuánto cambia el alquiler en cada comunidad | 2011 a 2024 | Comprobación |
| Valor tasado, Ministerio de Vivienda [@mivau2026valor] | Precio medio del metro en cada provincia | 2024 | Comprobar un supuesto (sección 6.3) |

::: {custom-style="Nota"}
*Nota.* Elaboración propia. Las series se descargan con `datos_publicos`, una librería propia que guarda la fuente de cada dato.
:::

## 4.2. La encuesta

La Encuesta de Presupuestos Familiares (EPF) es la fuente principal porque es la única de las consultadas que reúne, para un mismo hogar, lo que gasta, lo que ingresa, si es propietario y el alquiler que se le imputa. Se hace cada año. Primero se sortean secciones censales, que son como barrios pequeños, y dentro de ellas, viviendas; cada hogar colabora dos años seguidos [@ine2022]. Los ficheros no permiten saber qué hogares repiten, así que las dos muestras no son independientes. Por eso cada año se estima por separado, y que un resultado se repita en 2025 se toma como una comprobación útil, no como una segunda prueba independiente.

Se han quitado cuatro hogares cuyo gasto pagado no era positivo. Quedan 19 407 en 2024 y 19 702 en 2025. Con ellos se reproducen las cifras que publica el INE para 2025: un gasto medio de 35 101 euros y un peso de la vivienda del 33,2 % [@ine2026nota]. Es la primera comprobación que debe pasar cualquier trabajo con microdatos.

Antes de estimar se revisaron los ficheros con un programa. Tres hallazgos condicionan lo que sigue:

- **Los ingresos vienen en intervalos.** El dato exacto falta en 12 000 hogares de 2024. Se usa el punto medio del intervalo, que casi todos tienen. La media de 2025 es un 32 % mayor que la de 2024, lo que hace pensar que cambió la forma de recogerlo. No se ha podido confirmar, y por eso no se comparan ingresos de un año con los del otro.
- **Los hogares pesan de forma muy distinta.** Cada uno representa a un número diferente de familias. Contado así, la muestra de 2025 equivale a unos 11 400 hogares, y la de alquiler reducido o cesión, a 729. Este último grupo se incluye en el modelo, pero sus cifras son orientativas.
- **Hasta 2023, un −9 en los metros de la vivienda significa «no consta».** Leído como número daría superficies falsas. Se trata como un dato que falta.

## 4.3. Tres maneras de contar

Las definiciones de la sección 3.4 se construyen con los códigos de gasto de la encuesta. La **A** es el grupo 04 completo: alquileres reales e imputados, mantenimiento, agua, basuras, comunidad y energía. La **B** resta el imputado de la vivienda principal en propiedad (código 04210). La **C** resta todos los imputados (código 042), incluidos los de otras casas a disposición del hogar y los de las cedidas. En las tres se resta lo mismo del gasto en vivienda y del gasto total, como exige la Proposición 3.

La compra de la casa y la devolución de la hipoteca no aparecen en ninguna. La primera es una inversión y la segunda, un ahorro: ninguna es consumo [@ine2022]. En B y en C, lo que le queda a un propietario son sobre todo suministros y mantenimiento. No miden cuánta vivienda consume, sino lo que gasta en ella además de habitarla.

## 4.4. Cómo calcula el INE el alquiler imputado

Que la estadística oficial imputa un alquiler a los propietarios no es una suposición de este trabajo. Lo dice la metodología de la encuesta, que lo define como «el alquiler que sería pagado por el hogar propietario de una vivienda como la que ocupa, si fuera inquilino de la misma» [@ine2022, p. 26]. Sigue en ello las normas europeas de contabilidad nacional.

La forma de calcularlo es decisiva para la Proposición 5. A cada vivienda en propiedad se le asigna «el precio medio de alquiler por metro cuadrado en el estrato al que pertenece» [@ine2022, p. 85]. En concreto, el INE agrupa las viviendas por tamaño y por la calidad de la zona, calcula el precio medio por metro cuadrado de cada grupo, lo multiplica por los metros de cada casa y combina el resultado con lo que el propio hogar cree que pagaría [@ine2022, sec. 14.4]. Es, por tanto, una mezcla de media y opinión.

La metodología no dice cuánto pesa cada parte, pero los datos lo delatan. Quien no da su opinión recibe solo la media, y por eso hay casas de metros distintos con el mismo alquiler por metro hasta el último decimal: ese es el precio de su estrato. Quien sí opina suele hacerlo con cifras redondas. Si se conoce el precio, basta probar pesos hasta que las opiniones que resultan al despejar sean redondas.

{{figura:grafico_peso:El peso de la opinión del hogar en el alquiler imputado:Para cada peso posible, parte de los propietarios cuya opinión, al despejarla, es un múltiplo exacto de 50 euros. Elaboración propia con microdatos de la EPF (INE, 2025, 2026a).}}

La {{ref:grafico_peso}} señala un solo valor. Con un 30 %, siete de cada diez propietarios resultan haber contestado un múltiplo exacto de 50 euros. Con cualquier otro peso no llegan al 0,5 %. El alquiler oficial se compone, pues, de un **70 % del precio medio de su estrato y un 30 % de la opinión del hogar**. Con esa regla aparecen además los dieciocho precios que describe la metodología, tres tamaños por seis zonas ({{ref:metodo_ine}}), y se separan las dos partes en el 85 % de los propietarios de 2024 y el 86 % de los de 2025. En los demás no encaja ninguna combinación, y se dejan fuera cuando hace falta la separación. Es una deducción de este trabajo y no un dato publicado, así que convendría que el INE la confirmara.

Hay un segundo hallazgo. El peso del 30 % reaparece en las nueve encuestas de 2007 a 2015, pero no en las de 2016 a 2023. En esos ocho años, entre el {{otras_encuestas:2022:Método:solo_media|%|0}} y el {{otras_encuestas:2023:Método:solo_media|%|0}} % de los propietarios tiene un alquiler por metro idéntico al de casas de otros tamaños, frente a poco más de un tercio en los demás ({{ref:encuestas}}). Es lo que se vería si todos hubieran recibido solo la media. La metodología de esos años dice, sin embargo, que se combinan las dos cosas [@ine2016; @ine2022]. No se sabe a qué se debe. Quien compare años debería tenerlo en cuenta, y aquí servirá de prueba.

La encuesta ofrece otro dato valioso: cuánto cree el propietario que vale su casa. En 2025 responden {{imputacion_valor.responden:2025:Propiedad sin hipoteca:ine|%|0}} de cada cien propietarios sin hipoteca y {{imputacion_valor.responden:2025:Propiedad con hipoteca:ine|%|0}} de cada cien con ella. Es otra fuente externa para los propietarios, además de su opinión sobre el alquiler.

## 4.5. Una primera mirada

{{tabla:descriptivos}}

La {{ref:descriptivos}} ya anuncia el problema. Con la definición A, los propietarios sin hipoteca dedican a vivienda el 39,8 % de su gasto, más que nadie salvo quienes tienen un alquiler reducido o cedido. Sin el imputado de su casa, el 16,8 %. En los inquilinos la cifra no se mueve. También se ve que no son hogares comparables: los propietarios sin hipoteca son mayores y tienen casas más grandes. Por eso las estimaciones tendrán en cuenta esas características.

La {{ref:grafico_curvas_engel}} dibuja las curvas de Engel sin ningún modelo por medio. La de los inquilinos es casi una recta, como pide el AIDS. Las de los propietarios con la definición A se doblan. La Proposición 2 y la 5 dan dos razones distintas para esa forma, y en la sección 6.2 se verá si se pueden separar.

{{figura:grafico_curvas_engel:Curvas de Engel de la vivienda por régimen de tenencia, 2025:Cada punto es la media de un 5 % de los hogares del régimen. Las líneas son ajustes cuadráticos ponderados, sin controles. El gasto de cada curva es el de su definición y está en escala logarítmica. Elaboración propia con microdatos de la EPF (INE, 2026a).}}

## 4.6. El precio del alquiler

Para estudiar los precios se usan dos medidas, porque cada una falla donde la otra acierta.

El **IPC** cubre veinte años y todos los bienes. Permite estimar el sistema completo con cinco grupos que conservan su código a lo largo del tiempo: vivienda (alquiler real e imputado), energía, alimentos, transporte y el resto. Pero mide cambios y no niveles: no dice que Madrid sea más caro que Extremadura. Además, sigue todos los contratos en vigor y se mueve despacio. El plan era usar solo de 2016 a 2025. En esos años el alquiler apenas cambió de forma distinta entre comunidades, y las estimaciones eran inservibles, así que se amplió la muestra después de verlo. Se dice aquí porque es una decisión tomada con los datos delante, y la versión corta se conserva en la {{ref:precios_variantes}}.

Los **alquileres municipales** del Ministerio dan el nivel. La encuesta, para proteger el anonimato, no dice en qué municipio vive cada hogar, pero sí su comunidad y el tamaño del municipio en cinco tramos. Los alquileres por metro se han agrupado con ese mismo detalle en 74 zonas. Cada una cuenta siempre los mismos municipios con el mismo peso, para que lo que cambie sea el precio y no la lista de municipios. La {{ref:grafico_zonas}} muestra cuánta variación hay: en 2024 el alquiler iba de menos de 3 euros por metro en los municipios pequeños de Extremadura a 12 en los grandes de Madrid. Hay grandes diferencias también dentro de una misma comunidad, y son las que se aprovecharán para estimar.

{{figura:grafico_zonas:El alquiler por metro según la comunidad y el tamaño del municipio, 2024:Media geométrica de las medianas municipales de cada zona. Navarra y el País Vasco no tienen la serie completa desde 2011 y solo se usan en el análisis de los propietarios. Elaboración propia con datos del Ministerio de Vivienda y Agenda Urbana (2026).}}

# 5. Cómo se contrasta

Esta sección explica qué se estima para responder a cada pregunta y por qué se hace así. La {{ref:metodo}} sirve de guía.

{{rotulo:metodo:Qué se quiere saber y con qué método}}

| Pregunta | Qué se estima | Por qué este método | Qué supone |
|:----|:-----|:-----|:-----|
| ¿Es recta la curva de Engel? ¿Se cumple el AIDS? | Cuota según el logaritmo del gasto, para trece bienes | Es la ecuación (1) con precios fijos | Que las características observadas recogen lo que diferencia a los hogares |
| ¿Cuánto pesa la mezcla de propietarios e inquilinos? | Logit multinomial de tenencia y gasto de cada régimen | Es la Proposición 4 llevada a los datos | Que el gasto no cambia con el régimen elegido |
| ¿Cuánto se pierde al imputar? | $\lambda$ en los inquilinos, con cinco métodos y con el del INE | En ellos se conoce el alquiler verdadero | En el del INE, que la zona del inquilino se puede predecir |
| ¿Cuál es la elasticidad de los propietarios? | Se corrige el dato del INE y se repite con la opinión del hogar, el alquiler de la zona y el valor declarado | Son cuatro medidas con defectos distintos | Según la medida: que el hogar valora bien su casa, o que se pierde lo mismo que en inquilinos parecidos |
| ¿Baja la demanda con el precio? | Metros y alquiler por metro según el precio de la zona | Separa la cantidad del precio | Que la zona no recoge otras diferencias |

::: {custom-style="Nota"}
*Nota.* Elaboración propia.
:::

## 5.1. Lo que se puede saber y lo que no

Los datos comparan hogares distintos en un mismo momento. Dicen cómo es la vivienda de quien ingresa más frente a la de quien ingresa menos, no qué haría un hogar concreto si le subieran el sueldo. Para lo segundo haría falta que los ingresos variaran por azar, y no lo hacen: dependen de la edad, los estudios o la riqueza familiar, que influyen también en la vivienda. Por eso las elasticidades de este artículo son **descriptivas**. Cuando se escribe que la vivienda «crece» con los ingresos se está comparando hogares.

Hay una excepción. Cuando a los mismos inquilinos se les cambia el alquiler que pagan por una media, todo lo demás permanece igual: los hogares, sus ingresos y el resto de su gasto. La diferencia que aparece solo puede deberse a la imputación. En ese caso sí se puede hablar de un efecto causal, aunque sea sobre la medida y no sobre la conducta.

## 5.2. Las curvas de Engel

Para cada definición y cada régimen se estima la ecuación (1) con los precios fijos:

$$w_i = \alpha + \beta\ln x_i + \delta'Z_i + u_i. \qquad (11)$$

$Z$ incluye el tamaño del hogar, los menores, los ocupados, la edad y su cuadrado, el sexo, los estudios y la actividad del sustentador principal, la comunidad autónoma y el tamaño del municipio. Son rasgos que influyen en la vivienda y también en el gasto; sin ellos, $\beta$ recogería parte de su efecto. Los metros de la casa no se incluyen a propósito, porque son parte de lo que se quiere explicar. El gasto se divide por unidades de consumo, la escala que usa el INE para comparar hogares de distinto tamaño. Para saber si la curva se dobla se añade el cuadrado del logaritmo, que es lo que distingue al QUAIDS del AIDS.

Esta ecuación tiene un defecto conocido. El gasto en vivienda forma parte del gasto total, así que cualquier error o compra ocasional aparece a los dos lados [@summers1959; @hausman1995]. La respuesta habitual es usar los ingresos como instrumento del gasto. Es un buen predictor (el menor estadístico *F* de los tres regímenes principales en 2025 es {{comprobaciones:2025:primera_etapa:Alquiler:C:F|0}}), pero eso no garantiza que sea válido, porque los ingresos también influyen en si se compra o se alquila. Se usa como comprobación.

## 5.3. El modelo con tenencia

La solución que se ha preferido es otra: medir los recursos con una variable que no contenga la vivienda. **Los ingresos son el eje principal.** Con el gasto pagado, Iván parecería más rico que Ana solo porque su alquiler cuenta. Con el gasto total ocurriría algo parecido con quien tiene imputado un alquiler alto. Se dan también los resultados con esos dos ejes, porque la elección cambia algunas conclusiones y el lector debe poder verlo.

El modelo tiene dos partes. Un logit multinomial calcula la probabilidad $p_r$ de cada régimen según los ingresos y las características. Otra ecuación calcula el gasto medio $m_r$ de cada régimen en vivienda y en lo demás. Para esta segunda se usa el estimador de pseudoverosimilitud de Poisson. Santos Silva y Tenreyro [-@santos2006] muestran que es más fiable que la regresión en logaritmos cuando la dispersión cambia con el nivel, y admite gastos iguales a cero, que aquí aparecen en el imputado. El gasto esperado de un hogar con recursos $t$ y su variación son

$$m(t,Z)=\sum_r p_r(t,Z)\,m_r(t,Z), \qquad \frac{\partial m}{\partial t}=\sum_r p_r\frac{\partial m_r}{\partial t}+\sum_r m_r\frac{\partial p_r}{\partial t}. \qquad (12)$$

El primer sumando es la parte intensiva y el segundo, la composición. La elasticidad gasto se obtiene al dividir lo que crece la vivienda entre lo que crece el gasto total, como en (3). Que sea un cociente tiene una ventaja: el error de los ingresos reduce los dos términos y se compensa en parte.

## 5.4. Medir lo que se pierde al imputar

**Con los inquilinos** se hace como si no se conociera su alquiler. Se les imputa con cinco métodos de dificultad creciente, y después con el del INE, y se compara el resultado con el alquiler que pagan. De ahí salen $\lambda$ y las dos elasticidades. Es la única parte de la muestra en la que se puede comprobar el error, y por eso es el centro de la estrategia. Para aplicarles el método del INE falta un dato, la calidad de su zona, que la encuesta no publica. Se predice con los propietarios que tienen casas y características parecidas. La opinión se sustituye por el alquiler verdadero, lo que favorece al INE: se supone que nadie se equivoca al opinar.

Después se usa esa $\lambda$ para **corregir el dato oficial** de los propietarios con la ecuación (9). Exige suponer que el método falla igual en los dos grupos, y es la crítica más seria que se le puede hacer. Se responde de dos maneras. La primera es medir $\lambda$ dando más peso a los inquilinos que más se parecen a los propietarios en edad, tamaño del hogar, estudios, trabajo, ingresos, lugar y tipo de casa. La segunda es poner a prueba la corrección donde se conoce la respuesta: se corrige a un grupo de inquilinos con lo aprendido de los demás y se mira si se acierta.

**Con los propietarios** no hay alquiler verdadero. Además de corregir el dato oficial, se usan tres medidas alternativas, elegidas porque sus defectos son diferentes. La más directa es **su propia opinión**, el alquiler que creen que pagarían, una vez separada del dato del INE. No depende de los inquilinos ni de ninguna media. Su defecto es que quien nunca ha alquilado su casa puede responder pensando en lo que se paga de media en el barrio.

Otra es el **valor que declaran**. Se construye un alquiler proporcional a ese valor y con la misma media por zona que el del INE, de modo que solo cambia el reparto entre hogares. Si un propietario se equivoca al valorar su casa no pasa nada, mientras su error no dependa de sus ingresos. Hay un sesgo que sí se conoce: las casas caras se alquilan por una parte menor de su valor, tanto en Londres [@bracke2015] como, por distritos, en España [@khametshin2024]. Por eso la elasticidad que se obtiene es una **cota superior**, y se repite el cálculo suponiendo que el alquiler crece más despacio que el valor.

La última es el **alquiler de su zona**: los metros de la casa por el precio medio del metro en su zona. Es otra media, pero aquí se sabe cuánta covarianza pierde, porque el mismo método se puede aplicar a los inquilinos. Con esa $\lambda$ y la ecuación (9) se corrige la elasticidad, suponiendo que se pierde lo mismo en los dos grupos.

Las medidas no se promedian. En dos de ellas se puede razonar el signo del sesgo, y por eso sirven de límites: la opinión, de suelo, y el valor declarado, de techo. Las dos corregidas dicen en qué parte del rango es más probable que esté la cifra.

Las reglas se escribieron antes de estimar. En las del alquiler de la zona se hizo un cambio: se multiplica por una constante que iguala su media con la de los inquilinos, porque (9) exige que la imputación acierte en la media. Sin ese cambio, el resultado de los hipotecados de 2024 baja a {{propietarios:2024:Propiedad con hipoteca:corregida_sin_escala}} (IC del 95 % {{propietarios:2024:Propiedad con hipoteca:corregida_sin_escala|intervalo}}).

## 5.5. El precio y la cantidad

Lo que paga un inquilino es un precio por una cantidad. Si solo se observa el total, una subida del 10 % con la misma casa y una casa un 10 % mayor parecen lo mismo. La encuesta da los metros, así que se pueden separar. Se explican tres variables en logaritmos: el alquiler por metro que paga, los metros y el producto de los dos. Las explicativas son el alquiler por metro de su zona, el gasto del hogar (instrumentado con los ingresos) y sus características.

La respuesta de los metros es la que mide la demanda. La del alquiler por metro sirve de control de calidad: si el precio de la zona se ha asignado bien, debe ser próxima a uno.

Se hacen dos comparaciones, y conviene entender en qué se distinguen. **Entre zonas** se comparan municipios grandes y pequeños de una misma comunidad en el mismo año. Hay mucha variación, pero un sitio más caro también puede ser un sitio mejor. **En el tiempo** se compara cada zona consigo misma en años distintos. Así se descarta todo lo que no cambia en una zona, a costa de quedarse con muy poca variación. Si las dos coinciden, la conclusión es más creíble.

Con esos precios se estima además el AIDS completo de cinco bienes. Como el índice $a(p)$ depende de los propios parámetros, se resuelve por pasos hasta que dejan de cambiar, según proponen Blundell y Robin [-@blundell1999]. La homogeneidad y la simetría primero se contrastan y solo después se imponen: imponerlas desde el principio impediría saber si se cumplen.

## 5.6. La incertidumbre

Los intervalos de confianza se obtienen por *bootstrap*: se vuelve a sortear la muestra cientos de veces dentro de cada comunidad y tamaño de municipio, y se repite todo el cálculo en cada una. Se ha elegido porque la mayoría de las cifras combinan varias estimaciones (el logit, los gastos, la $\lambda$) y no hay una fórmula sencilla para su error. Como los microdatos no indican la sección censal, los intervalos son aproximados y probablemente algo cortos.

En los modelos con precios se procede de otro modo. Los hogares de una comunidad comparten precios, de manera que hay miles de hogares pero solo diecisiete comunidades (quince con los alquileres municipales) de las que aprender. Los errores se calculan quitando una comunidad cada vez (*jackknife*) y los contrastes se ajustan a ese número pequeño, siguiendo las recomendaciones de Cameron y Miller [-@cameron2015]. Ignorarlo daría una precisión falsa.

# 6. Resultados

## 6.1. ¿Es la vivienda un bien necesario para quien la paga?

**Sí.** Entre los inquilinos la elasticidad gasto es {{tenencia:2025:niveles:ingresos:Agregada:Alquiler:elasticidad_A}} en 2025 (IC del 95 % {{tenencia:2025:niveles:ingresos:Agregada:Alquiler:elasticidad_A|intervalo}}) y {{tenencia:2024:niveles:ingresos:Agregada:Alquiler:elasticidad_A}} en 2024. Los intervalos quedan lejos de uno. Un inquilino con un gasto un 10 % mayor que otro dedica a vivienda cerca de un 7 % más, y su peso en el presupuesto es menor.

Es el resultado más sólido del trabajo por dos motivos. No contiene alquileres imputados. Y se repite con otros datos y otro método: el AIDS con precios, que usa veinte años de encuestas, da {{precios_elasticidades:Principal:gasto:alquiler}} (IC del 95 % {{precios_elasticidades:Principal:gasto:alquiler|intervalo}}). Coincide además con los dos tercios de Albouy et al. [-@albouy2016] y con el 0,75 de Finlay y Williams [-@finlay2025], obtenidos también con inquilinos.

El AIDS describe bien a este grupo. Al añadir un término cuadrático no aparece ninguna curvatura ({{imputacion_inquilinos:2025:Verdadero:A_datos|con_intervalo|3}} en 2025), como predecía la Proposición 2 para quien no posee su casa. En el conjunto de los hogares, la curva del AIDS se ajusta mejor que la del LES y el Rotterdam con las tres definiciones ({{ref:formas}}).

En el conjunto de la cesta, y con la definición oficial, la vivienda es junto con las comunicaciones el bien más necesario de los trece que se han estimado ({{ref:grafico_sistema}}, en el Anexo B.1).

## 6.2. ¿Cuánto de esa necesidad es solo medida?

Este es el contraste central de la Proposición 5. Se toma a los inquilinos, se olvida por un momento lo que pagan y se les imputa un alquiler como si fueran propietarios.

{{tabla:lambda}}

La {{ref:lambda}} da la respuesta. Imputar la media de la zona borra dos tercios de la relación entre alquiler e ingresos. Tener en cuenta los metros, o incluso el tipo de edificio, la antigüedad y las habitaciones, deja la pérdida cerca de la mitad. Mezclar a partes iguales la media con el alquiler verdadero la reduce a {{imputacion_lambda:2025:Precio medio por m² y declarado:lambda}}. La elasticidad, que en realidad es {{imputacion_lambda:2025:Media de la zona:verdadera}}, se mediría entre {{imputacion_lambda:2025:Media de la zona:imputada}} y {{imputacion_lambda:2025:Precio medio por m² y declarado:imputada}}.

¿Por qué se pierde tanto, incluso usando muchas características de la casa? Porque dos pisos con los mismos metros y en la misma zona pueden ser muy distintos en cosas que la encuesta no recoge, y quien ingresa más vive en el mejor. Es el mismo efecto que Diamond y Diamond [-@diamond2024] encuentran en Estados Unidos, donde el modelo sobrestima el alquiler de las casas baratas y subestima el de las caras. Más adelante se verá una confirmación directa (sección 6.6): más de la mitad de lo que un hogar gasta de más en alquiler al crecer su presupuesto va a pagar un metro más caro, y no más metros.

**¿Y el método del INE?** Con la regla deducida en la sección 4.4 se puede simular. No es un dato oficial: el INE no la ha confirmado, y la zona de cada inquilino se ha tenido que predecir. Aplicado a los inquilinos, pierde un {{imputacion_oficial:2024:Alquiler:lambda_hogar|%|0}} % de la covarianza en 2024 y un {{imputacion_oficial:2025:Alquiler:lambda_hogar|%|0}} % en 2025 (IC del 95 % {{imputacion_oficial:2025:Alquiler:lambda_hogar|intervalo}}), y rebaja la elasticidad de {{imputacion_oficial:2025:Alquiler:verdadera}} a {{imputacion_oficial:2025:Alquiler:medida_hogar}}. Es mejor que cualquiera de las medias y peor que la mezcla a partes iguales, como corresponde a un método que da a la opinión un peso del 30 %.

**Lo es y lo parece.** Aquí se puede contestar a la pregunta del trabajo con una cifra. A un bien le falta más para llegar a una elasticidad de uno cuanto más necesario es. Con ese método, a la vivienda de los inquilinos le faltarían {{niveles:2025:Alquiler:peso:30|falta}} puntos. En realidad le faltan {{niveles:2025:Alquiler:verdadera:0|falta}}. La diferencia, un {{niveles:2025:Alquiler:parte_medida:0|%|0}} % de la necesidad aparente (IC del 95 % {{niveles:2025:Alquiler:parte_medida:0|intervalo|%|0}}), no está en los hogares: la pone la forma de medir. En 2024 es un {{niveles:2024:Alquiler:parte_medida:0|%|0}} %. Casi dos tercios son reales y algo más de un tercio, medida.

**¿Sirve $\lambda$ para corregir?** Se han hecho dieciséis grupos de inquilinos por edad, tamaño del hogar, tipo y tamaño de casa, municipio e ingresos. A cada uno se le ha corregido la elasticidad con la $\lambda$ de los demás, sin mirar la suya. El error medio baja de {{imputacion_oficial:2024:Prueba:error_medida}} a {{imputacion_oficial:2024:Prueba:error_corregida}} en 2024 y de {{imputacion_oficial:2025:Prueba:error_medida}} a {{imputacion_oficial:2025:Prueba:error_corregida}} en 2025 ({{ref:prueba}}). La corrección no es exacta, pero deja el resultado más cerca de la verdad. En algunos grupos se pasa o empeora.

{{figura:grafico_imputacion:Efecto de la imputación sobre la elasticidad:A la izquierda, inquilinos de 2025: la línea es la ecuación (9) y los puntos, las elasticidades recalculadas con cada imputación. A la derecha, propietarios: elasticidad con el alquiler del INE y con uno proporcional al valor declarado, con intervalos del 95 % por bootstrap. Elaboración propia con microdatos de la EPF (INE, 2025, 2026a).}}

**La imputación también dobla la curva.** Al cambiar el alquiler de cada inquilino por la media de su celda, su curva de Engel, que era recta, adquiere una curvatura de {{imputacion_inquilinos:2025:Media de la celda:A_datos|con_intervalo|3}}, parecida a la de los propietarios. Esa curvatura podría venir, pues, de una casa que no han podido ajustar (Proposición 2) o de la forma de imputar (Proposición 5), y los datos no permiten elegir. **H6b queda sin resolver**, y la mezcla de regímenes (H6a) se rechaza en 2025. El Anexo B.2 cuenta el contraste completo, incluida la prueba que lo invalidó.

## 6.3. ¿Y para los propietarios?

Su alquiler verdadero no se conoce, y la Proposición 5 (iv) demuestra que con sus datos no se puede deducir. Pero se puede preguntar qué valores son compatibles con lo que sí se sabe. Es la idea de la identificación parcial [@manski2003; @tamer2010]: cuanto más débil es el supuesto, más ancho es el intervalo y más creíble la conclusión. Aquí no se pone cifra al error de los hogares. Solo se supone **hacia dónde va**, y los supuestos se añaden de uno en uno.

{{tabla:escalera}}

Si solo se admite que el alquiler está entre dos porcentajes razonables del valor, cabe casi cualquier respuesta (primera fila de la {{ref:escalera}}). Todo lo que se puede decir de los propietarios sale de los tres supuestos siguientes, así que se han buscado pruebas en España, con reglas escritas antes de calcular ({{ref:supuestos}}).

- **La media oculta relación con los ingresos.** Es el más firme. En los inquilinos, donde se puede comprobar, ha ocurrido en las diecinueve encuestas de 2007 a 2025.
- **Quien más ingresa no exagera más el alquiler de su casa.** Da el **suelo**, que es la opinión del hogar. En Estados Unidos el error no depende de la casa ni del dueño [@kiel1999], y en Israel se sobrevaloran más las casas de los barrios baratos [@koblyakova2022; @tursinai2020]. Es delicado: bastaría con que al doblarse los ingresos el hogar exagerara un {{supuestos:2025:escalera:Propiedad sin hipoteca:exageracion|%|0}} o un {{supuestos:2024:escalera:Propiedad sin hipoteca:exageracion|%|0}} % más para que el suelo bajara hasta el dato oficial. La EPF no lo aclara, así que se ha acudido a la Encuesta de Condiciones de Vida [@ine2020ecv], que pregunta a los dueños cuánto pagarían de alquiler. Si al doblarse los ingresos se compara esa opinión con lo que pagan los inquilinos de casas parecidas, la diferencia es de {{condiciones_vida:2008:todos:al_doblar|%}} % {{condiciones_vida:2008:todos:al_doblar|intervalo|%}}: los datos son compatibles con el supuesto y descartan una exageración como la que lo rompería ({{ref:condiciones_vida}}). Hay dos reservas. Esa opinión solo se publica hasta 2020, y se supone que la calidad que no se ve crece con los ingresos igual en los dos grupos.
- **Las casas caras no se alquilan por una parte mayor de su valor.** Da el **techo**, un alquiler proporcional al valor que declara el dueño. El Banco de España calcula que el alquiler anual es el 7,5 % del precio en los distritos con menos renta y el 4,5 % en los de más [@khametshin2024, p. 38]. Entre provincias, un precio un 1 % mayor va con un alquiler un {{supuestos:2024:provincias::k}} % mayor {{supuestos:2024:provincias::k|intervalo}}. Entre las zonas de la encuesta el aumento es de {{supuestos:2024:zonas::k}} en 2024 y {{supuestos:2025:zonas::k}} en 2025, y el primer intervalo incluye el uno. La regla pedía que los dos quedaran por debajo, así que el apoyo es parcial. Si el alquiler creciera tanto como admite el extremo de esos intervalos, un 1,05 %, el techo sin hipoteca de 2025 pasaría de {{supuestos:2025:escalera:Propiedad sin hipoteca:techo}} a {{supuestos:2025:escalera:Propiedad sin hipoteca:techo_alto}}.

Cada límite sostiene una parte de la respuesta. Si falla el suelo, la vivienda sería todavía *más* necesaria, y lo que caería es que el dato oficial lo exagere. Si falla el techo, podría llegar a ser de lujo.

La {{ref:grafico_medidas}} da la respuesta (las cifras, en la {{ref:medidas}}). **Sin hipoteca, la elasticidad está entre {{imputacion_oficial:2024:Propiedad sin hipoteca:opinion}} y {{imputacion_valor:2024:Propiedad sin hipoteca:valor_1.0}} en 2024 y entre {{imputacion_oficial:2025:Propiedad sin hipoteca:opinion}} y {{imputacion_valor:2025:Propiedad sin hipoteca:valor_1.0}} en 2025. Con hipoteca, entre {{imputacion_oficial:2024:Propiedad con hipoteca:opinion}} y {{imputacion_valor:2024:Propiedad con hipoteca:valor_1.0}} y entre {{imputacion_oficial:2025:Propiedad con hipoteca:opinion}} y {{imputacion_valor:2025:Propiedad con hipoteca:valor_1.0}}.** El dato oficial de todos los propietarios queda por debajo del suelo en los cuatro casos, a veces por muy poco. Pero no todos opinan, así que esa comparación mezcla hogares distintos. La que vale, con los mismos, viene más abajo.

{{figura:grafico_medidas:La elasticidad de los propietarios, medida de cinco maneras:Elasticidad gasto de la vivienda con la definición A, según los ingresos. La línea discontinua separa los bienes necesarios (izquierda) de los de lujo. Intervalos del 95 % por bootstrap. Elaboración propia con microdatos de la EPF (INE, 2025, 2026a) y alquileres del Ministerio de Vivienda y Agenda Urbana (2026).}}

**Una estimación dentro del rango.** Es el dato del INE corregido con la $\lambda$ de los inquilinos parecidos, que pierden entre un {{imputacion_oficial:2024:Propiedad sin hipoteca:lambda|%|0}} y un {{imputacion_oficial:2025:Propiedad sin hipoteca:lambda|%|0}} % de la covarianza, algo menos que el conjunto ({{ref:parecidos}}). Da {{imputacion_oficial:2024:Propiedad sin hipoteca:corregida}} y {{imputacion_oficial:2025:Propiedad sin hipoteca:corregida}} sin hipoteca, y {{imputacion_oficial:2024:Propiedad con hipoteca:corregida}} y {{imputacion_oficial:2025:Propiedad con hipoteca:corregida}} con ella. Cae dentro del rango en los cuatro casos, aunque no usa el valor de la casa. La otra corrección, con el alquiler de la zona, se sale por arriba en dos de ellos por unas centésimas.

**¿Se queda corto el dato oficial?** Es la afirmación más firme sobre los propietarios, porque la apoyan dos caminos: su propia opinión y lo que se ve en los inquilinos. En los mismos hogares, mezclar su opinión con la media baja la elasticidad {{imputacion_oficial:2024:Propiedad sin hipoteca:diferencia}} y {{imputacion_oficial:2025:Propiedad sin hipoteca:diferencia}} puntos sin hipoteca, y {{imputacion_oficial:2024:Propiedad con hipoteca:diferencia}} y {{imputacion_oficial:2025:Propiedad con hipoteca:diferencia}} con ella, y los cuatro intervalos excluyen el cero. **H7 se acepta.** Entre un {{niveles:2025:Propiedad con hipoteca:parte_medida:0|%|0}} y un {{niveles:2024:Propiedad sin hipoteca:parte_medida:0|%|0}} % de la necesidad que muestra el dato oficial se debe a la medida, y esa es la cuenta más prudente. Con los inquilinos parecidos sería más de la mitad.

**¿Se repite en otras encuestas?** El rango se propuso con 2024 y 2025 ya vistos, y eso le resta fuerza. Para compensarlo se escribió una predicción y se probó con las encuestas de 2007 a 2023 ({{ref:grafico_encuestas}}).

{{figura:grafico_encuestas:El dato del INE se queda corto también en las encuestas que no se habían usado:Elasticidad gasto de la vivienda con la definición A, según los ingresos. En la zona gris, los microdatos solo contienen la media del estrato y la opinión no se puede separar. Intervalos del 95 % por bootstrap. Elaboración propia con microdatos de la EPF.}}

De 2007 a 2015, la opinión da más elasticidad que el dato oficial en los dieciocho casos, nueve años por dos grupos. Que se repita descarta que fuera cosa de dos años. No prueba que los hogares opinen bien, ni es una confirmación independiente: la opinión es una de las dos partes del dato oficial, y lo que se ve es cuánta relación con los ingresos quita la otra, la media. De media, {{otras_encuestas:2007-2015:Propiedad sin hipoteca:opinion}} frente a {{otras_encuestas:2007-2015:Propiedad sin hipoteca:ine_responde}} sin hipoteca y {{otras_encuestas:2007-2015:Propiedad con hipoteca:opinion}} frente a {{otras_encuestas:2007-2015:Propiedad con hipoteca:ine_responde}} con ella. En los inquilinos ocurre en los diecisiete años: {{otras_encuestas:2007-2023:Alquiler:verdadera}} de verdad y {{otras_encuestas:2007-2023:Alquiler:ine}} con el método del INE.

No todo ha salido como se esperaba. Si entre 2016 y 2023 se dejó de usar la opinión, la elasticidad oficial de los propietarios debería haber bajado esos años sin que cambiaran sus gustos. El cambio es de {{otras_encuestas:escalon:Propiedad sin hipoteca:ine}} y {{otras_encuestas:escalon:Propiedad con hipoteca:ine}} puntos, más que si se usa el mismo método todos los años ({{otras_encuestas:escalon:Propiedad sin hipoteca:solo_media}} y {{otras_encuestas:escalon:Propiedad con hipoteca:solo_media}}), pero los intervalos incluyen el cero. Es el signo previsto y no una confirmación. Tampoco se ha podido repetir el techo, porque esas encuestas no preguntan el valor de la casa.

**¿Y con otros niveles?** Un resultado convence si resiste cambios razonables en lo supuesto [@leamer1985], y conviene decir dónde se rompe [@masten2020]. Se ha probado con siete pesos de la opinión y con cuatro tamaños del error de los hogares ({{ref:niveles}}). Cuanto más pesa la media, menor es la elasticidad que se mide, siempre. Si los hogares perdieran al opinar un 10 % de la relación con los ingresos, la vivienda seguiría siendo necesaria en los cuatro casos, y con un 16 %, en tres. Para llegar a uno haría falta que perdieran entre un {{niveles:2024:Propiedad sin hipoteca:perdida_hasta_uno:0|%|0}} y un {{niveles:2024:Propiedad con hipoteca:perdida_hasta_uno:0|%|0}} %.

**La respuesta.** Va de lo más firme a lo menos:

1. El dato oficial hace que la vivienda de los propietarios parezca más necesaria de lo que es, salvo que quien más ingresa exagere más su alquiler.
2. Con hipoteca, lo más probable es que sea un bien necesario. Todo el rango queda por debajo de uno, aunque el error de la muestra no deja asegurarlo cerca del techo.
3. Sin hipoteca, va de algo necesaria a neutra, es decir, a pesar lo mismo en todos los presupuestos. Los datos no permiten afinar más.
4. Si se cuenta toda la vivienda que consume el hogar, como aquí, en ningún caso se puede decir que sea de lujo: ninguna medida del grupo supera el uno de forma significativa. Al dejar fuera la casa propia la respuesta cambia, y de eso trata la sección 6.5.

**Tres reservas más.** El rango recoge lo que no se sabe sobre el alquiler, y a él hay que añadir el error de la muestra. Las medidas no son pruebas independientes: la opinión forma parte del dato del INE, y la opinión y el valor los da la misma persona. Y cada límite se calcula con los hogares que contestan a esa pregunta, alrededor de tres de cada cuatro o algo más, y no son exactamente los mismos.

## 6.4. ¿A quién afecta el error?

Una elasticidad demasiado baja quiere decir que el alquiler imputado crece menos con los ingresos de lo que debería. Dicho en euros: a unos hogares se les apunta de más y a otros de menos. La {{ref:grafico_quintiles}} compara hogares de características y lugar parecidos que solo se distinguen por sus ingresos.

{{figura:grafico_quintiles:Lo que falta o sobra en el alquiler imputado, según los ingresos, 2025:Euros al año por hogar. Quintiles de los ingresos por unidad de consumo una vez descontado lo que explican las características del hogar y el lugar. En los inquilinos, la diferencia entre lo que pagan y lo que les daría el método del INE. Elaboración propia con microdatos de la EPF (INE, 2025, 2026a).}}

El primer panel es la comprobación. En los inquilinos se sabe lo que pagan, y el método del INE pone unos {{imputacion_oficial:2025:Alquiler:euros_reales_1|abs|-1}} euros al año de más a los que menos ingresan y unos {{imputacion_oficial:2025:Alquiler:euros_reales_5|abs|-1}} de menos a los que más. La corrección predice {{imputacion_oficial:2025:Alquiler:euros_1|abs|-1}} y {{imputacion_oficial:2025:Alquiler:euros_5|abs|-1}}.

En los propietarios sin hipoteca, la corrección indica unos {{imputacion_oficial:2025:Propiedad sin hipoteca:euros_1|abs|-1}} euros de más en el quintil inferior y unos {{imputacion_oficial:2025:Propiedad sin hipoteca:euros_5|abs|-1}} de menos en el superior, y en los hipotecados las cifras son parecidas. Con la opinión del hogar el patrón se repite, con importes menores: de {{imputacion_oficial:2025:Propiedad sin hipoteca:euros_opinion_1|abs|-1}} a {{imputacion_oficial:2025:Propiedad sin hipoteca:euros_opinion_5|abs|-1}} euros sin hipoteca. En 2025, el intervalo de los de abajo incluye el cero con esa medida; el de los de arriba, no.

Los importes son moderados frente a un alquiler imputado medio de más de 8000 euros, y se compensan entre sí, porque la corrección no toca la media. Lo que cambia es el reparto. La estadística oficial hace que los propietarios parezcan más iguales en vivienda de lo que son.

## 6.5. ¿Y si no se contara la casa propia?

Si imputar tiene ese defecto, podría pensarse en no imputar. Sería peor.

{{tabla:central}}

La {{ref:central}} lo muestra. En 2025, la elasticidad del conjunto es {{tenencia:2025:niveles:ingresos:Agregada:A:elasticidad}} con la definición oficial, {{tenencia:2025:niveles:ingresos:Agregada:B:elasticidad}} sin la vivienda principal y {{tenencia:2025:niveles:ingresos:Agregada:C:elasticidad}} sin ningún imputado. La igualdad se rechaza en los dos años (χ²({{hipotesis.gl:H1:2025:ingresos:niveles:Elasticidad igual en A, B y C|0}}) = {{hipotesis.chi2:H1:2025:ingresos:niveles:Elasticidad igual en A, B y C|1}}, {{hipotesis.p_holm:H1:2025:ingresos:niveles:Elasticidad igual en A, B y C|p}} en 2025), así que **H1 se acepta**.

Leídos sin más, esos números dirían que la vivienda es mucho más necesaria de lo que cree el INE. Sería un error, y la tabla muestra por qué. Con la definición A la composición casi no cuenta: aporta {{tenencia:2025:niveles:ingresos:Agregada:A:brecha_composicion}}. Con la B aporta {{tenencia:2025:niveles:ingresos:Agregada:B:brecha_composicion}}, que es casi toda la distancia hasta uno.

El motivo se ve en la {{ref:grafico_probabilidades}}. A medida que suben los ingresos hay más propietarios y menos inquilinos: el alquiler se reduce a la tercera parte entre los hogares más pobres y los más ricos. Si la casa propia no se cuenta, cada hogar que pasa a ser propietario aparece como uno que ha dejado de consumir vivienda. Es el ejemplo de la sección 3.8, ahora con datos reales. **H3 se acepta** con los ingresos.

{{figura:grafico_probabilidades:Probabilidad de cada régimen de tenencia según los recursos, 2025:Logit multinomial ponderado con controles, evaluado para toda la muestra en cada percentil de recursos. Bandas del 95 % por bootstrap. Elaboración propia con microdatos de la EPF (INE, 2026a).}}

Hay una señal clara de que la cifra sin imputar no describe a nadie. En 2025, la elasticidad B del conjunto ({{tenencia:2025:niveles:ingresos:Agregada:B:elasticidad}}) es menor que la de cualquiera de los cuatro regímenes por separado, que va de {{tenencia:2025:niveles:ingresos:Agregada:Alquiler:elasticidad_B}} a {{tenencia:2025:niveles:ingresos:Agregada:Propiedad sin hipoteca:elasticidad_B}}. Una media no puede quedar por debajo de todos los valores que promedia. Si queda, es que no es una media, y eso es lo que dice la Proposición 4: junto al comportamiento está midiendo un cambio en la mezcla.

El efecto se concentra en los hogares con menos ingresos ({{ref:grafico_margenes}}, en el Anexo B.3), que es donde más cambia la tenencia.

{{figura:grafico_regimenes:Elasticidad gasto de la vivienda por régimen y definición, según los ingresos:Las barras son intervalos del 95 % por bootstrap. La línea discontinua separa los bienes necesarios de los de lujo. Elaboración propia con microdatos de la EPF (INE, 2025, 2026a).}}

**La clase del bien también cambia si se deja fuera la casa propia.** Con la definición A, los tres regímenes principales no se distinguen (χ²({{hipotesis.gl:H2:2025:ingresos:niveles:Elasticidad igual en los tres regímenes principales, A|0}}) = {{hipotesis.chi2:H2:2025:ingresos:niveles:Elasticidad igual en los tres regímenes principales, A|1}}, {{hipotesis.p_holm:H2:2025:ingresos:niveles:Elasticidad igual en los tres regímenes principales, A|p}}; {{ref:grafico_regimenes}}). Con la B, la elasticidad de los propietarios sin hipoteca es {{tenencia:2024:niveles:ingresos:Agregada:Propiedad sin hipoteca:elasticidad_B}} en 2024 y {{tenencia:2025:niveles:ingresos:Agregada:Propiedad sin hipoteca:elasticidad_B}} en 2025, y en ambos años se rechaza que sea uno. El mismo gasto pasa de necesario a lujo solo por cómo se cuenta, como anunciaba la Proposición 1. Bastaría con que el imputado fuera el {{tenencia:2025:niveles:ingresos:Agregada:Propiedad sin hipoteca:umbral|%}} % de su vivienda para que volviera a ser necesario, y es el {{tenencia:2025:niveles:ingresos:Agregada:Propiedad sin hipoteca:peso_imputado|%}} %. **H4 se acepta** para este grupo, y **H2** solo con la B, lo que se atribuye a la medición.

No contradice la sección 6.3, porque no se mide lo mismo. Allí se cuenta toda la vivienda que consume el propietario, y no hay pruebas de que sea de lujo. Aquí se quita la casa en la que vive y queda lo demás: suministros, reparaciones y, si las tiene, otras viviendas.

Detrás de ese lujo están las **segundas viviendas**. La definición B conserva su alquiler imputado y la C no; al quitarlo, la elasticidad baja a {{tenencia:2025:niveles:ingresos:Agregada:Propiedad sin hipoteca:elasticidad_C}}. Lo que crece más deprisa que el presupuesto es tener otra casa, no mantener la propia. Este matiz separa el resultado del de Manrique y Ojah [-@manrique2003], que consideraban necesarias las dos. El cambio de clase no aparece si los hogares se ordenan por su gasto en lugar de por sus ingresos, y se debilita cuando todos pesan lo mismo (sección 7).

## 6.6. ¿Qué ocurre cuando sube el alquiler?

Hasta aquí se ha estudiado el gasto. El AIDS también habla de los precios, y con los inquilinos se puede comprobar porque su alquiler se observa. Este apartado resume los resultados; el Anexo B.5 da las tablas.

{{figura:grafico_metros:Lo que paga y lo que ocupa un inquilino, según el alquiler de su zona:Quince grupos de inquilinos, de 2011 a 2024, ordenados por el alquiler de su zona. Las dos variables son la diferencia con lo que se esperaría por las características del hogar, su gasto previsto por los ingresos, su comunidad, el año y el tamaño del municipio. Elaboración propia con microdatos de la EPF (INE, 2025, 2026a) y alquileres del Ministerio de Vivienda y Agenda Urbana (2026).}}

**Se vive en menos espacio donde es más caro.** La {{ref:grafico_metros}} compara a inquilinos parecidos. A la izquierda, lo que pagan por metro sigue casi uno a uno al alquiler de su zona, lo que indica que el precio está bien asignado. A la derecha, los metros bajan: un alquiler un 10 % más caro va con un {{municipios_cantidad:Entre zonas:Metros:precio|abs|x10|1}} % menos de superficie. La elasticidad compensada del AIDS es {{municipios_elasticidades:Entre zonas:hicks_alquiler:alquiler}} al comparar zonas y {{municipios_elasticidades:En el tiempo:hicks_alquiler:alquiler}} al comparar cada zona consigo misma, y en las dos el intervalo queda bajo cero, como exige la teoría ({{ref:cantidad}}). Los metros, en cambio, no bajan de forma significativa en el tiempo, así que **H10** se acepta entre zonas y queda sin confirmar en el tiempo.

**Quien gasta más paga sobre todo calidad.** Cuando el gasto del hogar es un 10 % mayor, los metros son un {{municipios_cantidad:Entre zonas:Metros:gasto|abs|x10|1}} % más y el precio de cada metro, un {{municipios_cantidad:Entre zonas:Alquiler por metro:gasto|abs|x10|1}} % más, dentro de la misma zona. Esa segunda parte es la que borra una imputación por medias, y explica por qué se pierde tanto.

**Una subida empobrece al inquilino y apenas al propietario.** Lo dice la Proposición 3 con cuotas y elasticidades gasto, sin necesidad de observar precios. Si el alquiler sube un 10 %, un inquilino reduce la vivienda que consume en torno a un 1,8 % solo por el efecto renta. A un propietario sin hipoteca le correspondería un 2,3 % si tuviera que pagar su casa; como ya es suya, se queda en un 0,5 % ({{ref:grafico_renta}}). Tratarlo como si pagara su alquiler imputado multiplicaría casi por cinco ese efecto.

**Lo que no se puede decidir.** La homogeneidad y la simetría no se rechazan en los inquilinos ({{municipios_contrastes.p:En el tiempo:Inquilinos:Homogeneidad y simetría|p}} para las dos), pero los precios relativos cambian tan poco que la prueba es débil: **H8** no se rechaza, sin más. No contradice lo que ocurre con las series nacionales de cinco grupos y el modelo de Rotterdam, donde las dos condiciones sí se rechazan cuando se exigen juntas [@gonzalez2026]: son otros datos, otros grupos y otro modelo. Y el alquiler no parece mover las otras compras de los propietarios, como pasaría si no pudieran ajustar su casa, pero tampoco las de los inquilinos, que sí eligen. **H9** queda sin resolver.

## 6.7. Recuento

{{rotulo:balance:Qué se esperaba y qué se ha encontrado}}

| Hipótesis | Resultado | Matiz |
|:----|:---|:------|
| **H1.** Cambia con la definición | Aceptada | El sentido del cambio depende de cómo se ordene a los hogares |
| **H2.** Difiere entre regímenes | Aceptada con la definición B | Con la oficial, y según los ingresos, no se distinguen; puede deberse a la imputación |
| **H3.** Influye la composición | Aceptada con ingresos y con gasto total | Nula si se ordena por el gasto pagado |
| **H4.** Puede cambiar la clase | Aceptada en propietarios sin hipoteca | Solo es de lujo sin contar su casa (B), y se debe a las segundas viviendas |
| **H5.** Los demás bienes cambian igual | Rechazada | El sentido se cumple; la proporción exacta, no |
| **H6.** La curva se dobla (a) por la mezcla o (b) por la dotación | (a) Rechazada en 2025; (b) sin resolver | La imputación basta para doblarla |
| **H7.** Imputar oculta la relación | Aceptada | Con todas las medidas y en 19 encuestas; cuánto, depende del supuesto |
| **H8.** Se cumplen las restricciones | No se rechazan | La prueba es débil |
| **H9.** El alquiler no mueve otras compras | Sin resolver | Tampoco las mueve en los inquilinos |
| **H10.** Demanda decreciente | Aceptada entre zonas | Sin confirmar en el tiempo |

::: {custom-style="Nota"}
*Nota.* Los estadísticos de todos los contrastes están en la carpeta `outputs/tables` del repositorio. Elaboración propia.
:::

Los resultados se repiten en los dos años: ninguna de las dieciocho diferencias entre 2024 y 2025 que se han contrastado es significativa.

# 7. ¿Aguantan los resultados?

Un resultado que depende de una decisión concreta del investigador vale poco. El de los propietarios ya se ha puesto a prueba en la sección 6.3. Aquí se cambian las demás decisiones. Las tablas completas están en el Anexo B, que recoge también un intento fallido de medir el efecto causal del precio con un instrumento (B.7).

**Con qué se ordena a los hogares.** Si los hogares se ordenan por lo que pagan y no por lo que ingresan, el resultado se invierte: quitar la imputación *sube* la elasticidad, de {{tenencia:2025:niveles:monetario:Agregada:A:elasticidad}} a {{tenencia:2025:niveles:monetario:Agregada:B:elasticidad}} ({{ref:tenencia}}). Con ese eje las probabilidades de tenencia son casi planas, porque el alquiler empuja a los inquilinos hacia la derecha, y la composición desaparece. Una elasticidad de la vivienda no significa mucho si no se dice con qué se ha ordenado a los hogares.

**Con el gasto total en lugar de los ingresos.** La forma más habitual del AIDS relaciona la cuota de vivienda con el gasto total del hogar. Con ella, la elasticidad de 2025 es más baja, {{elasticidades:2025:A:lineal:Todos}} en el conjunto y {{elasticidades:2025:A:lineal:Alquiler}} en los inquilinos, y sube a {{elasticidades:2025:A:instrumentada:Todos}} y {{elasticidades:2025:A:instrumentada:Alquiler}} si el gasto se instrumenta con los ingresos ({{ref:elasticidades}}). La vivienda es necesaria para los inquilinos de las tres maneras, pero el tamaño de la elasticidad depende de cómo se midan los recursos.

**Otras formas de estimar.** Se ha repetido el modelo con ocho variantes: sin controles, sin ponderar, con ingresos exactos, sin los hogares con gastos extremos y otras ({{ref:robustez_tenencia}}). La composición sigue siendo negativa y de tamaño parecido en todas. La elasticidad B de los propietarios sin hipoteca se mantiene entre 1,17 y 1,35, siempre con el intervalo por encima de uno.

**El punto más débil.** El paso de necesario a lujo con la definición B depende de a quién se dé más peso. Si se estima con cuotas, donde cada hogar cuenta igual, la elasticidad B de los propietarios sin hipoteca es {{elasticidades:2024:B:instrumentada:Propiedad sin hipoteca}} en 2024 y {{elasticidades:2025:B:instrumentada:Propiedad sin hipoteca}} en 2025, y los dos intervalos incluyen el uno ({{ref:elasticidades}}). El resultado vale para el gasto del grupo, en el que pesan más quienes más gastan y tienen segundas viviendas. No vale para el hogar medio.

**¿Conserva algo el alquiler del INE?** Se ha repartido al azar el alquiler imputado entre propietarios de la misma zona y con casas de tamaño parecido, quinientas veces. El dato real guarda más relación con los ingresos que cualquiera de los repartos ({{ref:intracelda}}). El método del INE, por tanto, conserva parte de la relación, como cabía esperar de uno que da un 30 % del peso a lo que contesta el hogar. Pero conserva cerca de la mitad de la que se ve con el valor declarado.

**¿Y por niveles de ingresos?** Se ha repetido la estimación en cada tercio ({{ref:tercios}}). En los propietarios, con cualquiera de las medidas, la elasticidad del tercio alto es mayor que la del bajo. Con el dato corregido de 2025, sin hipoteca, pasa de {{niveles:2025:Propiedad sin hipoteca:tercio_corregida:1}} a {{niveles:2025:Propiedad sin hipoteca:tercio_corregida:3}}. En los inquilinos ocurre lo mismo. Hay que leerlo con cautela, porque los intervalos son muy anchos y no se ha contrastado la diferencia. El AIDS predice lo contrario para un bien necesario, de modo que es una pista a favor de curvas de Engel que se doblan [@banks1997].

**El modelo de tenencia.** Estimado con cuatro quintas partes de la muestra, el logit acierta el régimen del {{comprobaciones:2025:logit:Todos::acierto_fuera|%}} % de los hogares restantes, frente al {{comprobaciones:2025:logit:Todos::acierto_sin_modelo|%}} % que se acertaría diciendo siempre el más frecuente. En las proporciones, su peor caso son los propietarios sin hipoteca, con un desvío medio de {{comprobaciones:2025:logit:Propiedad sin hipoteca::error_medio|%}} puntos.

# 8. Qué significan estos resultados

**Qué cuestiona este trabajo de la imputación del INE.** Conviene separarlo, porque es la aportación principal y se presta a malentendidos. No se cuestiona que se impute un alquiler: la teoría y las normas de contabilidad lo piden. No hacerlo sería peor, como se vio en la sección 6.5. Tampoco se cuestiona el total del país: una media acierta en la suma, que es para lo que se diseñó el método. Lo que se cuestiona es usar ese dato **hogar a hogar**, para comparar a quien ingresa más con quien ingresa menos. Ahí la media no es neutral. Acerca a todos al centro, y el error guarda relación con los ingresos, que es justo la variable que se estudia. De ahí se siguen tres consecuencias:

- las elasticidades de la vivienda calculadas con el gasto oficial salen demasiado bajas en los propietarios;
- la distancia en consumo de vivienda entre los que más y los que menos ingresan se subestima;
- la diferencia entre propietarios e inquilinos mezcla sus gustos con la forma de medir.

El trabajo sugiere tres mejoras que no exigen preguntar nada nuevo: publicar el peso de la opinión, incluir por separado la media y la opinión en los ficheros, y dar junto a ellas la $\lambda$ que el propio INE puede calcular con sus inquilinos. Convendría también explicar qué cambió entre 2016 y 2023.

**Qué parte es conducta y qué parte es medida.** En los inquilinos, casi dos tercios de la necesidad que mostraría el método oficial, tal como se ha deducido, son reales y algo más de un tercio lo pone la medida. En los propietarios, la medida pone al menos en torno a una cuarta parte, si se cree a los hogares, y puede poner más de la mitad si se parecen a los inquilinos. No hay aquí una prueba de que propietarios e inquilinos tengan gustos distintos, ni tampoco de que los tengan iguales.

**Por qué los trabajos anteriores no coinciden.** La Proposición 5 ayuda a ordenar la literatura de la sección 2.2, pero no la explica entera. Los estudios con el alquiler que declaran los propietarios encuentran valores cercanos a uno, y los que solo usan inquilinos, entre dos tercios y tres cuartos. Aquí, con lo que declaran los propietarios, sale entre 0,76 y 0,86: más que en los inquilinos, como en esos trabajos, pero menos que uno. La medida acorta la distancia entre estudios. Lo que queda puede deberse al país, a los controles o a la forma de medir los recursos.

**Por qué podría ser mayor en los propietarios.** Una casa es también una inversión [@henderson1983]. Quien compra elige a la vez dónde vivir y dónde poner sus ahorros, y las dos cosas crecen con los recursos. Una elasticidad próxima a uno puede reflejar la demanda del activo tanto como la del servicio. El modelo de este artículo toma la casa como dada y no puede separarlas.

**Lo que aporta a la teoría.** El AIDS se suele presentar como una forma flexible que aproxima casi cualquier demanda. Las Proposiciones 2 y 5 señalan un límite que no depende de los datos. Si una parte del consumo se posee, el modelo solo puede cumplirse en uno de los dos presupuestos; y si esa parte se imputa con medias, la curva de Engel se aplana y se dobla sin que cambien las preferencias. Quien encuentre un término cuadrático en un sistema estimado con el gasto oficial debería descartar esas dos causas antes de atribuirlo a los gustos de los hogares.

**Para la política de vivienda.** Una subida general de los alquileres no afecta a todos por igual. Medido por el efecto renta, el golpe para un inquilino es casi cuatro veces mayor que para un propietario sin hipoteca. Cualquier comparación entre hogares debería decir además con qué variable los ordena, porque, como se ha visto, ese detalle puede cambiar el sentido del resultado.

# 9. Limitaciones y futuras líneas de investigación

## 9.1. Qué no permite decir este trabajo

1. **No mide efectos causales sobre la conducta.** Los ingresos, la tenencia y el precio de la zona no varían por azar. Los métodos de Lee y Trost [-@lee1978] o de Dubin y McFadden [-@dubin1984] corrigen la elección de tenencia si existe una variable que influya en ella y no en el gasto. No se ha encontrado ninguna defendible, ni para la tenencia ni para el precio (Anexo B.7).
2. **El alquiler verdadero de los propietarios no se conoce.** Por eso se da un rango, y el rango vale lo que valgan sus supuestos. El del suelo se rompe con una exageración pequeña. Otra encuesta la descarta, pero con datos hasta 2020 y comparando con casas de inquilinos. El del techo lo apoyan las provincias y los distritos, pero no del todo las zonas de la encuesta, y solo se puede calcular con 2024 y 2025. Ninguno de los dos se ha comprobado casa a casa con alquileres de mercado. Los inquilinos, de los que se toma $\lambda$, viven además en casas distintas. Dar más peso a los más parecidos reduce el problema solo en lo que la encuesta recoge.
3. **El método del INE se ha deducido y no confirmado.** El peso del 30 % es muy difícil de atribuir al azar y aparece en once encuestas, pero hay un 15 % de propietarios en los que la regla no encaja, y la zona de los inquilinos se ha tenido que predecir.
4. **El precio se asigna por zona y no por municipio.** Dentro de una misma zona hay lugares muy diferentes, y una zona cara también puede ser mejor.
5. **El modelo es estático.** No incluye el ahorro, el crédito ni los costes de mudanza. Si los ingresos influyen en la tenencia porque dan acceso a una hipoteca, el logit recoge esa barrera y no una preferencia.
6. **Los ingresos y los intervalos son aproximados.** Los primeros vienen en tramos, y no se publica el diseño completo de la muestra.
7. **La búsqueda bibliográfica se hizo en fuentes abiertas.**

## 9.2. Por dónde seguir

De lo más cercano a lo más ambicioso:

- **Confirmar el cálculo con el INE.** Con el código de zona de los inquilinos, que el INE tiene y no publica, $\lambda$ se podría medir sin predecir nada.
- **Comprobar el techo y el suelo casa a casa.** Bastaría con viviendas de las que se conozcan a la vez el precio de venta, el alquiler y la opinión del dueño. Los precios de venta por municipio, que publica el Ministerio, permitirían un paso intermedio.
- **Acceder al municipio o a la sección censal.** El INE facilita ficheros más detallados a investigadores bajo ciertas condiciones [@ineacceso]. Con ellos el precio se asignaría sin promediar y se podría aprovechar una ley que limite los alquileres en unos municipios y no en otros, como la catalana de 2020 [@jofre2023].
- **Seguir a los mismos hogares.** Un panel que recoja a quienes pasan de alquilar a comprar permitiría separar los gustos de las barreras, que es lo que las Proposiciones 4 y 6 dejan abierto.
- **Añadir la riqueza.** Con la Encuesta Financiera de las Familias, del Banco de España, se podría distinguir la casa como lugar donde vivir de la casa como inversión.
- **Llevar la corrección a otros países y otros bienes.** Los países que imputan con medias más toscas deberían mostrar elasticidades más bajas para sus propietarios. Es una predicción que se puede contrastar.

# 10. Conclusiones

¿Es la vivienda un bien necesario, o lo parece? Las dos cosas.

**Lo es para quien la alquila.** Su elasticidad gasto está en torno a 0,7 cuando los recursos se miden con los ingresos, se repite en 2024 y 2025, coincide con lo que se obtiene con veinte años de encuestas y no depende de ninguna imputación.

**Lo parece más de lo que es cuando se imputa con medias.** Si a esos inquilinos se les aplica el método del INE, que según se deduce de los microdatos combina un 70 % de precio medio y un 30 % de opinión del hogar, la elasticidad baja a {{imputacion_oficial:2025:Alquiler:medida_hogar}}. Más de un tercio de esa necesidad es efecto de la medida.

**Para quien la posee, los datos dan un rango.** En 2025, entre {{imputacion_oficial:2025:Propiedad sin hipoteca:opinion}} y {{imputacion_valor:2025:Propiedad sin hipoteca:valor_1.0}} sin hipoteca y entre {{imputacion_oficial:2025:Propiedad con hipoteca:opinion}} y {{imputacion_valor:2025:Propiedad con hipoteca:valor_1.0}} con ella. En los mismos hogares, el dato oficial da {{imputacion_oficial:2025:Propiedad sin hipoteca:diferencia}} y {{imputacion_oficial:2025:Propiedad con hipoteca:diferencia}} puntos menos que la opinión de los dueños, y la diferencia aparece también en las nueve encuestas de 2007 a 2015. Es menos prueba de lo que parece, porque la opinión forma parte del dato oficial. El rango solo supone hacia dónde van los errores, no su tamaño. Con hipoteca, lo más probable es que sea un bien necesario. Sin ella, va de algo necesaria a neutra, y no hay pruebas de que sea de lujo si se cuenta la casa en la que vive. No es una cuestión de tamaño de la muestra: sin observar el alquiler, no se puede dar una sola cifra.

A los propietarios con menos ingresos se les apunta más vivienda de la que consumen, y a los que ingresan más, menos. Imputar un alquiler es correcto y el total no se resiente. Lo que no se debe hacer es leer ese dato hogar a hogar como si fuera lo que cada uno consume.

La teoría que lleva a esas respuestas sale de un solo modelo, el AIDS, al que se añaden una casa que ya se tiene, la elección entre comprar y alquilar y un alquiler que hay que estimar. Se ha podido demostrar que imputar una media rebaja la elasticidad en una cantidad que se puede calcular y corregir; que la clase de un bien depende de qué parte de él se cuenta, y no del denominador; que el AIDS no puede cumplirse a la vez con y sin una casa ya pagada; y que la elasticidad de un país puede ser menor que la de todos sus grupos. Lo primero es lo que tiene más recorrido: cualquiera puede calcular ese error con los inquilinos de su propia encuesta.

Ana e Iván, los vecinos del principio, consumen la misma vivienda. La estadística acierta al contarlo así. Lo que este trabajo añade es que, al pasar de dos vecinos a millones de hogares, la manera de rellenar el alquiler que Ana no paga decide buena parte de lo que creemos saber sobre ella.

# Referencias {.unnumbered}

::: {#refs}
:::

# Anexo A. Demostraciones

**Notación.** Todas las magnitudes son positivas y derivables respecto al eje $t$. $X_d=H_d+z$, $w_d=H_d/X_d$ y $e_K=d\ln K/dt$. La vivienda pagada, $H_d$ sin imputar, y $z$ son los mismos en todas las definiciones.

## A.1. Proposición 1

Al derivar $\ln X_d=\ln(H_d+z)$ se obtiene $e_{X_d}=w_d e_{H_d}+(1-w_d)e_z$. Por la regla de la cadena, $\varepsilon_d=e_{H_d}/e_{X_d}$ si $e_{X_d}\neq0$. Entonces

$$\varepsilon_d-1=\frac{e_{H_d}-w_de_{H_d}-(1-w_d)e_z}{e_{X_d}}=\frac{(1-w_d)(e_{H_d}-e_z)}{e_{X_d}}.$$

(i) Como $1-w_d>0$ y $e_{X_d}>0$, el signo es el de $e_{H_d}-e_z$, y $e_z$ no depende de $d$. (ii) Para otro bien $j$, $\varepsilon_{j,d}=e_{z_j}/e_{X_d}$. La razón entre dos definiciones es $e_{X_A}/e_{X_d}$, la misma para todo $j$. (iii) Con $H_A=H_B+I$ y $s=I/H_A$, $e_{H_A}=(1-s)e_{H_B}+s\,e_I$. Entonces $e_{H_A}<e_z$ equivale a $s(e_{H_B}-e_I)>e_{H_B}-e_z$. El factor de $s$ es positivo por hipótesis, y se llega a (4). $\square$

## A.2. Proposición 2

El texto da la idea. Este es el enunciado completo.

> **Proposición 2 (cierre del AIDS).** Supóngase que la cuota completa cumple $w_A=\alpha+\beta\ln X$ y sea $k=I/M$. Entonces
>
> $$w_{\mathrm{sin}} = (1+k)\,[\alpha+\beta\ln M+\beta\ln(1+k)]-k. \qquad (A1)$$
>
> (i) Si la dotación es proporcional al gasto monetario ($k$ constante), la cuota sin imputar también es lineal en $\ln M$, con pendiente $(1+k)\beta$. (ii) Si la dotación es fija, o afín en $M$ con término independiente distinto de cero, no lo es, salvo en el caso degenerado $\beta=0$, $\alpha=1$. (iii) Lo mismo ocurre en sentido contrario: si el AIDS se cumple en el gasto monetario y la dotación es fija, no se cumple en el gasto completo.
>
> (iv) El resultado depende del modelo. Con una dotación fija, el LES sigue siendo un LES, con las mismas proporciones marginales y una cantidad comprometida $\gamma_h-\bar h$. El Rotterdam conserva las proporciones marginales $\mu_i$, pero sus coeficientes de precios se multiplican por $X/M$ y dejan de ser constantes.

Con una dotación fija, la función de gasto en dinero pasa a ser

$$c_M(u,p) = c(u,p)-p_h\bar h, \qquad (A2)$$

que cumple todavía las condiciones de una función de gasto, pero ya no tiene la forma del AIDS. Es un caso de los sistemas trasladados de Pollak y Wales [-@pollak1981] y Bollino [-@bollino1987], con una cantidad «comprometida» negativa.

**Demostración.** La vivienda sin imputar es $Xw_A-I$. Al dividir por $M$, con $X=(1+k)M$, se obtiene (A1).

(i) Si $k$ es constante, (A1) es $[(1+k)(\alpha+\beta\ln(1+k))-k]+(1+k)\beta\ln M$.

(ii) Sea $I=\phi M+c$, con $\phi\ge0$ y $c\neq0$, y supóngase que $w_{\mathrm{sin}}=a+b\ln M$ en un intervalo. Las dos funciones son analíticas donde $M>0$ y $X>0$, así que la igualdad se extiende a todo $M$ suficientemente grande. Cuando $M\to\infty$, $w_{\mathrm{sin}}-\{(1+\phi)[\alpha+\beta\ln(1+\phi)+\beta\ln M]-\phi\}\to0$, lo que determina $a$ y $b$. Al restar esa parte lineal queda

$$(1+\phi)\beta\ln\!\Big(1+\frac{c}{(1+\phi)M}\Big)+\frac{c}{M}\,(\alpha-1+\beta\ln X)=0.$$

Se multiplica por $M$. El primer término tiende a $\beta c$ y el segundo es $c(\alpha-1+\beta\ln X)$, que no está acotado si $\beta\neq0$. Luego $\beta=0$, y entonces $\alpha=1$: todo el gasto completo sería vivienda.

(iii) Si $w_{\mathrm{sin}}=\alpha+\beta\ln M$, la cuota completa es $[M(\alpha+\beta\ln M)+c]/(M+c)$ con $M=X-c$. Es la misma expresión, con $-c$ en lugar de $c$ y los papeles de $X$ y $M$ cambiados, y se aplica (ii).

(iv) *LES.* Con $p_iq_i=p_i\gamma_i+b_i(X-\sum_jp_j\gamma_j)$ y $X=M+p_h\bar h$, el presupuesto que queda tras las cantidades comprometidas es $M-\sum_jp_j\gamma'_j$, con $\gamma'_h=\gamma_h-\bar h$ y $\gamma'_j=\gamma_j$ para los demás. Restar $p_h\bar h$ del gasto en vivienda da $p_h\gamma'_h+b_h(M-\sum_jp_j\gamma'_j)$, que es un LES con las mismas $b_i$.

*Rotterdam.* Multiplicada por $X$, la ecuación del modelo es $p_i\,dq_i=X\sum_j\theta_{ij}\,d\ln p_j+\mu_i\,(dX-\sum_jq_j\,dp_j)$. Con $\bar h$ fija, $dq^N_i=dq_i$ y $dX=dM+\bar h\,dp_h$, luego $dX-\sum_jq_j\,dp_j=dM-\sum_jq^N_j\,dp_j$: el gasto real varía lo mismo en los dos presupuestos. Al dividir por $M$ se conservan las $\mu_i$, y los coeficientes de precios pasan a ser $\theta_{ij}X/M$, que varían con $M$. $\square$

*Generalización.* A precios dados, cualquier modelo con gasto lineal en el presupuesto, $H=a+bX$, admite toda dotación afín, porque $a+b(M+I)-I$ vuelve a ser lineal en $M$. Es la forma polar de Gorman, a la que pertenece el LES. El argumento de (ii) se extiende al QUAIDS: el término en $c\,(\ln X)^2$ no está acotado y obliga a anular el coeficiente cuadrático.

*Observación.* Fuera de la clase afín hay funciones $k(M)$, definidas de forma implícita por (A1), para las que las dos cuotas son lineales. No corresponden a ninguna dotación con interpretación conocida, y por eso la proposición se enuncia para la clase afín y no como equivalencia general.

*Función de gasto (A2).* El gasto monetario mínimo para alcanzar $u$ cuando se posee $\bar h$ es $\min\{p_h(h-\bar h)+p'q: u(h,q)\ge u\}=c(u,p)-p_h\bar h$. Se resta un término lineal en precios, así que se conservan la concavidad y la homogeneidad de grado uno. Por el lema de Shephard, la demanda compensada neta es $\partial c/\partial p_h-\bar h$. *Rango.* A precios dados, las funciones de gasto de los bienes están generadas por $X$, $X\ln X$ y la constante $p_h\bar h$, que solo aparece en la ecuación de la vivienda. Con $X=M+p_h\bar h$ y al menos tres bienes con parámetros generales, las tres son linealmente independientes.

## A.3. Proposición 3

> **Proposición 3 (restricciones).** Si el propietario puede comprar y vender servicios de vivienda al alquiler $p_h$: (i) las demandas netas $(h-\bar h, q)$ como función de $(p,M)$ cumplen aditividad y homogeneidad y tienen la misma matriz de Slutsky que las completas, simétrica y semidefinida negativa; (ii) si se combinan las cantidades completas con el gasto monetario, el gasto suma $(M+I)/M>1$ y la matriz de Slutsky deja de ser simétrica, con asimetría
>
> $$\tilde S_{ij}-\tilde S_{ji}=\bar h_j\,\frac{\partial q_i}{\partial M}-\bar h_i\,\frac{\partial q_j}{\partial M}. \qquad (A3)$$
>
> (iii) El efecto renta de una subida del alquiler sobre la vivienda consumida es $-(w-w_I)\,\varepsilon$, donde $w_I=I/X$.

**Demostración.** Sean $q_i(p,X)$ las demandas completas, $\bar h$ el vector de dotaciones (nulo salvo en la vivienda) y $q^N_i(p,M)=q_i(p,M+p'\bar h)-\bar h_i$ las netas.

(i) $p'q^N=X-p'\bar h=M$. Si $p$ y $M$ se multiplican por un mismo número, también lo hace $X$, y $q$ no cambia. Al derivar, $\partial q^N_i/\partial p_j=\partial q_i/\partial p_j+\bar h_j\,\partial q_i/\partial X$. El término de Slutsky de las netas es

$$\frac{\partial q^N_i}{\partial p_j}+q^N_j\frac{\partial q^N_i}{\partial M}=\frac{\partial q_i}{\partial p_j}+\bar h_j\frac{\partial q_i}{\partial X}+(q_j-\bar h_j)\frac{\partial q_i}{\partial X}=S_{ij}.$$

(ii) Si se compensa con las cantidades completas, $\tilde S_{ij}=S_{ij}+\bar h_j\,\partial q_i/\partial M$. Al restar la traspuesta y usar la simetría de $S$ se llega a (A3). El gasto suma $p'q/M=(M+I)/M$.

(iii) De (i) con $i=j=h$, $\partial h/\partial p_h|_M=S_{hh}-(h-\bar h)\,\partial h/\partial X$. Al multiplicar por $p_h/h$, el segundo término es $-[p_h(h-\bar h)/X]\,\varepsilon_h=-(w-w_I)\varepsilon_h$. Si $h=\bar h$, se anula. $\square$

*Vivienda racionada.* Si $h=\bar h$ está fijada y la utilidad es $U(\bar h,\varphi(q))$, el hogar maximiza $\varphi(q)$ sujeto a $p'q=M$, y las demandas condicionales dependen solo de $(p,M)$. Si $\varphi$ da lugar a un AIDS, este se cumple en $M$ para los bienes no fijados, incluidos los suministros y demás gastos pagados del grupo 04.

## A.4. Proposición 4

La identidad de Roy aplicada a (5) no contiene $\mu_r$ ni $\xi_r$, y da las cuotas de (1) con los parámetros del régimen. Con $\xi_r$ de valor extremo, $p_r=\exp(V_r/\kappa)/\sum_j\exp(V_j/\kappa)$ y $\partial(V_r/\kappa)/\partial\ln x=1/(\kappa b_r)=\theta_r$. Por tanto, $dp_r/d\ln x=p_r(\theta_r-\bar\theta)$, con $\bar\theta=\sum_r p_r\theta_r$, y

$$\frac{dW}{d\ln x}=\sum_r p_r\beta_r+\sum_r p_r(\theta_r-\bar\theta)w_r=\mathrm{E}_p[\beta]+\mathrm{Cov}_p(\theta,w).$$

Como $xW$ es el gasto medio en vivienda, su elasticidad es $1+(dW/d\ln x)/W$. Para la curvatura, $d\,\mathrm{E}_p[\beta]/d\ln x=\mathrm{Cov}_p(\theta,\beta)$. La derivada de $\mathrm{Cov}_p(\theta,w)$ es $\mathrm{Cov}_p(\theta,\beta)+\mathrm{E}_p[(\theta-\bar\theta)^2w]-\mathrm{Var}_p(\theta)W$, y los dos últimos términos son $\mathrm{E}_p[(\theta-\bar\theta)^2(w-W)]$. $\square$

La estimación promedia además sobre las características $Z$ de los hogares, con la misma linealidad.

## A.5. Corolario 1

De $H_A=H_d+I$ resulta $e_{H_A}=(1-s)e_{H_d}+s\,e_I$. Para cualquier componente $K=\sum_r p_rK_r$, $e_K=W_K+C_K$, con $W_K=\sum_r p_r\dot K_r/K$ y $C_K=\sum_r\dot p_rK_r/K$. Al sustituir se obtiene (7). $\square$

## A.6. Proposición 5

(i) Sea $d=h-\hat h$, con $\mathrm{E}[d]=0$. La vivienda y el gasto medidos son $\hat H=H-d$ y $\hat X=X-d$, con las mismas medias que $H$ y $X$. Por (8), $\mathrm{E}[\hat H\tilde t]=(1-\lambda)\,\mathrm{E}[H\tilde t]$ y $\mathrm{E}[\hat X\tilde t]=\mathrm{E}[X\tilde t]-\lambda\,\mathrm{E}[H\tilde t]$. De la definición de $\varepsilon$ se sigue $\mathrm{E}[H\tilde t]=w\varepsilon\,\mathrm{E}[X\tilde t]$. Al dividir se obtiene la primera parte de (9), y al despejar, la segunda. La derivada es $\partial\hat\varepsilon/\partial\lambda=-\varepsilon(1-w\varepsilon)/(1-\lambda w\varepsilon)^2$, negativa si $w\varepsilon<1$.

(ii) Si $\hat h=\mathrm{E}[h\mid G]$, entonces $\mathrm{E}[(h-\hat h)\tilde t]=\mathrm{E}\big[\mathrm{E}[(h-\mathrm{E}[h\mid G])\,\tilde t\mid G]\big]=\mathrm{E}[\mathrm{Cov}(h,\tilde t\mid G)]$. Con $\omega h+(1-\omega)\hat h$, la diferencia con $h$ es $(1-\omega)(h-\hat h)$.

(iii) Como $\hat\varepsilon<1$ y $w<1$, $1-w\hat\varepsilon>0$. El denominador de $\varepsilon$ en (9) es positivo, porque $\lambda<1$. Entonces $\varepsilon>1$ equivale a $\hat\varepsilon>1-\lambda(1-w\hat\varepsilon)$, que es (10).

(iv) Sea $\hat h>0$ constante en cada celda y $g(\tilde t,G)$ una función acotada con $\mathrm{E}[g\mid G]=0$ y creciente en $\tilde t$. Para todo $a\ge0$ con $a|g|<1$, el alquiler $h_a=\hat h\,(1+a\,g)$ es positivo y su media en cada celda es $\hat h$. Todos generan los mismos datos observados, pero $\mathrm{E}[(h_a-\hat h)\tilde t]=a\,\mathrm{E}[\hat h\,\mathrm{Cov}(g,\tilde t\mid G)]$ crece con $a$, y con él $\lambda$. El caso $a=0$ es el de una vivienda racionada en la media de la celda.

(v) Si $\hat H$ no varía con $\ln\hat X$, $\hat w=\hat H e^{-\ln\hat X}$, cuyas derivadas primera y segunda son $-\hat w$ y $\hat w$. En general, con $\rho=d\ln H/d\ln X$, $dw/d\ln X=w(\rho-1)$ y $d^2w/d(\ln X)^2=w\,[(\rho-1)^2+\rho']$. La cuota es lineal solo si $\rho'=-(\rho-1)^2$, como ocurre en el AIDS. $\square$

*Observación.* En (iv), las cotas que se obtienen al recorrer todas las $h$ posibles son demasiado amplias para ser útiles. Por eso se recurre a dos fuentes de información externas y no a cotas de identificación parcial.

## A.7. Proposición 6

Sea $M_z$ lo gastado en todo lo que no es vivienda, $s_i$ la parte del bien $i$ en ese gasto, $\eta_i$ su elasticidad respecto a $M_z$ y $\kappa_i$ lo que cambia la cantidad de $i$ cuando el alquiler sube un 1 % sin que cambie $M_z$.

> **Proposición 6 (precio del alquiler).** (i) Si la vivienda está fijada, $\kappa_i=0$ para todos los demás bienes, sean o no separables de ella. (ii) Si la vivienda se elige,
>
> $$\kappa_i=e_{ih}-\eta_i\sum_j s_j\,e_{jh}, \qquad (A4)$$
>
> y el resultado es el mismo con elasticidades de Marshall, compensadas o netas de dotación. No depende, por tanto, de si la vivienda es propia o alquilada. (iii) En ese caso, $\kappa_i=0$ para todo $i$ si y solo si los demás bienes cumplen la condición de separabilidad débil respecto a la vivienda, $S_{ih}=\mu\,\partial q_i/\partial X$ con el mismo $\mu$ para todos.

Lo que sí distingue a los dos grupos es el efecto renta:

$$e^N_{ih}=e^{*}_{ih}-(w_h-w_I)\,\varepsilon_i, \qquad (A5)$$

que extiende la Proposición 3 a todos los bienes. Con las mismas preferencias, un inquilino recorta cada bien $w_h\varepsilon_i$ más que un propietario que consume justo la casa que posee.

**Demostración.** (i) Con $h=\bar h$ fijada, el hogar maximiza $U(\bar h,q)$ sujeto a $p'q=M_z$. El alquiler no aparece en el problema, así que $q_i(p,M_z,\bar h)$ no depende de él. No hace falta que $U$ sea separable.

(ii) Sean $q_i(p_h,p,X)$ las demandas y $M_z(p_h,p,X)=\sum_i p_iq_i$, creciente en $X$. Si $p_h$ sube un 1 %, lo gastado en los demás bienes varía $e_{zh}=\sum_js_je_{jh}$ a $X$ constante. Para que $M_z$ no cambie, $X$ debe variar $-e_{zh}/\varepsilon_z$, con $\varepsilon_z=\sum_js_j\varepsilon_j$. Entonces $q_i$ varía $e_{ih}-\varepsilon_ie_{zh}/\varepsilon_z$, y $\eta_i=\varepsilon_i/\varepsilon_z$ da (A4). Si se sustituye $e_{ih}$ por $e_{ih}+c\,\varepsilon_i$ con cualquier $c$ común, se añade $c\,\varepsilon_i-\eta_i\,c\,\varepsilon_z=0$. Las elasticidades compensadas corresponden a $c=w_h$, y las netas de dotación, a $c=w_I$.

(iii) Con las compensadas, $\kappa_i=0$ para todo $i$ equivale a que $e^{*}_{ih}/\varepsilon_i$ sea igual en todos los bienes. Como $e^{*}_{ih}=p_hS_{ih}/q_i$ y $\varepsilon_i=(X/q_i)\,\partial q_i/\partial X$, equivale a $S_{ih}=\mu\,\partial q_i/\partial X$ con $\mu$ común, que es la condición de separabilidad débil entre un grupo de bienes y otro que queda fuera de él [@deaton1980libro]. $\square$

*Ecuación (A5).* La demanda neta es $q_i(p_h,p,M+p_h\bar h)$. Su elasticidad respecto a $p_h$, con $M$ constante, es $e_{ih}+w_I\varepsilon_i$, y $e_{ih}=e^{*}_{ih}-w_h\varepsilon_i$.

Las proposiciones se comprueban con números en `tests/test_teoria.py`, con un AIDS y un LES de tres bienes, derivadas numéricas y hogares simulados, sin usar las fórmulas que se prueban.

# Anexo B. Resultados complementarios

Este anexo recoge las tablas completas y los contrastes que el texto resume.

## B.1. El sistema de trece bienes

La {{ref:sistema}} presenta las curvas de Engel del AIDS. Con la definición A, la vivienda tiene una elasticidad de {{sistema:2025:A:Vivienda y suministros:elasticidad}} en 2025. Es, con las comunicaciones, el bien más necesario de los trece. Sin el imputado principal sube a {{sistema:2025:B:Vivienda y suministros:elasticidad}} y sin ninguno baja a {{sistema:2025:C:Vivienda y suministros:elasticidad}}. La agregación de Engel se cumple con las tres definiciones: es una consecuencia de la restricción presupuestaria y no distingue entre ellas.

{{tabla:sistema}}

{{figura:grafico_sistema:Elasticidad gasto de trece grupos de bienes con cada definición, 2025:Curvas de Engel del AIDS con controles, en la cuota media. La línea discontinua marca el valor 1. Elaboración propia con microdatos de la EPF (INE, 2026a).}}

La Proposición 1 predice que las elasticidades de los otros doce bienes se multipliquen todas por un mismo factor. El orden es el esperado: las doce bajan al retirar el alquiler imputado, porque el gasto monetario crece más deprisa que el total. El factor común es {{sistema:2025:B:Todos:factor_comun}} con B y {{sistema:2025:C:Todos:factor_comun}} con C. Nueve de los doce bienes están entre 0,85 y 0,95 en B. Pero la igualdad exacta se rechaza (χ²({{hipotesis.gl:H5:2025:propio:aids:Razón de elasticidades igual en los doce bienes, B/A|0}}) = {{hipotesis.chi2:H5:2025:propio:aids:Razón de elasticidades igual en los doce bienes, B/A|1}}, {{hipotesis.p_holm:H5:2025:propio:aids:Razón de elasticidades igual en los doce bienes, B/A|p}}), sobre todo por los seguros y servicios financieros ({{sistema:2025:B:Seguros y finanzas:razon}}) y las comunicaciones ({{sistema:2025:B:Comunicaciones:razon}}). **H5 se rechaza.** El motivo está en la Proposición 2: el factor común es exacto para funciones cualesquiera sobre un mismo eje, pero aquí se imponen curvas lineales en $\ln X$ y también en $\ln M$, y las dos cosas no pueden ser ciertas a la vez. El rechazo es una primera señal de que el AIDS no puede cumplirse en los dos presupuestos.

{{tabla:aids}}

## B.2. ¿En qué presupuesto se cumple el AIDS?

La {{ref:cierre}} contrasta los dos cierres de la Proposición 2. Para cada régimen compara la curvatura observada de la cuota, que es el coeficiente de $(\ln x)^2$, con la que tendría si el AIDS lineal se cumpliera en el otro presupuesto, dado cómo crece la dotación con el gasto.

{{tabla:cierre}}

Entre los inquilinos no hay curvatura con ninguna definición. El AIDS lineal describe bien a los hogares que pagan toda su vivienda, y no es por falta de precisión: el intervalo de los inquilinos deja fuera los valores estimados para los propietarios. Entre los propietarios sí la hay, y el modelo indica de dónde puede venir. Su alquiler imputado apenas aumenta con el gasto monetario (elasticidad de {{cierre:2025:Propiedad sin hipoteca:elasticidad_dotacion|con_intervalo|3}} sin hipoteca y {{cierre:2025:Propiedad con hipoteca:elasticidad_dotacion|con_intervalo|3}} con ella), de modo que se parece más a una dotación fija que a una proporcional.

Si el AIDS se cumpliera en el gasto completo, la curva sin imputar de los propietarios sin hipoteca tendría una curvatura de {{cierre:2025:Propiedad sin hipoteca:C_si_A_lineal|con_intervalo|3}}. La observada es de {{cierre:2025:Propiedad sin hipoteca:C_datos|con_intervalo|3}}, de signo contrario. Si se cumpliera en el gasto monetario, la curva con imputación debería tener una curvatura de {{cierre:2025:Propiedad sin hipoteca:A_si_C_lineal|con_intervalo|3}}, y tiene {{cierre:2025:Propiedad sin hipoteca:A_datos|con_intervalo|3}}. En los dos años y en los dos grupos de propietarios, los valores observados se parecen a los de este segundo cierre.

A primera vista, esto respaldaría que la vivienda propia está fijada de antemano y es separable, frente a una dotación que se compra y se vende al alquiler de mercado. Antes de aceptarlo hay que saber si el contraste acierta cuando se conoce la respuesta. Los inquilinos permiten comprobarlo. Se toma su alquiler verdadero, se trata como si fuera imputado y se repite el cálculo. Después se sustituye por la media de las viviendas de la misma comunidad, tamaño de municipio y superficie, que es una imputación más tosca que la del INE.

{{tabla:imputacion}}

La {{ref:imputacion}} da dos resultados. **El primero invalida el contraste.** Con el alquiler verdadero, la curva A de los inquilinos es lineal ({{imputacion_inquilinos:2025:Verdadero:A_datos|con_intervalo|3}} en 2025), así que la curvatura prevista a partir de ella debería coincidir con la observada. No coincide: se predice {{imputacion_inquilinos:2025:Verdadero:C_si_A_lineal|con_intervalo|3}} y se observa {{imputacion_inquilinos:2025:Verdadero:C_datos|con_intervalo|3}}. El cálculo rechaza el cierre en el gasto completo donde es correcto, porque usa la dotación esperada y pasa por alto que los hogares con el mismo gasto monetario pagan alquileres muy distintos. Tampoco la rigidez distingue a los propietarios: el alquiler que pagan los inquilinos responde al resto de su gasto con una elasticidad parecida ({{imputacion_inquilinos:2024:Verdadero:elasticidad_dotacion}} en 2024 y {{imputacion_inquilinos:2025:Verdadero:elasticidad_dotacion}} en 2025).

**El segundo es que la imputación por medias altera el sistema por sí sola,** como predice la Proposición 5 (v). Los hogares, las preferencias y el resto del gasto son los mismos. Al cambiar cada alquiler por la media de su celda aparece una curvatura de {{imputacion_inquilinos:2025:Media de la celda:A_datos|con_intervalo|3}}, parecida a la de los propietarios, y la elasticidad según los ingresos baja de {{imputacion_inquilinos:2025:Verdadero:elasticidad_ingresos}} a {{imputacion_inquilinos:2025:Media de la celda:elasticidad_ingresos}}. La media borra la parte del alquiler que varía con los recursos dentro de cada celda. La sección 6.2 mide cuánto.

La conclusión sobre **H6b es que estos datos no permiten decidir** entre dotación negociable, vivienda fijada y error de imputación. No es un problema de tamaño de muestra: es la falta de identificación de la Proposición 5 (iv). Sí permiten afirmar que la curvatura de la curva oficial de los propietarios no prueba que sus preferencias sean cuadráticas, porque la forma de imputar basta para crear una parecida.

La otra parte de H6, la mezcla de regímenes, no se sostiene. En 2025 la mezcla generaría una curvatura agregada de {{tenencia:2025:aids:monetario:Agregada:A:cuadrado_mezcla|3}} con la definición A, y se observa {{tenencia:2025:aids:monetario:Agregada:A:cuadrado_datos|3}} (χ²({{hipotesis.gl:H6:2025:monetario:aids:Curvatura de los datos igual a la de la mezcla, A|0}}) = {{hipotesis.chi2:H6:2025:monetario:aids:Curvatura de los datos igual a la de la mezcla, A|1}}, {{hipotesis.p_holm:H6:2025:monetario:aids:Curvatura de los datos igual a la de la mezcla, A|p}}). En 2024 la igualdad solo se rechaza con la B. Que la mezcla pueda producir curvatura es un resultado teórico correcto; en estos datos no es lo que la produce.

En cuanto a la forma, la curva del AIDS ajusta mejor que la del LES y el Rotterdam con las tres definiciones, y la del QUAIDS añade menos de dos milésimas de R² ({{ref:formas}}). Es la otra cara del dilema de la Proposición 2: el modelo que admite la dotación sin cambiar de forma es el que peor describe los datos.

{{tabla:formas}}

## B.3. La tenencia, con los tres ejes de recursos

{{tabla:tenencia}}

El Corolario 1 atribuye toda la diferencia entre A y B a la contabilidad y la reparte en dos piezas de signo contrario. La intensiva es de {{tenencia:2025:niveles:ingresos:Agregada:B:contable_intensivo}}: dentro de cada régimen, el alquiler imputado crece más despacio que el resto de la vivienda. La de composición es de {{tenencia:2025:niveles:ingresos:Agregada:B:contable_composicion}}: el imputado lo tienen los propietarios, que son más cuanto mayores son los ingresos. Gana la segunda, y por eso la elasticidad oficial es mayor.

Con el gasto monetario la pieza de composición desaparece ({{tenencia:2025:niveles:monetario:Agregada:B:contable_composicion}}) y solo queda la intensiva ({{tenencia:2025:niveles:monetario:Agregada:B:contable_intensivo}}). Por eso cambia el signo. Los resultados aparentemente opuestos de los distintos ejes proceden de las mismas dos piezas, con distinto peso.

{{tabla:regimenes}}

El efecto se concentra en los hogares con menos ingresos ({{ref:grafico_margenes}}), que es donde más cambia la tenencia. En el percentil 20 la elasticidad baja de {{tenencia:2025:niveles:ingresos:P20:A:elasticidad}} a {{tenencia:2025:niveles:ingresos:P20:B:elasticidad}} al quitar la casa propia; en el 80, de {{tenencia:2025:niveles:ingresos:P80:A:elasticidad}} a {{tenencia:2025:niveles:ingresos:P80:B:elasticidad}}.

{{figura:grafico_margenes:Elasticidad gasto y sus dos partes según los ingresos, 2025:La elasticidad es uno más la aportación intensiva más la de composición. Los mismos hogares se evalúan en cada percentil de ingresos. Bandas del 95 % por bootstrap. Elaboración propia con microdatos de la EPF (INE, 2026a).}}

Queda una diferencia de nivel. Con el AIDS se puede preguntar por qué número habría que multiplicar el alquiler imputado para que un propietario y un inquilino con las mismas características y el mismo gasto dedicaran a la vivienda la misma cuota. Es {{sistema:2025:A:Todos:equivalente}} (IC del 95 % {{sistema:2025:A:Todos:equivalente|intervalo}}). Los propietarios figuran con más vivienda de la que alquilaría un inquilino comparable. Puede que el alquiler imputado esté sobrevalorado, que los propietarios prefieran más vivienda o que ocupen una que no han ajustado. El ejercicio mide la distancia y no la explica.

## B.4. La imputación en los propietarios

{{tabla:metodo_ine}}

{{tabla:medidas}}

{{tabla:prueba}}

{{tabla:parecidos}}

{{tabla:niveles}}

{{figura:grafico_niveles:La elasticidad de los propietarios según el peso de su opinión, 2025:Sin corregir: el alquiler imputado se rehace con cada peso, en los propietarios que opinan. Corregida: el dato del INE se corrige con los inquilinos parecidos, suponiendo que ese fuera su peso. Las bandas son intervalos del 95 % por bootstrap. Elaboración propia con microdatos de la EPF (INE, 2026a).}}

{{tabla:niveles_peso}}

**Los niveles.** La corrección con inquilinos depende del peso: si es del 30 % o menor, los cuatro intervalos incluyen el uno, y desde el 75 %, ninguno. Un peso del 0 % y otro del 100 % son dos métodos que se usan: solo la media por estrato y solo la respuesta del hogar [@balcazar2017]. En el error al opinar, el 0 % es el de Kiel y Zabel [-@kiel1999], el 10 y el 16 % son los coeficientes de Koblyakova et al. [-@koblyakova2022] y el 25 % es un caso extremo sin respaldo. Esos estudios tratan del valor de la casa y de otros países. Sobre el alquiler, Ceriani et al. [-@ceriani2019] ven en Perú que los dueños de la capital suelen acertar.

{{tabla:supuestos}}

**Cómo se leen los supuestos.** Casa a casa, la relación entre el alquiler que el dueño cree que pagaría y el valor que declara está entre {{supuestos:2024:casas::k}} y {{supuestos:2024:casas::k_inversa}} en 2024 y entre {{supuestos:2025:casas::k}} y {{supuestos:2025:casas::k_inversa}} en 2025. Es compatible con el techo, pero los dos datos los da la misma persona. Con la relación más baja que admiten las provincias, el techo quedaría por debajo del suelo, así que las dos cosas no pueden ser ciertas a la vez. Los precios de venta por municipio habrían dado una prueba mejor, pero están en un servidor al que no se ha tenido acceso.

**El suelo.** La primera regla pedía que la opinión respondiera al alquiler de la zona menos que lo que pagan los inquilinos, y no se cumple: responde igual o más, {{supuestos:2024:opinion:Propietarios:pendiente}} frente a {{supuestos:2024:opinion:Alquiler:pendiente}} en 2024. Con los ingresos ocurre lo contrario, lo que va a favor del supuesto, pero la diferencia no es significativa. Por eso se buscó otra encuesta.

{{tabla:condiciones_vida}}

La Encuesta de Condiciones de Vida tiene muchos más hogares: {{condiciones_vida.n_propietarios:2008:todos:diferencia|0}} propietarios y {{condiciones_vida.n_inquilinos:2008:todos:diferencia|0}} inquilinos en la serie principal. La regla, escrita antes de calcular, comparaba la diferencia con 0,043, que equivale a exagerar un 3 % más al doblarse los ingresos. Las cuatro series quedan por debajo. El umbral más exigente es el de 2025 sin hipoteca, un 2,5 % (0,036): lo cumplen tres, y la cuarta lo roza ({{condiciones_vida:2007:todos:diferencia|intervalo|3}}). Con contratos recientes, que se parecen más al mercado, hay la mitad de inquilinos y una de las cuatro series no permite decidir. La prueba no mide el alquiler verdadero de ninguna casa. Si las casas de los dueños ricos fueran mejores que las de los inquilinos ricos en cosas que no se ven, la diferencia saldría demasiado alta, y el supuesto estaría más seguro; si fueran peores, ocurriría lo contrario.

{{tabla:encuestas}}

{{tabla:tercios}}

{{tabla:propietarios}}

{{tabla:valor}}

{{tabla:sensibilidad}}

{{tabla:intracelda}}

## B.5. El sistema con el IPC de cada comunidad

Se estima la ecuación (1) para los cinco bienes de los inquilinos. Los controles son los de las curvas de Engel, más efectos fijos de comunidad y de año. Los primeros absorben el nivel de precios que el IPC no mide, salvo en los términos de segundo orden del índice $a(p)$. Los segundos absorben todo lo que cambia a la vez en España, incluidos los cambios de la encuesta. Los $\gamma_{ij}$ se identifican, por tanto, comparando comunidades donde un precio relativo sube más con otras donde sube menos. Es una comparación exigente. También es descriptiva: si en una comunidad crece la demanda de alquiler, suben a la vez el gasto y el precio.

El sistema no es lineal solo porque $a(p)$ depende de los parámetros. Se resuelve por mínimos cuadrados iterados, como proponen Blundell y Robin [-@blundell1999]: se calcula $a(p)$ con unos parámetros, se estiman otros y se repite hasta que no cambian. La homogeneidad y la simetría se contrastan sin imponerlas. Después se imponen para calcular las elasticidades, con el estimador de mínima distancia.

Para la Proposición 6 se estima otro AIDS con los cuatro bienes que no son vivienda, según lo gastado en ellos, y se añade el precio del alquiler. Se hace por separado con inquilinos y propietarios. Su elasticidad es $\kappa_i$.

Los hogares de una misma comunidad comparten precios, así que la información sobre ellos no crece con el número de hogares, sino con el de comunidades. Los errores típicos se obtienen quitando una comunidad cada vez (*jackknife*), con la distribución *t* de 16 grados de libertad, y los contrastes conjuntos corrigen el número de grupos. Con diecisiete, conviene leerlos con cautela [@cameron2015].

{{tabla:precios}}

**Las restricciones de la teoría.** Entre los inquilinos no se rechaza la homogeneidad ({{precios_contrastes.p:Principal:Inquilinos:Homogeneidad|p}}), ni la simetría ({{precios_contrastes.p:Principal:Inquilinos:Simetría|p}}), ni las dos a la vez ({{precios_contrastes.p:Principal:Inquilinos:Homogeneidad y simetría|p}}). Las cinco elasticidades precio compensadas son negativas, y el mayor autovalor de la matriz de Slutsky, sin contar el nulo que impone la homogeneidad, también: {{precios_elasticidades:Principal:autovalor:Slutsky}} (IC del 95 % {{precios_elasticidades:Principal:autovalor:Slutsky|intervalo}}). Las estimaciones puntuales cumplen, por tanto, todo lo que exige la maximización de la utilidad. Lorenzo [-@lorenzo1988] planteó los mismos contrastes para España con series agregadas.

**Cuánto vale esa prueba.** Poco. La elasticidad compensada del alquiler es {{precios_elasticidades:Principal:hicks:alquiler}}, con un intervalo que va de una demanda muy sensible a otra que crece con el precio (IC del 95 % {{precios_elasticidades:Principal:hicks:alquiler|intervalo}}). Con este error típico, el contraste solo detectaría con una potencia del 80 % una elasticidad de {{menor_efecto:Principal:hicks:alquiler}} en valor absoluto. De los cinco efectos precio propios, solo el de la energía se distingue de cero en su versión compensada ({{ref:precios}}). No rechazar la teoría con estos datos no equivale a confirmarla. La elasticidad gasto, en cambio, es precisa: {{precios_elasticidades:Principal:gasto:alquiler}} (IC del 95 % {{precios_elasticidades:Principal:gasto:alquiler|intervalo}}), y {{precios_elasticidades:Gasto instrumentado:gasto:alquiler}} con el gasto instrumentado, casi la misma que con los datos de 2025. La necesidad de la vivienda entre los inquilinos se mantiene con veinte años de encuestas.

{{tabla:precios_demas}}

**La vivienda fijada.** Entre los propietarios, las cuatro respuestas al alquiler son cercanas a cero y no se rechaza que sean nulas ({{precios_contrastes.p:Principal:Propietarios:Precio del alquiler|p}}), aunque los intervalos admiten efectos de más de medio punto ({{ref:precios_demas}}). Es lo que predice una vivienda fijada. Pero tampoco se rechaza entre los inquilinos ({{precios_contrastes.p:Principal:Inquilinos:Precio del alquiler|p}}), ni que los dos grupos respondan igual ({{precios_contrastes.p:Principal:Diferencia:Precio del alquiler|p}}). Los efectos de los inquilinos son mayores, aunque muy imprecisos ({{ref:grafico_precios}}). Según la Proposición 6 (iii), la separabilidad explicaría lo mismo. H9 queda sin resolver.

{{figura:grafico_precios:El precio del alquiler y los demás bienes:A la izquierda, cociente entre el IPC del alquiler y el de los otros bienes en las diecisiete comunidades; se destacan las dos extremas en 2025. A la derecha, elasticidades de la Proposición 6 con intervalos del 95 %. Elaboración propia con microdatos de la EPF y el IPC (INE, 2026b).}}

**Quién paga la subida.** La ecuación (A5) sí da una respuesta precisa, porque solo usa cuotas y elasticidades gasto. Si el alquiler sube un 10 %, el efecto renta recorta un {{precios_elasticidades:Principal:renta_alquiler:transporte|abs|x10|1}} % el transporte de un inquilino, un {{precios_elasticidades:Principal:renta_alquiler:resto|abs|x10|1}} % el resto de su consumo y un {{precios_elasticidades:Principal:renta_alquiler:alimentos|abs|x10|1}} % sus alimentos. Un propietario con las mismas preferencias que consume justo lo que posee no tiene ese recorte. Medirlo directamente es más difícil. A igual ingreso, la elasticidad del gasto en los demás bienes respecto al alquiler difiere en {{precios_efecto_renta:Principal:Diferencia:alquiler}} entre inquilinos y propietarios (IC del 95 % {{precios_efecto_renta:Principal:Diferencia:alquiler|intervalo}}). El sistema de los inquilinos predice {{precios_elasticidades:Principal:demas_alquiler:demás}} para ellos, y la vivienda fijada, cero para los propietarios. El signo es el esperado, pero el intervalo incluye el cero.

**De qué depende.** La {{ref:precios_variantes}} repite el ejercicio con otras seis decisiones. Cuatro casos se apartan. Con una tendencia común en lugar de efectos de año se rechazan la homogeneidad, la simetría y $\kappa=0$ en los propietarios. Esa versión atribuye a los precios lo que ocurrió a la vez en España y la tendencia no recoge, desde la crisis de 2008 hasta la inflación de 2022, y por eso no es la principal. Con solo 2016–2025, la elasticidad del alquiler es positiva y $\kappa=0$ se rechaza en los inquilinos y no en los propietarios. Es el patrón que daría apoyo a la vivienda fijada, pero sale de la muestra con menos variación y con una matriz de Slutsky de signo contrario al debido. Y con el índice de alquileres de fuentes fiscales [@ine2026ipva] se rechazan las dos restricciones a la vez, con quince comunidades, y $\kappa=0$ en los propietarios queda en el límite. Sin 2020 ni 2021 se rechaza la homogeneidad por poco, pero no las dos restricciones juntas. La compatibilidad con la teoría depende, pues, de la especificación.

{{tabla:precios_variantes}}

{{tabla:cantidad}}

**Con alquileres municipales.** La elasticidad compensada de la vivienda es {{municipios_elasticidades:Entre zonas:hicks_alquiler:alquiler}} al comparar zonas y {{municipios_elasticidades:En el tiempo:hicks_alquiler:alquiler}} al comparar cada zona consigo misma ({{ref:cantidad}}). En las dos el intervalo queda bajo cero, como exige la teoría. Con el IPC de la comunidad el valor era parecido, {{precios_elasticidades:Gasto instrumentado:hicks:alquiler}}, pero con un error entre dos y tres veces mayor que no permitía distinguirlo de cero ({{ref:grafico_municipios}}). Los alquileres municipales no cambian la respuesta: la hacen visible.

{{figura:grafico_municipios:La demanda de vivienda de los inquilinos con tres medidas del precio:Elasticidad compensada de la vivienda, con el gasto instrumentado. Intervalos del 95 %. Elaboración propia con microdatos de la EPF (INE, 2025, 2026a) y alquileres del Ministerio de Vivienda y Agenda Urbana (2026).}}

**Lo que no queda claro.** Al seguir cada zona en el tiempo, los metros también bajan con el precio ({{municipios_cantidad:En el tiempo:Metros:precio}}), pero el intervalo va de {{municipios_cantidad.desde:En el tiempo:Metros:precio}} a {{municipios_cantidad.hasta:En el tiempo:Metros:precio}} e incluye el cero. **H10** se acepta entre zonas y queda sin confirmar en el tiempo. Una explicación posible es que quien tiene un contrato en vigor no se muda cada vez que cambia el mercado. Otra, menos favorable, es que los sitios caros tengan pisos más pequeños por razones ajenas a la demanda, como la falta de suelo. Los datos no permiten elegir.

**Las restricciones con esos alquileres.** En la comparación en el tiempo no se rechaza la homogeneidad ({{municipios_contrastes.p:En el tiempo:Inquilinos:Homogeneidad|p}}) ni la simetría ({{municipios_contrastes.p:En el tiempo:Inquilinos:Simetría|p}}), ni las dos juntas ({{municipios_contrastes.p:En el tiempo:Inquilinos:Homogeneidad y simetría|p}}). Con el IPC y veinte años de encuestas tampoco ({{precios_contrastes.p:Principal:Inquilinos:Homogeneidad y simetría|p}} para las dos). Es compatible con la teoría, pero no la confirma: los precios relativos cambian tan poco que solo se detectarían desviaciones grandes, y en algunas especificaciones sí se rechazan. **H8** no se rechaza, con esa reserva.

**¿Mueve el alquiler las otras compras?** Según la Proposición 6, si la vivienda de los propietarios está fijada el alquiler no debería afectar a lo demás. No se rechaza que sea así, ni entre zonas ({{municipios_contrastes.p:Entre zonas:Propietarios:Precio del alquiler|p}}) ni en el tiempo ({{municipios_contrastes.p:En el tiempo:Propietarios:Precio del alquiler|p}}). El problema es que tampoco se rechaza en los inquilinos ({{municipios_contrastes.p:Entre zonas:Inquilinos:Precio del alquiler|p}} y {{municipios_contrastes.p:En el tiempo:Inquilinos:Precio del alquiler|p}}), que sí eligen su vivienda. El contraste no separa la vivienda fijada de la separabilidad, y **H9 no se puede aceptar**.

{{figura:grafico_renta:Efecto renta de una subida del alquiler del 10 %, 2025:Término de renta de la ecuación de Slutsky, con la definición A. En gris, si el hogar tuviera que pagar toda la vivienda que consume. En azul, si se tiene en cuenta que el propietario posee la suya. No incluye el efecto sustitución. Elaboración propia con microdatos de la EPF (INE, 2026a).}}

La {{ref:grafico_renta}} solo muestra el efecto renta. No incluye la sustitución entre bienes. Si la elasticidad de los propietarios es mayor que la oficial, como indica la sección 6.3, su efecto crecería en la misma proporción, pero seguiría siendo pequeño, porque lo limita la parte de su vivienda que no poseen.

{{tabla:efecto_renta}}

## B.6. Otras decisiones

{{tabla:robustez_tenencia}}

**Mínimos cuadrados e instrumentos.** Se conservan como comparación las estimaciones con cuotas y gasto propio ({{ref:elasticidades}}). La elasticidad A es {{elasticidades:2025:A:lineal:Todos}} por mínimos cuadrados y {{elasticidades:2025:A:instrumentada:Todos}} al instrumentar el gasto con los ingresos. La B instrumentada se desploma a {{elasticidades:2025:B:instrumentada:Todos}}, y vuelve a {{elasticidades:2025:B:dentro_instrumentada:Todos}} al controlar por la tenencia: es el mismo efecto de composición, visto con otro estimador.

{{tabla:elasticidades}}

**Descomposición por quintiles.** La diferencia de cuota entre el quintil que más gasta y el que menos se puede separar, de forma exacta, en una parte interna a los regímenes y otra de composición ({{ref:descomposicion}}). Al pasar de A a B, la brecha se reduce {{descomposicion.pp:2025:Gasto monetario:B-A:brecha|1}} puntos si los hogares se ordenan por gasto monetario y solo {{descomposicion.pp:2025:Gasto total equivalente:B-A:brecha|1}} con el criterio del INE. La explicación es la misma que la de los ejes: el gasto monetario coloca en el primer quintil a propietarios con poco gasto en efectivo.

{{tabla:descomposicion}}

**Solo servicios de alojamiento.** Con los alquileres reales e imputados, sin suministros ni reparaciones, la elasticidad es {{elasticidades:2025:S:lineal:Todos}} en 2025, casi igual que la de la definición A. En los hogares que dan las dos cifras, usar el ingreso exacto en lugar del intervalo cambia la elasticidad como mucho en una centésima, con cualquiera de las definiciones.

{{tabla:robustez}}

**El mismo gasto para todos.** La {{ref:perfiles}} compara los regímenes en los mismos niveles de gasto en euros. En cada definición, el orden entre regímenes es el mismo en los tres niveles, y las cuotas previstas fuera del intervalo entre cero y uno son menos del 1 %. En los propietarios sin hipoteca, la elasticidad C llega a cero en el percentil 80: a ese nivel, un gasto mayor no eleva lo que pagan por su vivienda.

{{tabla:perfiles}}

## B.7. El turismo como instrumento

Para leer como causal el efecto del precio haría falta algo que encarezca el alquiler y no cambie la demanda por otra vía. Se probó con el turismo, con una idea próxima a la que Garcia-López et al. [-@garcialopez2020] usan en Barcelona y con reglas escritas antes de estimar. No las ha cumplido ({{ref:turismo}}): apenas mueve el alquiler (*F* = {{turismo.F:Principal:Primera etapa|1}}, cuando se pedía 10) y se asocia con los ingresos de los inquilinos ({{turismo.p:Principal:Ingresos de los inquilinos|p}}). Por eso no se da ninguna elasticidad causal.

{{tabla:turismo}}

# Anexo C. Datos y reproducibilidad

{{tabla:muestra}}

{{tabla:diccionario}}

**Relación con los trabajos de partida.** La {{ref:trazabilidad}} indica de cuál parte cada resultado y dónde se contrasta.

{{rotulo:trazabilidad:De la teoría original a la evidencia}}

| Punto de partida | Trabajo | Extensión propia | Hipótesis | Evidencia |
|:----|:----|:----|:--|:--|
| Clase del bien y agregación de Engel | López Álvarez y Alviar Ramírez [-@lopez2001] | Proposición 1: la clase no depende del denominador; umbral $s^{*}$ | H1, H4, H5 | 6.5 y B.1 |
| LES, Rotterdam y AIDS como alternativas | Lorenzo [-@lorenzo1988]; García y Velilla [-@garcia2018] | Proposición 2: cuál admite una dotación | H6b | 6.2 y B.2 |
| Slutsky, homogeneidad y simetría | López Álvarez y Alviar Ramírez [-@lopez2001]; Lorenzo [-@lorenzo1988] | Proposición 3: qué restricciones se conservan y cuáles se rompen al mezclar definiciones | H8, H10 | 6.6 y B.5 |
| Características del hogar en el sistema | Ramajo Hernández [-@ramajo]; Sulgham [-@sulgham2006] | Proposición 4 y Corolario 1: tenencia, composición y contabilidad | H2, H3, H6a | 6.5 y B.3 |
| Error de medida en el gasto | Ramajo Hernández [-@ramajo] | Proposición 5: la covarianza perdida al imputar | H7 | 6.2 a 6.4 y B.4 |
| Demandas condicionales y elasticidades precio cruzadas | Lorenzo [-@lorenzo1988]; Sulgham [-@sulgham2006] | Proposición 6: qué revela el precio del alquiler sobre los demás bienes | H9 | 6.6 y B.5 |

::: {custom-style="Nota"}
*Nota.* La última columna indica el apartado de los resultados. Elaboración propia.
:::

**Cálculo de los intervalos.** Los intervalos son los percentiles 2,5 y 97,5 de un *bootstrap* de hogares estratificado por comunidad autónoma y tamaño de municipio, con {{replicas:tenencia:ingresos}} réplicas en los ejes de ingresos y de gasto monetario, {{replicas:tenencia:total}} en el de gasto total, {{replicas:imputacion}} en las pruebas de imputación, {{replicas:sistema}} en el sistema de trece bienes y {{replicas:estimar}} en las curvas de Engel por definición. Las tres definiciones, el logit y las ecuaciones de gasto se reestiman en cada réplica, de modo que las diferencias son pareadas y recogen la incertidumbre de todas las etapas. Los contrastes son de Wald con la covarianza de las réplicas. Los microdatos no incluyen la sección censal, así que los intervalos son una aproximación y probablemente algo cortos.

**Código.** El código está en el repositorio `uveictor/UNED-Microeconomia`, en la carpeta `codigo`. Los microdatos se descargan del INE y no se redistribuyen. Las cifras del texto y de las tablas se toman de los ficheros de resultados al generar el documento. El archivo `README.md` indica las órdenes y lo que tarda cada una. La semilla del *bootstrap* es {{semilla}}.
