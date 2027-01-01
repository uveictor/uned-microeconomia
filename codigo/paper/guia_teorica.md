---
title: "La teoría, paso a paso"
subtitle: "Guía para estudiar y defender «El alquiler que nadie paga»"
lang: es-ES
---

# Cómo usar esta guía

Esta guía reconstruye la teoría del artículo desde el principio, sin dar nada por sabido. Cada paso sigue el mismo orden: qué se pregunta, la idea con palabras, la cuenta y un ejemplo con números. Al final de cada uno hay una pregunta para comprobar que se ha entendido. Las respuestas están en el paso 13.

El número entre paréntesis de una ecuación es el que tiene en el artículo. Los ejemplos se pueden repetir y cambiar en el cuaderno `notebooks/3_teoria.ipynb`, que tiene los mismos pasos.

**El recorrido en seis frases.**

1. Se quiere saber si la vivienda es un bien necesario o de lujo, y eso lo dice la elasticidad gasto (paso 1).
2. Para medirla hace falta un modelo de demanda, y se elige el AIDS (pasos 2 a 4).
3. Una casa propia obliga a decidir qué se cuenta como gasto, y esa decisión puede cambiar la respuesta (pasos 5 a 8).
4. Al juntar propietarios e inquilinos aparece un segundo efecto, el de composición (paso 9).
5. El alquiler de los propietarios no se observa: se imputa con medias, y al hacerlo se pierde parte de la relación con los ingresos (paso 10).
6. Con una fórmula se mide esa pérdida en los inquilinos y se acota la respuesta para los propietarios (pasos 10 y 11).

{{rotulo:mapa:De dónde sale cada pieza}}

| Paso | Qué es | De quién es |
|:--|:-----|:-----|
| 1 a 4 | Elasticidad, función de gasto, AIDS y restricciones | Teoría conocida: Deaton y Muellbauer [-@deaton1980] |
| 5 | La casa como dotación | Teoría conocida, aplicada a la vivienda |
| 6 a 8 | Proposiciones 1, 2 y 3 | Extensión del trabajo |
| 9 | Proposición 4 | El modelo de elección es conocido [@king1980; @dubin1984]; la separación en dos partes es del trabajo |
| 10 y 11 | Proposición 5 y rango | Extensión del trabajo, y su parte central |
| 12 | Proposición 6 | Extensión del trabajo |

::: {custom-style="Nota"}
*Nota.* «Extensión del trabajo» quiere decir que se ha deducido aquí a partir de teoría conocida. No quiere decir que nadie haya escrito antes algo parecido: el informe de originalidad cuenta qué se ha buscado y qué no.
:::

# Paso 1. ¿Qué es un bien necesario?

**La pregunta.** Dos hogares se parecen en todo, pero uno gasta un 10 % más que el otro. ¿Cuánto más gasta en vivienda?

**La idea.** La *elasticidad gasto*, $\varepsilon$, es la respuesta a esa pregunta dividida entre diez. Si gasta un 7 % más en vivienda, $\varepsilon=0{,}7$. Como la vivienda crece menos que el total, su parte del presupuesto baja. A eso se le llama bien **necesario**. Si $\varepsilon>1$, su parte sube, y es un bien **de lujo**.

**La cuenta.** Sea $H$ el gasto en vivienda, $x$ el gasto total y $w=H/x$ la parte dedicada a vivienda, que se llama *cuota*. Se define

$$\varepsilon=\frac{d\ln H}{d\ln x}.$$

El logaritmo sirve para hablar de porcentajes: un cambio pequeño de $\ln x$ es el cambio de $x$ en tanto por uno. Como $\ln w=\ln H-\ln x$, al derivar queda

$$\frac{d\ln w}{d\ln x}=\varepsilon-1.$$

La cuota baja cuando $\varepsilon<1$ y sube cuando $\varepsilon>1$. Las dos maneras de decirlo son la misma.

**No todos los bienes pueden ser necesarios.** El presupuesto se gasta entero, $\sum_i p_iq_i=x$. Si se deriva respecto a $\ln x$ y se divide por $x$, sale $\sum_i w_i\varepsilon_i=1$. Es la *agregación de Engel* [@lopez2001]: la media de las elasticidades, ponderada por las cuotas, vale uno. Si la vivienda está por debajo, algún otro bien tiene que estar por encima.

**Ejemplo.** Con dos bienes, la vivienda pesa un 33 % y su elasticidad es 0,70. La del resto tiene que ser $(1-0{,}33\times0{,}70)/0{,}67\approx1{,}15$.

> **Compruébalo.** ¿Puede un bien de lujo ser algo tan corriente como los suministros de la casa?

# Paso 2. De los gustos a una función de gasto

**La pregunta.** ¿De dónde salen las demandas, si no vemos los gustos de nadie?

**La idea.** El consumidor de siempre busca el mayor bienestar con el dinero que tiene. Se puede dar la vuelta al problema: ¿cuánto dinero hace falta, como mínimo, para llegar a un nivel de bienestar $u$? La respuesta es la *función de gasto*, $c(u,p)$. Contiene la misma información que las preferencias, pero está escrita en euros, y eso ayuda.

**La cuenta.** Lo más útil es el *lema de Shephard*. Si el precio de un bien sube un euro y el hogar compra $q_i$ unidades, mantener el mismo bienestar le cuesta $q_i$ euros más:

$$\frac{\partial c(u,p)}{\partial p_i}=q_i.$$

Podría ahorrar algo cambiando unos bienes por otros, pero con una subida pequeña ese ahorro es despreciable. En porcentajes, multiplicando por $p_i/c$:

$$\frac{\partial \ln c}{\partial \ln p_i}=\frac{p_iq_i}{c}=w_i.$$

**En palabras.** La cuota de un bien es lo que sube, en porcentaje, el coste de la vida cuando ese bien se encarece un 1 %. Quien dedica un tercio de su dinero a la vivienda necesita un 0,33 % más cuando el alquiler sube un 1 %.

> **Compruébalo.** Una familia dedica el 20 % a comida y la comida sube un 5 %. ¿Cuánto más necesita para vivir igual?

# Paso 3. El AIDS, deducido

**La pregunta.** Hace falta una función de gasto concreta. ¿Cuál?

**La idea.** Deaton y Muellbauer [-@deaton1980] proponen una con dos piezas. La primera, $a(p)$, se puede leer como lo que cuesta vivir con lo mínimo. La segunda, $b(p)$, como lo que cuesta añadir bienestar:

$$\ln c(u,p)=\ln a(p)+u\,b(p),$$

$$\ln a(p)=\alpha_0+\sum_k\alpha_k\ln p_k+\tfrac12\sum_k\sum_j\gamma_{kj}\ln p_k\ln p_j,\qquad b(p)=\beta_0\prod_k p_k^{\beta_k}.$$

No es la única posible. Se elige porque es flexible, es decir, no decide de antemano si un bien es necesario, y porque da una ecuación fácil de estimar.

**La cuenta, en tres líneas.** Por el lema de Shephard, basta con derivar respecto a $\ln p_i$:

1. La derivada de $\ln a(p)$ es $\alpha_i+\sum_j\gamma_{ij}\ln p_j$. El ½ desaparece porque cada pareja de precios aparece dos veces.
2. La derivada de $b(p)$ es $\beta_i\,b(p)$. La cuota es, entonces, $w_i=\alpha_i+\sum_j\gamma_{ij}\ln p_j+\beta_i\,u\,b(p)$.
3. El bienestar $u$ no se ve, pero se puede quitar. El hogar gasta $x=c(u,p)$, así que de la primera ecuación $u\,b(p)=\ln x-\ln a(p)$.

Al sustituir sale el **sistema casi ideal de demanda**:

$$w_i=\alpha_i+\sum_j\gamma_{ij}\ln p_j+\beta_i\ln\frac{x}{a(p)}.\qquad(1)$$

**Cómo se lee.** $\alpha_i$ es la cuota de partida. Las $\gamma_{ij}$ dicen cómo cambia con los precios. Y $\beta_i$ dice qué ocurre cuando el hogar gasta más, una vez descontada la subida de los precios.

**La elasticidad.** El gasto en el bien es $w_ix$, luego su elasticidad es uno más lo que cambia la cuota, en porcentaje. Como la cuota cambia $\beta_i$:

$$\varepsilon_i=1+\frac{\beta_i}{w_i}.$$

Todo depende del signo de $\beta_i$: si es negativo, el bien es necesario; si es positivo, de lujo.

**Ejemplo.** Con $w=0{,}33$ y $\beta=-0{,}10$, la elasticidad es $1-0{,}10/0{,}33\approx0{,}70$. Si el hogar duplica su gasto, la cuota baja $0{,}10\times\ln2\approx0{,}07$, siete puntos.

**Con una sola encuesta.** Casi todos los hogares se enfrentan a los mismos precios. Los términos de precios se juntan en una constante y queda $w=\alpha+\beta\ln x$, una recta. Es la *curva de Engel* de Working [-@working1943] y Leser [-@leser1963], y se puede estimar con los datos de un año. No es un AIDS completo, y el artículo lo dice.

> **Compruébalo.** ¿Por qué no se usa simplemente una recta entre el gasto en vivienda y el gasto total, como en el LES?

# Paso 4. Lo que la teoría exige

**La pregunta.** ¿Vale cualquier valor de los parámetros?

**La idea.** No. Unas demandas que salen de un consumidor coherente cumplen cuatro condiciones [@lopez2001].

{{rotulo:condiciones:Las cuatro condiciones}}

| Condición | Con palabras | En el AIDS |
|:--|:-----|:----|
| Aditividad | Se gasta todo el presupuesto, ni más ni menos | $\sum_i\alpha_i=1$, $\sum_i\beta_i=0$, $\sum_i\gamma_{ij}=0$ |
| Homogeneidad | Si se multiplican por dos todos los precios y el gasto, nada cambia | $\sum_j\gamma_{ij}=0$ |
| Simetría | El efecto compensado del precio de $j$ en $i$ es igual al de $i$ en $j$ | $\gamma_{ij}=\gamma_{ji}$ |
| Negatividad | Si un bien se encarece y se compensa al hogar, no compra más | La matriz de Slutsky es semidefinida negativa |

::: {custom-style="Nota"}
*Nota.* Elaboración propia a partir de López Álvarez y Alviar Ramírez [-@lopez2001].
:::

**Compensar.** Cuando sube el alquiler ocurren dos cosas. La vivienda es más cara que lo demás, y el hogar busca sustituirla: es el *efecto sustitución*. Además es más pobre, porque con el mismo dinero compra menos: es el *efecto renta*. La *ecuación de Slutsky* los separa:

$$e_{ij}=e^{*}_{ij}-w_j\,\varepsilon_i.$$

$e_{ij}$ es la elasticidad que se observa y $e^{*}_{ij}$, la compensada, la que habría si al hogar se le diera justo el dinero que pierde.

**Ejemplo.** Si la vivienda pesa un 33 % y su elasticidad gasto es 0,70, el efecto renta es $-0{,}33\times0{,}70\approx-0{,}23$. Una subida del alquiler del 10 % reduce la vivienda un 2,3 % solo por el empobrecimiento.

> **Compruébalo.** Se rechaza la homogeneidad en unos datos. ¿Quiere decir que los hogares son irracionales?

# Paso 5. La casa propia: dos presupuestos

**La pregunta.** Iván paga 800 euros de alquiler y gasta 1600 en lo demás. Ana vive en un piso igual, pero es suyo, y gasta también 1600 en lo demás. ¿Cuánto consume cada uno?

**La idea.** Viven igual, así que consumen lo mismo. Pero Ana no paga alquiler. Para que la cuenta sea justa se le apunta lo que pagaría por su propio piso: el **alquiler imputado**. La justificación es el *coste de oportunidad*: al vivir en su casa, Ana renuncia a alquilarla por 800 euros.

**La cuenta.** La casa es una *dotación* $\bar h$, algo que ya se tiene. Vale $I=p_h\bar h$. Si $M$ es lo que Ana paga de su bolsillo, su presupuesto se puede escribir de dos maneras:

$$\underbrace{p_hh+p'q}_{\text{todo lo que consume}}=M+I\equiv X,\qquad\qquad \underbrace{p_h(h-\bar h)+p'q}_{\text{lo que paga}}=M.\qquad(2)$$

La segunda es la primera con $I$ restado a los dos lados. Describen la misma vida.

De aquí salen las tres definiciones del artículo. La **A** cuenta todo el alquiler imputado, como hace el INE. La **B** quita el de la vivienda principal. La **C** los quita todos.

**Ejemplo.** Con la definición A, la vivienda de Ana pesa $800/2400=33\,\%$, igual que la de Iván. Con la B pesa cero. Nada ha cambiado en su casa.

> **Compruébalo.** ¿Cuál de las dos cuentas es la correcta?

# Paso 6. Proposición 1: cómo se cuenta puede cambiar la clase del bien

**La pregunta.** Si la misma casa se puede contar de dos maneras, ¿puede ser necesaria con una y de lujo con la otra?

**La idea.** Sí. Y la razón no es la que parece. Lo primero que se piensa es que al imputar crece el gasto total, el denominador, y por eso cambia todo. Pero lo que decide la clase de un bien es si crece **más deprisa o más despacio que los demás bienes**, y la comida o la ropa son las mismas se impute o no.

**La cuenta.** Se mide todo sobre un mismo eje de recursos. Sea $e_K$ lo que crece $K$ cuando los recursos crecen un 1 %, y $z$ el gasto en lo demás. El gasto total es la suma de las dos partes, así que crece según la media de ambas:

$$e_X=w\,e_H+(1-w)\,e_z.$$

La elasticidad gasto es $\varepsilon=e_H/e_X$. Se resta uno y se sustituye:

$$\varepsilon-1=\frac{e_H-e_X}{e_X}=\frac{(1-w)(e_H-e_z)}{e_X}.\qquad(3)$$

Como $1-w$ y $e_X$ son positivos, el signo lo pone $e_H-e_z$. El denominador solo decide cuánto, no hacia dónde.

**El umbral.** La vivienda con imputado es una mezcla de dos partes: la pagada, que crece $e_{H_B}$, y la imputada, que crece $e_I$ y tiene un peso $s$. Es decir, $e_{H_A}=(1-s)e_{H_B}+s\,e_I$. Será necesaria cuando esa mezcla crezca menos que $e_z$, y al despejar $s$:

$$s>s^{*}=\frac{e_{H_B}-e_z}{e_{H_B}-e_I}.\qquad(4)$$

**Ejemplo.** Un propietario paga 200 euros en suministros, consume 600 de alquiler imputado y gasta 1200 en lo demás. Cuando sus recursos crecen un 10 %, crecen un 6, un 2 y un 4 %.

- *Sin imputar.* La vivienda crece un 6 % y el total, $(12+48)/1400=4{,}29\,\%$. La elasticidad es $6/4{,}29=1{,}40$: de lujo.
- *Con el imputado.* La vivienda crece $(12+12)/800=3\,\%$ y el total, $(24+48)/2000=3{,}6\,\%$. La elasticidad es $3/3{,}6=0{,}83$: necesaria.
- *El umbral* es $(6-4)/(6-2)=50\,\%$, y la parte imputada es $600/800=75\,\%$. Lo supera, y por eso cambia de clase.

> **Compruébalo.** Si al imputar solo cambiara el denominador y la vivienda fuera la misma, ¿podría cambiar la clase?

# Paso 7. Proposición 2: el AIDS no se cumple en los dos presupuestos a la vez

**La pregunta.** El AIDS necesita un gasto total. ¿Da igual ponerle el completo, $X$, o el pagado, $M$?

**La idea.** Depende de cómo sea la casa. El AIDS usa el logaritmo del gasto, y el logaritmo de una suma no es la suma de los logaritmos. Si la casa vale lo mismo gaste lo que gaste el hogar, una curva que es recta con un presupuesto se dobla con el otro.

**La cuenta.** Se supone que con el gasto completo se cumple $w_A=\alpha+\beta\ln X$. La vivienda pagada es $Xw_A-I$. Sea $k=I/M$, de modo que $X=(1+k)M$. Al dividir por $M$:

$$w_{\mathrm{sin}}=(1+k)\,[\alpha+\beta\ln M+\beta\ln(1+k)]-k.\qquad(A1)$$

- Si la casa vale siempre la misma parte del gasto, $k$ es constante, y (A1) es una recta en $\ln M$ con pendiente $(1+k)\beta$. El AIDS sobrevive.
- Si la casa vale una cantidad fija, $k$ baja cuando $M$ sube, y la recta se dobla. El AIDS no sobrevive.

**Ejemplo.** Con $\alpha=0{,}86$ y $\beta=-0{,}15$, en miles de euros, se dobla el gasto pagado dos veces, de 10 a 20 y de 20 a 40. Con una casa que vale siempre el 30 % del gasto, la cuota sin imputar baja 13,5 puntos cada vez. Con una casa que vale siempre 3000 euros baja 2,0 puntos la primera vez y 5,5 la segunda: ya no es una recta.

**Por qué importa.** Ver una curva doblada suele interpretarse como que los gustos son más complicados y hace falta un modelo con un cuadrado, el QUAIDS [@banks1997]. Esta proposición da otra explicación: la curva se puede doblar porque una parte del gasto es una casa que ya se tenía. La {{ref:grafico_teoria}} dibuja las dos primeras proposiciones.

{{figura:grafico_teoria:Las Proposiciones 1 y 2:A la izquierda, la cuota con el alquiler imputado es una recta (parámetros ilustrativos) y se compara con la cuota sin imputar, con una casa proporcional al gasto y con otra de valor fijo. A la derecha, cuánto más crece la vivienda que los demás bienes según qué parte sea imputada, con las elasticidades estimadas para los propietarios sin hipoteca en 2025. Es la misma figura del artículo. Elaboración propia.}}

**Los otros modelos.** En el LES el gasto en cada bien es una recta en el presupuesto, y al restar una cantidad fija sigue siendo una recta: admite la casa sin problemas. El Rotterdam la admite a medias, porque sus coeficientes de precios dejan de ser constantes. La demostración está en el Anexo A.2.

> **Compruébalo.** ¿Qué curva debería salir recta en los datos, la de los inquilinos o la de los propietarios?

# Paso 8. Proposición 3: qué restricciones aguantan

**La pregunta.** Las cuatro condiciones del paso 4 se dedujeron para quien paga todo lo que consume. ¿Valen para Ana?

**La idea.** Valen si se cuenta la casa en los dos lados, en el consumo y en el gasto, o en ninguno. Si se cuenta solo en uno, se mezclan dos presupuestos distintos y la simetría se rompe. Es un error fácil, porque la encuesta trae las dos cifras en el mismo fichero.

**La cuenta que más se usa.** Cuando sube el alquiler, Iván se empobrece según todo lo que consume, $w$. Ana también paga más cara su vivienda, pero a la vez vale más la que posee, $w_I=I/X$. Su efecto renta es

$$-(w-w_I)\,\varepsilon.$$

**Ejemplo.** Para Iván, $w=0{,}33$, $w_I=0$ y $\varepsilon=0{,}70$: el efecto renta es −0,23. Para Ana, que consume justo la casa que tiene, $w_I=0{,}33$ y el efecto es cero. Una subida del alquiler empobrece a uno y deja al otro como estaba.

> **Compruébalo.** ¿Y si Ana tuviera una segunda casa alquilada a otra familia?

# Paso 9. Proposición 4: la mezcla de propietarios e inquilinos

**La pregunta.** Hasta aquí cada hogar era propietario o inquilino. Pero los hogares eligen, y con más ingresos se compra más a menudo. ¿Afecta eso a la elasticidad del conjunto?

**La idea.** Sí, y puede engañar. Aunque ningún hogar cambie su cuota al enriquecerse, la media cambia si entre los de más ingresos hay más propietarios.

**El modelo.** Cada régimen $r$ da una utilidad: la del AIDS, más lo que el hogar valora ser propietario o inquilino, $\mu_r$, más algo que no se observa, $\xi_r$:

$$v_r=\frac{\ln x-\ln a_r(p)}{b_r(p)}+\mu_r(Z)+\xi_r.\qquad(5)$$

Se elige el régimen con más utilidad. Si $\xi_r$ sigue la distribución que se supone habitualmente (valor extremo), la probabilidad de cada uno, $p_r$, es un **logit multinomial**. Lo importante es que demanda y elección salen de la misma función. El logit no es un añadido ajeno al AIDS.

**La cuenta.** La cuota media es $W=\sum_rp_rw_r$. Al derivarla respecto a $\ln x$ hay dos cosas que pueden moverse, las cuotas y las probabilidades (es la regla del producto):

$$\frac{dW}{d\ln x}=\sum_rp_r\frac{dw_r}{d\ln x}+\sum_rw_r\frac{dp_r}{d\ln x}.$$

En el AIDS, $dw_r/d\ln x=\beta_r$. En el logit, $dp_r/d\ln x=p_r(\theta_r-\bar\theta)$, donde $\theta_r$ dice cuánto más atractivo se vuelve cada régimen al crecer el gasto y $\bar\theta$ es su media. El segundo sumando es, por definición, una covarianza. Con $\varepsilon=1+(dW/d\ln x)/W$:

$$\varepsilon=1+\frac1W\Big[\underbrace{\sum_rp_r\beta_r}_{\text{intensivo}}+\underbrace{\mathrm{Cov}_p(\theta,w)}_{\text{composición}}\Big].\qquad(6)$$

**Ejemplo.** Sin imputar, los propietarios dedican siempre el 15 % a vivienda y los inquilinos, el 35 %. Entre los hogares de menos ingresos hay un 50 % de propietarios, y la cuota media es del 25 %. Entre los de más hay un 80 %, y es del 19 %. Ningún $\beta$ es distinto de cero: todo es composición. Si $\theta$ vale 2 para la propiedad y 0 para el alquiler, en el primer grupo la covarianza es $0{,}5\times0{,}5\times2\times(0{,}15-0{,}35)=-0{,}10$, y la elasticidad es $1-0{,}10/0{,}25=0{,}60$. La vivienda parece necesaria sin serlo para nadie. La {{ref:grafico_mecanismos}} lo dibuja a la izquierda.

{{figura:grafico_mecanismos:Dos efectos que no proceden del comportamiento de los hogares:Ejemplos con cifras inventadas. A la izquierda, la composición (paso 9). A la derecha, la imputación por medias (paso 10). Es la misma figura del artículo. Elaboración propia.}}

**Un matiz de lectura.** El logit describe quién es propietario y quién no. No dice que darle más ingresos a un hogar cause que compre.

> **Compruébalo.** ¿Cuándo sería cero la parte de composición?

# Paso 10. Proposición 5: lo que se pierde al imputar

Es el paso más importante. Todo lo anterior suponía que el alquiler imputado era el verdadero.

**La pregunta.** El alquiler de Ana no lo conoce nadie. La estadística le apunta, en buena parte, el alquiler medio de casas parecidas. ¿Qué se pierde?

**La idea.** Quien ingresa más vive en un piso mejor: más luminoso, reformado, en mejor calle. La media no lo ve. A todos los del mismo grupo les pone lo mismo, y borra la relación entre vivienda e ingresos dentro del grupo. El total queda bien, pero la elasticidad sale más baja.

**El ejemplo.** Cuatro inquilinos de la misma zona, con los mismos metros. Ingresan 1500, 2000, 2500 y 3000 euros, pagan 600, 700, 800 y 900, y gastan en lo demás 900, 1200, 1500 y 1800. Su elasticidad verdadera es **0,70**. Ahora se hace como si no se supiera lo que pagan:

- *Con la media.* A los cuatro se les apunta 750 euros. La vivienda ya no cambia con los ingresos: la elasticidad es **cero**.
- *Con una regla como la del INE*, un 70 % de la media y un 30 % de su propia cifra. Se les apunta 705, 735, 765 y 795. La elasticidad es **0,25**.

La media sigue siendo 750 en todos los casos. Lo que se ha perdido es la relación.

**La cuenta.** Hay que ponerle número a la pérdida. La relación entre dos variables se mide con la covarianza. Sea $h$ el alquiler verdadero, $\hat h$ el imputado y $\tilde t$ el logaritmo de los ingresos, quitado lo que explican las características del hogar. La **covarianza perdida** es la parte que desaparece:

$$\lambda=\frac{\mathrm{E}[(h-\hat h)\,\tilde t]}{\mathrm{E}[H\,\tilde t]}.\qquad(8)$$

Si $\lambda=0$ no se pierde nada, y si $\lambda=1$ se pierde todo. En el ejemplo, con la regla parecida a la del INE, $\lambda=0{,}70$: justo el peso de la media.

La elasticidad es un cociente: lo que crece la vivienda entre lo que crece el gasto total. Escrito con covarianzas, $\varepsilon=\dfrac{\mathrm{E}[H\tilde t]/\mathrm{E}[H]}{\mathrm{E}[X\tilde t]/\mathrm{E}[X]}$. Al imputar ocurren dos cosas:

1. En el numerador queda una parte $1-\lambda$ de la covarianza de la vivienda.
2. En el denominador también falta algo, porque la vivienda es parte del gasto total. Falta $\lambda\,\mathrm{E}[H\tilde t]$. Como la covarianza de la vivienda es una parte $w\varepsilon$ de la del gasto total, queda $1-\lambda w\varepsilon$.

Las medias no cambian. Al dividir se obtiene la elasticidad que se mide, y al despejar, la verdadera:

$$\hat\varepsilon=\frac{\varepsilon\,(1-\lambda)}{1-\lambda w\varepsilon},\qquad\qquad\varepsilon=\frac{\hat\varepsilon}{1-\lambda(1-w\hat\varepsilon)}.\qquad(9)$$

*Se comprueba con el ejemplo.* La vivienda es $3000/8400=35{,}7\,\%$ del gasto. La fórmula da $0{,}70\times0{,}30/(1-0{,}70\times0{,}357\times0{,}70)=0{,}25$, lo mismo que la cuenta directa.

**El umbral.** ¿Cuánto habría que perder para que un bien que parece necesario fuera en realidad de lujo? Se iguala la segunda parte de (9) a uno y se despeja:

$$\lambda^{\circ}=\frac{1-\hat\varepsilon}{1-w\hat\varepsilon}.\qquad(10)$$

Si se mide 0,40 con una cuota del 33 %, $\lambda^{\circ}=0{,}60/0{,}87=0{,}69$. Haría falta haber perdido más de dos tercios de la relación.

**La advertencia.** Con los inquilinos se puede calcular $\lambda$, porque se sabe lo que pagan. Con los propietarios, no, por grande que sea la muestra. Imagínense dos mundos. En el primero, cada propietario vive de verdad en una casa media, porque no ha podido cambiarse. En el segundo, cada uno vive en la casa que quiere, pero la estadística le apunta la media. Los datos son idénticos y la elasticidad verdadera, distinta. A eso se le llama **no estar identificado**: el problema no es que falten hogares, sino que falta información de otro tipo.

{{figura:grafico_imputacion:La Proposición 5 con los datos de la encuesta:A la izquierda, inquilinos de 2025: la línea es la ecuación (9) y los puntos, las elasticidades recalculadas con cada forma de imputar. A la derecha, propietarios: elasticidad con el alquiler del INE y con uno proporcional al valor declarado, con intervalos del 95 % por bootstrap. Es la misma figura del artículo. Elaboración propia con microdatos de la EPF (INE, 2025, 2026a).}}

**Lo que sale en los datos.** En los inquilinos de 2025, la elasticidad verdadera es {{imputacion_oficial:2025:Alquiler:verdadera}}. Con el método del INE, tal como se ha deducido de los microdatos, sería {{imputacion_oficial:2025:Alquiler:medida_hogar}}. A la vivienda le faltan {{niveles:2025:Alquiler:verdadera:0|falta}} puntos para llegar a uno y parecería que le faltan {{niveles:2025:Alquiler:peso:30|falta}}. Un {{niveles:2025:Alquiler:parte_medida:0|%|0}} % de esa necesidad aparente la pone la medida. Por eso el artículo contesta que la vivienda «lo es y lo parece».

> **Compruébalo.** Si el INE diera a la opinión del hogar un peso del 60 % en vez del 30 %, ¿la elasticidad medida subiría o bajaría?

# Paso 11. De la fórmula a un rango

**La pregunta.** Si con los propietarios no se puede calcular $\lambda$, ¿no se puede decir nada?

**La idea.** Se puede decir entre qué valores está. Es la *identificación parcial* [@manski2003; @tamer2010]: en lugar de un supuesto fuerte que da una cifra, varios supuestos débiles que dan un intervalo. Aquí solo se supone hacia dónde van los errores.

{{rotulo:supuestosguia:Los tres supuestos y lo que da cada uno}}

| Supuesto | Qué da | Si falla |
|:-----|:----|:-----|
| La media oculta relación con los ingresos | El dato oficial se queda corto | No habría nada que corregir. En los inquilinos se cumple todos los años |
| Quien más ingresa no exagera más el alquiler de su casa | El **suelo**: la elasticidad con la opinión del hogar | La vivienda sería todavía más necesaria |
| Las casas caras no se alquilan por una parte mayor de su valor | El **techo**: la elasticidad con un alquiler proporcional al valor | Podría llegar a ser de lujo |

::: {custom-style="Nota"}
*Nota.* Elaboración propia. Las pruebas de cada supuesto están en la sección 6.3 y en el Anexo B.4 del artículo.
:::

**Por qué el techo es un techo.** Si el alquiler fuera siempre el 5 % del valor, daría igual usar uno u otro: crecerían lo mismo con los ingresos. Pero una casa que vale el doble se suele alquilar por menos del doble. El alquiler crece, entonces, menos que el valor, y usar el valor da una elasticidad demasiado alta.

**Lo que sale.** En 2025, la elasticidad de los propietarios sin hipoteca está entre {{imputacion_oficial:2025:Propiedad sin hipoteca:opinion}} y {{imputacion_valor:2025:Propiedad sin hipoteca:valor_1.0}}, y la de los que tienen hipoteca, entre {{imputacion_oficial:2025:Propiedad con hipoteca:opinion}} y {{imputacion_valor:2025:Propiedad con hipoteca:valor_1.0}}. A eso hay que añadir el error de la muestra. Con hipoteca es, lo más probable, un bien necesario. Sin ella va de algo necesaria a neutra.

> **Compruébalo.** ¿Por qué no se da la media del suelo y el techo como resultado?

# Paso 12. Proposición 6: el precio del alquiler y las otras compras

**La pregunta.** Si Ana no puede cambiar de casa, ¿se nota en algún sitio que no use su alquiler imputado?

**La idea.** Se mira lo que hace con el resto de su dinero. Si su vivienda está fijada, el alquiler de la zona no entra en ninguna de sus decisiones: reparte igual el resto de su gasto suba o baje. Si puede elegir cuánta vivienda consume, una subida sí mueve sus otras compras.

**La cuenta.** Sea $\kappa_i$ lo que cambia la compra del bien $i$ cuando el alquiler sube un 1 % y lo gastado en todo lo que no es vivienda no varía. Con la vivienda fijada, $\kappa_i=0$ en todos los bienes, porque el alquiler no aparece en el problema. Es la teoría de las demandas condicionales [@pollak1969].

**El límite.** Que $\kappa_i=0$ no demuestra que la casa esté fijada. También ocurre si la vivienda es *separable*, es decir, si cuánta vivienda se tiene no influye en cómo se reparte lo demás. Los inquilinos sirven para comparar, porque ellos sí eligen.

**Lo que sale.** Ni en propietarios ni en inquilinos se ve un efecto claro, así que la prueba no decide. El artículo lo cuenta como lo que es, un resultado que no resuelve la pregunta.

> **Compruébalo.** ¿Qué resultado habría apoyado la idea de la vivienda fijada?

# Paso 13. Respuestas

1. **Los suministros como lujo.** Sí. «De lujo» solo quiere decir que su peso crece con el gasto. En el paso 6 los suministros crecen un 6 % cuando lo demás crece un 4 %.
2. **La comida.** Un $0{,}20\times5\,\%=1\,\%$ más.
3. **El LES.** En el LES, el gasto es una recta con un mínimo, y eso obliga a que todas las elasticidades se acerquen a uno cuando el gasto crece. Para una pregunta sobre si la elasticidad es menor que uno, no conviene un modelo que decide parte de la respuesta.
4. **La homogeneidad rechazada.** No necesariamente. Los precios pueden estar mal medidos, faltar años o faltar variables. Y al revés: no rechazarla no demuestra que se cumpla, sobre todo con pocas comunidades.
5. **La cuenta correcta.** Las dos lo son. La A contesta a cuánto consume Ana y la B, a cuánto paga. Lo incorrecto es mezclar las dos.
6. **Solo el denominador.** No. La clase depende de si la vivienda crece más que los demás bienes, y ninguna de esas dos cosas habría cambiado.
7. **La recta.** La de los inquilinos, que no poseen su casa. En los datos sale recta. La de los propietarios no, pero la imputación también puede doblarla, y no se puede saber cuál es la causa.
8. **La segunda casa.** Tendría más vivienda de la que consume: $w_I>w$. El efecto renta sería positivo: la subida la enriquece.
9. **Composición nula.** Si los recursos no influyeran en la tenencia ($\theta$ igual en todos los regímenes) o si todos dedicaran la misma cuota a vivienda.
10. **Más peso a la opinión.** Subiría. Se perdería menos relación con los ingresos, $\lambda$ sería menor y la elasticidad medida se acercaría a la verdadera.
11. **La media del rango.** Porque nada dice que el valor verdadero esté en el centro. El rango dice lo que se sabe, y una cifra única aparentaría saber más.
12. **La vivienda fijada.** Que el alquiler moviera las otras compras de los inquilinos y no las de los propietarios.

# Preguntas que pueden hacerte en la defensa

**¿Qué aporta el trabajo?** Una forma de medir cuánto cambia la elasticidad de la vivienda por imputar el alquiler con medias, y la prueba de que en los inquilinos, donde se puede comprobar, el efecto es grande. No discute que haya que imputar ni que el total esté mal. Discute que ese dato sirva, hogar a hogar, para comparar a quien ingresa más con quien ingresa menos.

**¿Por qué el AIDS y no otro modelo?** Porque deja que los datos digan si el bien es necesario, porque parte de una función de gasto a la que se le puede añadir una casa, y porque su parte de gasto se estima con una encuesta. El LES, el Rotterdam y el QUAIDS se usan para comparar.

**¿Son causales los resultados?** No. Se comparan hogares distintos en un mismo momento. La única excepción es el experimento con los inquilinos: se cambia su alquiler por una media y todo lo demás queda igual, así que la diferencia solo puede venir de la imputación. Es un efecto sobre la medida, no sobre la conducta.

**¿Cómo se sabe que el INE da un 30 % a la opinión?** El INE publica que mezcla las dos cosas, pero no el peso. Se han probado todos, y solo con el 30 % las respuestas de los hogares resultan cifras redondas, en siete de cada diez casos. Es una deducción muy precisa, y el INE no la ha confirmado.

**¿No es arriesgado aplicar a los propietarios lo aprendido con los inquilinos?** Sí, y por eso el resultado principal de los propietarios es un rango que no lo necesita. La corrección solo dice en qué parte del rango es más probable que esté la cifra.

**¿Cuál es el punto más débil?** El suelo del rango: que quien más ingresa no exagere más el alquiler de su casa. Bastaría con que, al doblarse los ingresos, el hogar exagerara un {{supuestos:2025:escalera:Propiedad sin hipoteca:exageracion|%|0}} o un {{supuestos:2024:escalera:Propiedad sin hipoteca:exageracion|%|0}} % más para que el suelo bajara hasta el dato oficial. La Encuesta de Condiciones de Vida es compatible con el supuesto, pero acaba en 2020.

**¿Por qué ordenar a los hogares por ingresos y no por gasto?** Porque el gasto contiene la vivienda, y su error aparecería a los dos lados de la ecuación. El artículo da también los resultados con los otros dos ejes.

**¿Qué hipótesis no se han resuelto?** Si la curva de los propietarios se dobla por tener una casa fija o por la imputación (H6b), y si el alquiler mueve las otras compras (H9). Decirlo es parte del resultado.

# De la teoría al código

{{rotulo:codigo:Dónde está cada paso}}

| Paso | En el artículo | Programa que lo calcula, en `vivienda/calculos/` |
|:--|:---|:----|
| 1 a 3 | 3.1 a 3.3 | `estimar.py`, `sistema.py` |
| 4 | 3.3, 6.6 y B.5 | `precios.py`, `municipios.py` |
| 5 y 6 | 3.4, 3.5 y 6.5 | `teoria.py`, `tenencia.py` |
| 7 | 3.6 y B.2 | `engel.py` |
| 8 | 3.7 y 6.6 | `engel.py` |
| 9 | 3.8 y 6.5 | `tenencia.py` |
| 10 | 3.9, 6.1 y 6.2 | `imputacion.py`, `metodo_ine.py`, `imputacion_oficial.py` |
| 11 | 6.3 y B.4 | `supuestos.py`, `niveles.py`, `condiciones_vida.py` |
| 12 | 3.10, 6.6 y B.5 | `precios.py` |

::: {custom-style="Nota"}
*Nota.* Las demostraciones completas están en el Anexo A del artículo, y `tests/test_teoria.py` las comprueba con números. Elaboración propia.
:::

**Para leer más, por orden.** Dos trabajos sobre las restricciones y los modelos [@lopez2001; @lorenzo1988]; el artículo original del AIDS [@deaton1980]; Hirsch y Schumacher [-@hirsch2004], que estudian el mismo problema de imputar con medias en los salarios; y Diamond y Diamond [-@diamond2024], que lo encuentran en los alquileres de Estados Unidos.

# Referencias {.unnumbered}

::: {#refs}
:::
