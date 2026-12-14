# Episodio 10: Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes

**Serie:** Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers
**Duración:** 17:47 (video en inglés)
**Complemento:** notebook de Colab "Episodio 10 - Descenso de gradiente, 2 de 2" (el experimento con la recta A, media contra suma; los gradientes por punto y los dos pasos con fracciones exactas; la curvatura de la pérdida media, los límites seguros 2/c_max, un barrido de η y la regla "η en la suma = N × η en la media"; la comprobación 1; extracciones de minilotes (en inglés, mini-batch), con todos los minilotes de uno, dos y ocho enumerados; muestreo con y sin regresar el punto; 100 veces los ejemplos; la recta B y pasos con minilotes en el fondo con una η fija y una que se encoge; la comprobación 2; cada número comprobado con un `assert`).

> **Nota.** El descenso de gradiente, 2 de 2, se dividió otra vez. El informe del episodio 9 le dio al "episodio 10, descenso de gradiente, 2 de 2" toda la segunda mitad del archivo de investigación: los pasos 4 a 6 del Laboratorio de matemáticas, la sección 4 (minilotes), la sección 5 (lo que el descenso de gradiente no promete) y los otros dos mitos. **El episodio 10 es ahora solo esto:** el paso 4 del Laboratorio de matemáticas (la escala 1/N de la media contra la suma), el paso 5 y la sección 4 (gradientes de minilotes: insesgados, ruidosos, la regla de 1/√, el ruido en un mínimo), y el inciso (c) de la comprobación del archivo de investigación, la suma de cuatro copias de 3z². **El episodio 11, dónde se atora el descenso de gradiente,** se queda con la sección 5 (puntos silla, regiones planas, valles que no son el más profundo) y el mito de que el descenso de gradiente siempre llega a la mejor respuesta. **El momentum,** la referencia del paso 6, se prometió para el episodio 11 en este video y luego tuvo su propio episodio: **episodio 12, El momentum, a mano.** **La generalización es ahora el episodio 13.**
>
> **Numeración.** Por las dos divisiones, cada tema posterior al descenso de gradiente tiene un número más alto que en el plan original. El orden actual, que el informe del episodio 9 también enumera: 11 dónde se atora el descenso de gradiente, 12 momentum, 13 generalización, 14 ejemplos de entrenamiento, 15 tokens y embeddings, 16 la neurona, 17 retropropagación, 18 el entrenamiento de principio a fin (Adam), 19 representaciones, 20 contar palabras. (Actualizado cuando salió el episodio 11: el momentum pasó a ser el episodio 12, lo que subió un número más todos los siguientes.) Las referencias anteriores no cambian: episodio 5 (derivadas), episodio 6 (el gradiente), episodio 7 (la pérdida, tres puntos), episodio 8 (máxima verosimilitud, entropía cruzada), episodio 9 (la tasa de aprendizaje).
>
> **Formato.** Nuevo en este episodio: predecir y luego revelar. Cinco preguntas cortas terminan cada una con unos segundos de silencio antes de la respuesta (la apuesta de la apertura, las pendientes del punto 1, el paso sobre la suma, el promedio a la larga de las extracciones, los nueve pares), y dos momentos de Pon a prueba lo aprendido, más largos, le piden a quien ve el video que haga una pausa (la suma de cuatro copias de 3z²; las pendientes 0, 3, 9).

---

## Objetivos de aprendizaje

Al terminar este episodio, quien lo vea debe poder:

1. Calcular a mano el gradiente de un punto (−2 × entrada × error para W, −2 × error para β) y combinar los gradientes por punto como media y como suma.
2. Explicar por qué el gradiente de la suma es N veces el gradiente de la media, por qué eso hace el paso seguro N veces más chico, y predecir si una η dada se asienta o explota con cada uno.
3. Decir qué es un minilote, y por qué su gradiente es insesgado (acierta en promedio) cuando las elecciones son al azar.
4. Calcular la varianza del gradiente de un minilote en un ejemplo pequeño, y explicar por qué la falla típica solo se encoge como 1/√(tamaño del lote), de modo que muchos pasos rápidos le ganan a unos cuantos perfectos.
5. Explicar por qué un paso con un minilote todavía se mueve en un mínimo, y por qué la tasa de aprendizaje se baja con el tiempo.

## Ejemplo corrido

Los tres puntos del episodio 7: (u, y) = (1, 2), (2, 4), (3, 5), N = 3, modelo ŷ = W·u + β, pérdida = la media de los errores al cuadrado. La **recta A** es W = 2, β = 0 (errores 0, 0, −1; pérdida 1/3). La **recta B** es el mejor ajuste, W = 1.5, β = 2/3 (pérdida 1/18).

La oración de toda la serie, "The cat sat on the mat because it was tired." ("El gato se sentó en el tapete porque estaba cansado."), no se usa en ningún cálculo de este episodio. El modelo de lenguaje entra solo como escala: N son miles de millones de palabras.

## Notación nueva

| Símbolo o palabra | Significado |
|---|---|
| error | La altura del punto menos la altura de la recta, y − ŷ. Negativo quiere decir que la recta queda demasiado alta |
| media, suma | Las dos formas de combinar las N penalizaciones (y por lo tanto los N gradientes por punto) |
| lote completo, minilote | Los N términos; un puñado pequeño y al azar de ellos |
| tamaño del lote | Cuántos términos hay en un minilote (la N′ del registro de la serie; la `m` del notebook). Sin símbolo en pantalla |
| estocástico | Aleatorio: cada paso usa un minilote al azar |
| insesgado | Casi siempre se equivoca en una extracción, pero acierta en promedio |
| varianza | La distancia promedio al cuadrado a la media |
| falla típica | √varianza: la desviación estándar del gradiente del minilote (el "error estándar" de la media de Goodfellow) |
| c_max | La mayor curvatura de la pérdida: el mayor valor propio de su matriz de curvatura. Solo en el notebook; el video dice "el notebook calcula el límite seguro". No es λ, que es el cargo de peso (weight decay) del episodio 13 |

Se reutilizan: θ, η, κ y el factor 1 − 2ηκ (ep. 9); el gradiente (ep. 6); L, N, los tres puntos, u, y, W, β, las rectas A y B (ep. 7); la entropía cruzada (ep. 8).

## Sección 1: Apertura

**El experimento.** Recta A, η = 0.1. Un paso sobre la pérdida media: 1/3 → 2/15 ≈ 0.133. Cambia una palabra, media → suma, con los mismos puntos, la misma recta y la misma η: medida como el error cuadrático medio, la pérdida pasa a 1.2, luego a 5.947, luego a 31.71 (el video dice 5.95 y 31.7) [deducido].

**Segundo acertijo.** Un modelo de lenguaje aprende de miles de millones de palabras, pero nunca las mira todas antes de dar un paso. **Analogía (original):** una chef que prueba a cucharadas un guiso con trozos. Revolver = barajar; una cucharada = un minilote; una cucharada puede ser casi puro caldo, y la siguiente casi pura papa.

## Sección 2: Recordatorio del episodio 9

El valle κz²: z es la distancia al fondo, κ lo empinado, η el tamaño de paso (la tasa de aprendizaje). Cada paso multiplica z por 1 − 2ηκ, así que η tiene que quedarse debajo de 1/κ. "Mientras más empinado el valle, más chico el paso seguro" [ep. 9; deducido].

## Laboratorio de matemáticas, paso 1: un punto a la vez

La pérdida es el promedio de N penalizaciones, error². La derivación es lineal, así que la pendiente de un promedio es el promedio de las pendientes [deducido; comprobado numéricamente en 100 rectas al azar en el notebook].

Para un punto, con error e = y − (W·u + β): ∂(e²)/∂W = −2·u·e y ∂(e²)/∂β = −2·e [deducido: regla de la cadena; la regla de la potencia del ep. 5 da el 2].

En la recta A [deducido; fracciones exactas en el notebook]:

| Punto | Error | Gradiente (W, β) |
|---|---|---|
| 1 | 0 | (0, 0) |
| 2 | 0 | (0, 0) |
| 3 | 5 − 6 = −1 | (−2 × 3 × (−1), −2 × (−1)) = (6, 2) |

Media: (2, 2/3). Suma: (6, 2). La misma dirección, exactamente N = 3 veces más largo.

## Laboratorio de matemáticas, paso 2: los dos pasos, η = 0.1

| | (W, β) nuevos | Errores | Puntuación (MSE) |
|---|---|---|---|
| Media | (1.8, −1/15) | 4/15, 7/15, −1/3 | 2/15 ≈ 0.133 |
| Suma | (1.4, −0.2) | 0.8, 1.4, 1 | (0.64 + 1.96 + 1)/3 = 3.6/3 = 1.2 |

La puntuación es el error cuadrático medio las dos veces, así que las dos corridas se comparan en la misma escala [deducido].

## Laboratorio de matemáticas, paso 3: por qué

La pérdida de la suma es N veces la pérdida de la media, así que cada pendiente, y cada curvatura, es N veces más grande. La pérdida media en (W, β) es un tazón cuadrático con matriz de curvatura (matriz hessiana) (2/N)·XᵀX = (2/3)·[[14, 6], [6, 3]]. A lo largo de una dirección de curvatura c (un vector propio de esa matriz, con valor propio c), un paso multiplica la distancia al fondo por 1 − ηc, así que el descenso de gradiente se asienta exactamente cuando η < 2 ÷ c_max, donde c_max es la mayor curvatura. Es el η < 1/κ del episodio 9 con κ = c/2 [deducido].

- Media: c_max = (17 + √265)/3 ≈ 11.093 (κ = 5.546, como en el episodio 9), **límite seguro 0.1803**.
- Suma: c_max ≈ 33.279, **límite seguro 0.0601** = 0.1803 ÷ 3.
- η = 0.1 queda entre los dos. Barrido en el notebook: la media se asienta con 0.18 y diverge con 0.19; la suma se asienta con 0.06 y diverge con 0.065 [deducido; comprobado numéricamente].

**La regla.** η en la suma es la misma caminata que N·η en la media (trayectorias idénticas, comprobadas con un assert). Así que 0.1 en la suma de tres puntos = 0.3 en la media, más allá de 0.18 [deducido].

**Analogía (original).** Una maestra que ajusta la clase de mañana con el examen de hoy: el promedio del grupo, o el total de los puntos que fallaron los treinta alumnos (treinta veces más grande). El total no está mal; ella tendría que reaccionar treinta veces más suave, y cambiar eso cada vez que cambie el tamaño del grupo.

**En el código de verdad.** `torch.nn.CrossEntropyLoss` de PyTorch trae `reduction='mean'` como valor por defecto [S62]. **Error común:** copiar una tasa de aprendizaje sin revisar si la pérdida es una media o una suma. La afirmación "la media es lo usual porque el mismo tamaño de paso sigue funcionando cuando cambia la cantidad de datos" es una explicación nuestra, que el notebook muestra (tres puntos contra treinta: el límite de la media no se mueve, el de la suma baja diez veces) [deducido], no una cita de una fuente.

## Pon a prueba lo aprendido 1

f(z) = 3z² (episodio 9: η = 0.1 da el factor 0.4 y se asienta). La suma de cuatro copias es 12z², así que κ = 12 y el límite seguro es 1/12 ≈ 0.083. Con η = 0.1: 2 × 0.1 × 12 = 2.4; 1 − 2.4 = −1.4. Cada paso cae del otro lado, 1.4 veces más lejos [deducido]. Es el inciso (c) de la comprobación del archivo de investigación.

## Sección 3: Minilotes

**El problema.** Con N en los miles de millones, un paso con el lote completo necesita una pendiente para cada término. Ruder: el descenso de gradiente por lotes "can be very slow and is intractable for datasets that do not fit in memory" (es decir, puede ser muy lento y es inmanejable con conjuntos de datos que no caben en la memoria) [S58, §2.1].

**La idea.** Baraja, toma un puñado pequeño y al azar (un minilote), promedia esas pendientes, da el paso y repite. Ruder: "Mini-batch gradient descent is typically the algorithm of choice when training a neural network…" (es decir, el descenso de gradiente con minilotes suele ser el algoritmo preferido para entrenar una red neuronal) y "Common mini-batch sizes range between 50 and 256, but can vary for different applications." (es decir, los tamaños comunes de minilote van de 50 a 256, pero pueden variar según la aplicación) [S58, §2.3]. El video cita solo "the algorithm of choice" y no da tamaños de lote.

**¿La dirección está equivocada?** En cada paso, un poquito. La imagen de 3Blue1Brown, de la sección sobre descenso de gradiente estocástico de "What is backpropagation really doing?": alguien que baja la cuesta tropezando a toda prisa, contra alguien que calcula con cuidado la dirección exacta cuesta abajo antes de cada paso lento [S60]. La narración la parafrasea y la separa de los tres excursionistas del episodio 9 (aquellos diferían en la zancada; este difiere en la puntería).

## Laboratorio de matemáticas, paso 4: insesgado

Pendientes de W en la recta A: 0, 0, 6. Gradiente completo: 2. Un minilote de uno da 0, 0 o 6, cada uno una tercera parte de las veces, y nunca 2. Promedio a la larga: (0 + 0 + 6)/3 = 2 [deducido]. Notebook: una corrida con semilla de 60 extracciones promedia 2.6, y 60,000 extracciones promedian 1.997.

Insesgado = casi siempre se equivoca en una extracción, pero acierta en promedio. Necesita elecciones al azar: Goodfellow et al. subrayan que los minilotes deben seleccionarse al azar [S59, §8.1.3].

## Laboratorio de matemáticas, paso 5: el ruido

Varianza = la distancia promedio al cuadrado a la media [deducido; todo por enumeración exacta en el notebook]:

| Tamaño del lote | Todos los lotes igual de probables | Varianza | Falla típica |
|---|---|---|---|
| 1 | 3: valores 0, 0, 6 | (4 + 4 + 16)/3 = 24/3 = 8 | √8 ≈ 2.83 |
| 2, regresando | 9 pares: promedio 0 (4 pares), 3 (4 pares), 6 (1 par) | (4×4 + 4×1 + 1×16)/9 = 36/9 = 4 | 2 |
| 8, regresando | 3⁸ = 6,561 | 1 | 1 |

La varianza es (varianza de una extracción)/(tamaño del lote); la falla típica baja como 1/√(tamaño del lote). Ocho veces los datos, y la falla ni siquiera bajó a una tercera parte (2.83 → 1).

Goodfellow et al. comparan un gradiente estimado con 100 ejemplos contra uno con 10,000: 100 veces más cómputo, con el error estándar reducido solo por un factor de 10 [S59, §8.1.3]. Con nuestras pendientes: √(8/100) = 0.2828 contra √(8/10,000) = 0.0283.

## Pon a prueba lo aprendido 2

Pendientes 0, 3, 9. Promedio (0 + 3 + 9)/3 = 4. Distancias 4, 1, 5; cuadrados 16, 1, 25; total 42; varianza 14. Dos por lote: 7. Falla típica √14 ≈ 3.74 → √7 ≈ 2.65 (el video dice más o menos 3.7 y más o menos 2.6): un factor de √2, no de 2 [deducido].

## Sección 4: Todavía en movimiento en el fondo

Recta B (W = 1.5, β = 2/3): errores −1/6, 1/3, −1/6. Pendientes de W por punto 1/3, −4/3, 1 (suma 0); pendientes de β por punto 1/3, −2/3, 1/3 (suma 0). El gradiente completo es cero, pero el de ningún punto por sí solo lo es, así que un paso con un minilote todavía se mueve [deducido].

Goodfellow et al.: el estimador de gradiente del SGD introduce un ruido que "does not vanish even when we arrive at a minimum" (es decir, no desaparece ni siquiera cuando llegamos a un mínimo), así que es necesario bajar poco a poco la tasa de aprendizaje [S59, §8.3.1].

Notebook (con semilla, 3,000 pasos con minilotes de uno empezando exactamente en la recta B): con una η fija de 0.05, la distancia típica a la recta B se queda cerca de 0.08; con η = 0.05/(1 + paso/100) baja de 0.027 a 0.014; el lote completo no se mueve para nada. Ilustrativo: los valores dependen de la semilla y del calendario, y no están en el video.

## Sección 5: Resumen e inténtalo

**Resumen.** El gradiente de un promedio es el promedio de los gradientes. Suma en lugar de promediar y cada pendiente se vuelve N veces más grande: el valle es N veces más empinado, así que el paso seguro es N veces más chico. Un minilote promedia un puñado al azar: casi siempre se equivoca en una extracción, acierta en promedio, con una falla típica que se encoge como 1/√(tamaño del lote), así que muchos pasos rápidos le ganan a unos cuantos perfectos.

**Inténtalo.** En el notebook, corre la recta A con la media y con la suma; saca minilotes de uno, dos y ocho; inventa tres pendientes y calcula la varianza a mano. El error que debes evitar: reusar una tasa de aprendizaje sin revisar si la pérdida es una media o una suma.

**Después de esto, puedes explicar…**
- Por qué la misma η puede ser tranquila con una media y explosiva con una suma.
- Por qué la media es lo usual.
- Qué es un minilote, y por qué su gradiente es insesgado pero ruidoso.
- Por qué cien veces los datos compran solo diez veces la precisión, y por qué la tasa de aprendizaje se baja con el tiempo.

**Siguiente.** Episodio 11, dónde se atora el descenso de gradiente: puntos silla, el tramo plano y valles que no son el más profundo. El video también promete el momentum para el episodio 11; el momentum es ahora el episodio 12, El momentum, a mano.

## Plan visual

| Momento | Imagen | Origen de la idea |
|---|---|---|
| Apertura | Los tres puntos y la recta A; un paso dorado (media), luego pasos coral (suma); una tarjeta de "tu intuición" con cuenta regresiva | Original |
| Chef | Una chef probando a cucharadas un guiso con trozos | Original |
| Pendientes por punto | Líneas de la hoja de ejercicios, una por frase hablada: −2 × 3 × (−1) = 6 | Original |
| Media contra suma | Dos flechas, la misma dirección, una tres veces más larga; las dos rectas con su paso | Original |
| Por qué | La recta numérica de η con los dos límites y 0.1 entre ellos | Original; la recta numérica del episodio 9 |
| Maestra | El promedio del grupo contra el total de treinta alumnos | Original |
| Minilote | Revolver, una cucharada, un paso; el excursionista que tropieza | Original; la idea es solo de 3Blue1Brown [S60] |
| Extracciones | Extracciones de 0, 0, 6 que se van apilando; el promedio corrido asentándose en 2 | Original |
| Varianza | Las tres extracciones, los nueve pares, las barras de la falla típica para uno, dos y ocho | Original |
| Recta B | Tres pendientes por punto que se cancelan; un temblor en el fondo del tazón | Original |

Colores: dorado = la media, el foco, lo correcto; coral = la suma, la explosión, el ruido; acero = datos neutros. Las gráficas del notebook usan los mismos tres.

## Números deducidos (todos comprobados con un assert en el notebook)

| Cantidad | Cálculo | Valor |
|---|---|---|
| Recta A | errores y − (2u + 0); media de los cuadrados | 0, 0, −1; 1/3 |
| Gradientes por punto en la recta A | (−2·u·e, −2·e) | (0, 0), (0, 0), (6, 2) |
| Gradiente de la media y de la suma | promedio; total | (2, 2/3); (6, 2) = 3 × la media |
| Paso con la media, η = 0.1 | (2, 0) − 0.1 × (2, 2/3) | W 1.8, β −1/15 ≈ −0.07; errores 4/15, 7/15, −1/3 (≈ 0.27, 0.47, −0.33); MSE 2/15 ≈ 0.133 |
| Paso con la suma, η = 0.1 | (2, 0) − 0.1 × (6, 2) | W 1.4, β −0.2; errores 0.8, 1.4, 1; cuadrados 0.64, 1.96, 1; total 3.6; MSE 1.2 |
| Más pasos con la suma | repetir; medir como MSE | 5.947 (5.95), 31.71 (31.7) |
| Curvatura de la pérdida media | (2/3)·[[14, 6], [6, 3]]; c_max = (17 + √265)/3 | 11.093 (κ = 5.546) |
| Límite seguro, media | 2/c_max | 0.1803 (≈ 0.18) |
| Límite seguro, suma | 2/(3 c_max) | 0.0601 (≈ 0.06) |
| Barrido de η | se asienta / diverge | media 0.18 / 0.19; suma 0.06 / 0.065 |
| La regla | η en la suma = N·η en la media | 0.1 → 0.3 (más allá de 0.18); trayectorias idénticas |
| Más datos | treinta puntos (diez copias) | el límite de la media no cambia, 0.1803; límite de la suma 0.0060 |
| Pon a prueba lo aprendido 1 | 4 × 3z²; 1/12; 1 − 2 × 0.1 × 12 | 12z²; 0.083; 2.4; −1.4 (una copia: 0.4) |
| Extracciones de 0, 0, 6 | promedio a la larga | 2; con semilla: 2.6 tras 60 extracciones, 1.997 tras 60,000 |
| Varianza, lote de 1 | (4 + 4 + 16)/3 | 8; falla típica 2.83 |
| Varianza, lote de 2 (regresando) | 9 pares: 0 ×4, 3 ×4, 6 ×1; 36/9 | 4; falla típica 2 |
| Varianza, lote de 8 (regresando) | los 6,561 lotes | 1; falla típica 1 |
| Pares sin regresar | 3 pares: promedios 0, 3, 3 | media 2; varianza 2 |
| Factor de población finita | (N − m)/(N − 1) | 1/2 para N = 3, m = 2; 0.9831 para N = 60; 0.99999992 para N = 3 mil millones, m = 256 |
| 100 contra 10,000 ejemplos | √(8/100), √(8/10,000) | 0.2828, 0.0283: 10 veces más chico con 100 veces el trabajo |
| Recta B | errores; pendientes de W por punto; pendientes de β | −1/6, 1/3, −1/6; 1/3, −4/3, 1 (suma 0); 1/3, −2/3, 1/3 (suma 0); MSE 1/18 |
| Temblor en la recta B (con semilla) | 3,000 pasos, lote de uno | η fija: 0.085 y luego 0.077; η que se encoge: 0.027 y luego 0.014 |
| Pon a prueba lo aprendido 2 | pendientes 0, 3, 9 | promedio 4; cuadrados 16, 1, 25; total 42; varianza 14; pares 7; √14 ≈ 3.74, √7 ≈ 2.65 |

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S58 | Ruder, "An overview of gradient descent optimization algorithms," arXiv:1609.04747 (v1 2016; v2 Jun 15, 2017). https://arxiv.org/abs/1609.04747 | §2.1: "batch gradient descent can be very slow and is intractable for datasets that do not fit in memory". §2.3: "Mini-batch gradient descent is typically the algorithm of choice when training a neural network…"; "Common mini-batch sizes range between 50 and 256, but can vary for different applications." |
| S59 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 8, §8.1.3 and §8.3.1. https://www.deeplearningbook.org/contents/optimization.html | §8.1.3: 100 against 10,000 examples needs 100 times more computation and reduces the standard error only by a factor of 10; minibatches must be selected randomly. §8.3.1: noise that "does not vanish even when we arrive at a minimum"; it is necessary to gradually decrease the learning rate. Web text; cite by section |
| S60 | 3Blue1Brown, "Backpropagation, intuitively" (the YouTube title is "What is backpropagation really doing?"), *Neural networks*, Chapter 4 (Nov 3, 2017). https://www.3blue1brown.com/lessons/backpropagation | The stochastic gradient descent section: quick, stumbling steps downhill against carefully calculated slow ones. Idea only; paraphrased |
| S62 | PyTorch documentation (version 2.15), `torch.nn.CrossEntropyLoss`. https://docs.pytorch.org/docs/2.15/generated/torch.nn.CrossEntropyLoss.html | The default is `reduction='mean'`. Read at the version-2.15 page, matching requirements.txt |

Referencias a episodios: episodio 5 (derivadas; la regla de la potencia), episodio 6 (el gradiente), episodio 7 (la pérdida; los tres puntos, las rectas A y B, el error cuadrático medio), episodio 8 (entropía cruzada; la media, no la suma, fija la escala del gradiente), episodio 9 (el valle κz², el factor 1 − 2ηκ, η < 1/κ; f = 3z² con factor 0.4; el κ = 5.546 de los tres puntos). Las fuentes de los puntos silla, las regiones planas y los mínimos locales están en el [informe del episodio 11](../Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/research-brief.md).

## Puntos pendientes

- **Con o sin regresar el punto.** El video y las celdas principales del notebook sacan con reemplazo ("regresa el punto"), lo que da la regla limpia varianza = (varianza de una extracción)/(tamaño del lote) y permite que un lote de ocho salga de tres puntos. El entrenamiento real casi siempre baraja y muestrea sin reemplazo dentro de una época. Con tres puntos y pares, eso cambia la varianza de 4 a 2 (factor (N − m)/(N − 1) = 1/2); con N grande, el factor es 1 con muchos decimales. El notebook tiene una nota y una celda sobre esto; el video no lo menciona. Agrega una línea a la descripción si alguien lo pregunta.
- **"Error" = punto − recta.** El error es y − ŷ en todo el episodio (la convención del episodio 7), así que el error de la recta A en el punto 3 es −1 y las pendientes llevan un signo menos: −2 × entrada × error. Muchos textos usan ŷ − y, lo que cambia el signo del error y quita el menos de la pendiente. Los gradientes son los mismos de las dos formas.
- **Límite seguro = 2 ÷ c_max.** El video dice "el notebook calcula el límite seguro". Es 2 ÷ c_max, donde c_max es la mayor curvatura (el mayor valor propio de la matriz de curvatura); es el 1/κ del episodio 9 con κ = c_max/2. Los valores 0.1803 y 0.0601 son para este tazón (cuadrático exacto); "seguro" quiere decir que el paso repetido se asienta, no que sea rápido. Con η = 0.18 la caminata se asienta muy despacio (factor −0.997 en la dirección empinada).
- La insesgadez se muestra aquí para la media de entrenamiento (elecciones uniformes al azar, enumeración exacta). Goodfellow §8.1.3 la enuncia para el gradiente del error de generalización con muestras nuevas; el episodio cita a Goodfellow solo para la selección al azar, la comparación de 100 contra 10,000 y el ruido en un mínimo.
- La comparación de Goodfellow trata del error estándar de la media; el video dice "typical error" y "typical miss" (es decir, error típico y falla típica). La redacción de §8.1.3 y §8.3.1 más allá de la frase citada está parafraseada aquí; revisa la edición impresa antes de citar más.
- PyTorch: con objetivos de índice de clase, sin pesos por clase y sin objetivos ignorados, `reduction='mean'` divide entre el tamaño del lote. La página se leyó en la URL de la versión 2.15 (la versión de requirements.txt, torch==2.15.0); la URL estable se mueve con cada versión.
- La imagen de 3Blue1Brown está parafraseada en la narración ("stumbles a bit left and right, but always leaning downhill", es decir, tropieza un poco a la izquierda y a la derecha, pero siempre inclinándose cuesta abajo); no la presentes como cita.
- La simulación de η fija contra η que se encoge en la recta B y las 60 / 60,000 extracciones son ilustraciones con semilla, no números del video.
- El informe del episodio 9 enumeró primero el "episodio 10" como el que cubría también los puntos silla, las regiones planas y los mínimos locales, y la generalización como el episodio 11; ya se actualizó. Esos temas son el episodio 11, el momentum es el episodio 12 y la generalización es el episodio 13. (La página del episodio 9 solo promete la media contra la suma y los minilotes, que sigue siendo correcto.) Falta definir los calendarios de la tasa de aprendizaje y "época" (el episodio 11 no lo hizo; el episodio de entrenamiento de principio a fin es el lugar probable).
