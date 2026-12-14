# Episodio 11: Dónde se atora el descenso de gradiente

**Serie:** Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers
**Duración:** 21:52 (video en inglés)
**Complemento:** notebook de Colab "Episodio 11 - Dónde se atora el descenso de gradiente" (la corrida del punto silla con fracciones exactas: los dos factores, los pasos uno y dos, los 18 pasos, la columna de la pérdida y el inicio justo sobre la cresta; el tramo plano; Pon a prueba lo aprendido 1; la curva de dos valles: la pendiente pieza por pieza, los tres lugares planos, sus alturas y las dos caminatas; Pon a prueba lo aprendido 2; ruido con semilla sobre la cresta y sobre el tramo plano; un tazón contra dos valles; celdas de "Pruébalo tú"; cada número comprobado con un `assert`).

> **Nota.** El descenso de gradiente son tres episodios: la tasa de aprendizaje (episodio 9), la media contra la suma y los minilotes (en inglés, mini-batch; episodio 10), y este, donde se atora. El episodio 10 también prometió el momentum para este episodio. Resuelto a mano necesitaba espacio, así que **el momentum es ahora el episodio 12, El momentum, a mano**, y cada episodio posterior sube un número: la generalización es el episodio 13, los ejemplos de entrenamiento el 14, los tokens y los embeddings el 15, la neurona el 16, la retropropagación el 17, el entrenamiento de principio a fin el 18, las representaciones el 19, contar palabras el 20. El curso tiene 35 episodios.
>
> **Formato.** Predecir y luego revelar, como en el episodio 10: once preguntas terminan cada una con unos segundos de silencio antes de la respuesta, y dos momentos de Pon a prueba lo aprendido, más largos, le piden a quien ve el video que pause (el punto silla con η = 0.5; la curva de dos valles desde z = 2).

---

## Objetivos de aprendizaje

Al terminar este episodio, quien lo vea debe poder:

1. Explicar por qué pendiente cero no quiere decir "en el fondo", usando un punto silla: una dirección se encoge, otra crece, y el centro es plano sin ser un valle.
2. Resolver a mano un paso en un punto silla, encontrar los dos factores, y decir por qué ningún tamaño de paso te mantiene sobre una cresta (el factor es 1 + 2η).
3. Explicar por qué una curva de pérdida plana no es prueba de que el entrenamiento terminó, y qué revisar en su lugar (si las perillas todavía se mueven).
4. Calcular cuánto tarda un tramo plano, y por qué una η más chica lo empeora.
5. Encontrar dónde es cero una pendiente factorizada, distinguir los valles de una cima por sus alturas, y predecir en qué valle termina un inicio.
6. Definir mínimo local y mínimo global, y decir en qué ayuda el ruido de los minilotes y en qué no.
7. Sopesar el mito "el descenso de gradiente siempre llega a la mejor respuesta" contra lo que dicen las fuentes.

## Ejemplos corridos

Dos terrenos de juguete, inventados para este episodio (ve "Qué es ilustrativo").

- **El punto silla:** pérdida f = z₁² − z₂², dos perillas. Pendientes 2z₁ y −2z₂. η = 0.25. Inicio (z₁, z₂) = (1, 0.001).
- **Dos valles:** pérdida f(z) = 3z⁴ + 4z³ − 12z² + 32, una perilla. Pendiente 12z (z − 1)(z + 2). η = 0.01.

La oración de la serie, "The cat sat on the mat because it was tired." ("El gato se sentó en el tapete porque estaba cansado."), no se usa en ningún cálculo de este episodio.

## Notación y palabras

| Símbolo o palabra | Significado |
|---|---|
| pérdida | Qué tan mal está el modelo; aquí, la altura en el terreno |
| pendiente | Qué tan rápido cambia la pérdida cuando se mueve una perilla un poquito (episodio 5) |
| η (eta) | La tasa de aprendizaje, también llamada tamaño de paso |
| factor | El número por el que se multiplica en cada paso (episodio 9) |
| punto silla, cresta | Terreno que se curva hacia arriba en una dirección y hacia abajo en otra; la línea a lo largo de lo alto de su colina (z₂ = 0) |
| mínimo global, mínimo local | El punto más bajo de todos; un valle que solo es el más bajo de su propio vecindario |
| converger, convexa | Asentarse; un solo tazón, sin otras hondonadas |
| costo | La palabra de Goodfellow, Bengio y Courville para pérdida |

Se reutilizan: la regla del paso, nuevo = viejo − η × pendiente (episodio 6); el factor y los excursionistas en la niebla (episodio 9); el minilote y el temblor en el fondo (episodio 10).

## Sección 1: Apertura

**La curva.** La corrida del punto silla desde (1, 0.001) con η = 0.25. La pérdida empieza en más o menos 1, está a menos de 0.01 de cero en el paso 4, y se queda ahí hasta el paso 11. En el paso 18 es más o menos −2.2: "nunca estuvo en el fondo" [deducido].

**Segundo acertijo.** Dos excursionistas salen de lugares cercanos, uno de cada lado de una pequeña cima, con la misma regla y el mismo tamaño de paso. Uno termina con pérdida 0, el otro con pérdida 27 [deducido: la curva de dos valles, inicios ±0.5].

## Sección 2: El punto silla (primera parte)

**El terreno.** z₁² es un valle, como en el episodio 9; −z₂² es el mismo valle de cabeza. Pendientes: 2z₁ y −2z₂ [deducido: la pendiente de z² del episodio 5; comprobada contra un empujoncito numérico en el notebook].

**Los factores.** Con η = ¼: z₁ → z₁ − ¼ × 2z₁ = ½ z₁, y z₂ → z₂ − ¼ × (−2z₂) = 1.5 z₂. En general los factores son 1 − 2η y 1 + 2η. El segundo es mayor que 1 para cualquier η por encima de cero, así que un tamaño de paso más chico solo hace más lento el escape [deducido].

**La corrida** [deducido; fracciones exactas en el notebook]:

| Paso | z₁ | z₂ | Pérdida |
|---|---|---|---|
| 0 | 1 | 0.001 | 1.000 |
| 1 | 0.5 | 0.0015 | 0.250 |
| 2 | 0.25 | 0.00225 | 0.062 (1/16 ≈ 0.06) |
| 3 | 0.125 | 0.0034 | 0.016 |
| 4 | 0.0625 | 0.0051 | 0.004 |
| 5 | 0.031 | 0.0076 | 0.001 |
| 6 | 0.016 | 0.011 | 0.000 |
| 8 | 0.004 | 0.026 | −0.001 |
| 10 | 0.001 | 0.058 | −0.003 |
| 11 | 0.000 | 0.086 | −0.007 |
| 12 | 0.000 | 0.130 | −0.017 |
| 14 | 0.000 | 0.292 | −0.085 |
| 16 | 0.000 | 0.657 | −0.431 |
| 17 | 0.000 | 0.985 | −0.971 |
| 18 | 0.000 | 1.48 | −2.18 |

- La pérdida está a menos de 0.01 de cero en los pasos 4 a 11: ocho pasos.
- z₂ pasa de 1 por primera vez en el paso 18 (el paso 17 se queda cerca, 0.985).
- Por qué 18: 1.5⁶ = 11.39, más o menos 11, "digamos diez", así que z₂ gana un cero cada seis pasos; 0.001 necesita tres.
- Justo sobre la cresta (z₂ = 0): 1.5 × 0 = 0. z₂ se queda en 0 para siempre, z₁ se reduce a la mitad hacia (0, 0), donde las dos pendientes son 0.
- Desde z₂ = 0.000001: unos 6 × 6 pasos; la cuenta exacta es 35.

**El error fácil.** Leer una curva de pérdida plana como terminada. Una curva plana dice que los pasos dejaron de ayudar; no dice por qué. La revisión que ofrece el episodio, "ver si las perillas todavía se mueven", es consejo nuestro, sacado de esta tabla (z₂ crece 17 veces mientras la pérdida está plana) [deducido], no una cita de una fuente.

## Sección 3: El tramo plano

Pendiente 0.001 en todas partes, η = 0.1: cada paso mueve 0.1 × 0.001 = 0.0001, así que una distancia de 1 toma 10,000 pasos. Con η = 0.05 toma 20,000 [deducido]. A diferencia del punto silla, nada crece: cada paso es del mismo tamaño. Esto le pone un número al mito del episodio 9, "una tasa de aprendizaje más chica siempre es más segura".

## Pon a prueba lo aprendido 1

El mismo punto silla, η = 0.5, inicio (1, 0.01). Factores: 1 − 2 × 0.5 = 0 y 1 + 2 × 0.5 = 2. z₁ vale 0 después de un paso. z₂: 0.01, 0.02, 0.04, 0.08. Con η = 0.25, tres pasos llegan a 0.01 × 1.5³ = 0.03375, más o menos 0.03. El paso más grande salió del punto silla más rápido; con η = 1, el valle z² del episodio 9 tiene factor −1 y rebota para siempre [deducido].

## Sección 4: Dos valles (segunda parte)

**La pendiente.** Patrón (el episodio 5 lo demostró para z²): baja la potencia al frente, réstale uno. 3 × 4z³ = 12z³; 4 × 3z² = 12z²; −12 × 2z = −24z; el 32 da 0. Así que la pendiente es 12z³ + 12z² − 24z = 12z (z² + z − 2) = 12z (z − 1)(z + 2) [deducido; comprobada de forma exacta y numérica en el notebook].

**Lugares planos.** Un producto es cero en cuanto una pieza es cero, y solo entonces: z = −2, 0, 1.

**Alturas** [deducido]:

| z | Pérdida | Qué es |
|---|---|---|
| −2 | 48 − 32 − 48 + 32 = 0 | valle profundo: el mínimo global |
| 0 | 32 | cima |
| 1 | 3 + 4 − 12 + 32 = 27 | valle poco profundo: un mínimo local |

El +32 solo levanta la curva para que su punto más bajo sea 0, como una pérdida de verdad.

**Las caminatas, η = 0.01** [deducido]:

| Inicio | Pendiente | Un paso | Se asienta en |
|---|---|---|---|
| 0.5 | 12 × 0.5 × (−0.5) × 2.5 = −7.5 | 0.5 → 0.575 | z = 1, pérdida 27 |
| −0.5 | 12 × (−0.5) × (−1.5) × 1.5 = 13.5 | −0.5 → −0.635 | z = −2, pérdida 0 |

Los inicios están a una distancia de 1. Cuesta abajo apunta lejos de 0 de los dos lados, que es lo que hace de 0 una cima. Un inicio justo en 0 nunca se mueve.

**Los nombres.** La lección de 3Blue1Brown: "there's no guarantee that the local minimum you land in will be the smallest possible value for the cost function" (es decir, no hay garantía de que el mínimo local en el que caes sea el valor más pequeño posible de la función de costo) [S51]. El video dice la frase hasta "smallest possible".

## Pon a prueba lo aprendido 2

Inicio z = 2, η = 0.01: pendiente 12 × 2 × 1 × 4 = 96; paso 0.96; 2 → 1.04; se asienta en z = 1, pérdida 27. Para llegar a pérdida 0: un inicio distinto; un paso más grande que por suerte salte la cima (en el notebook, η = 0.025 desde el mismo inicio termina en el valle profundo, η = 0.02 no, y η = 0.05 se dispara: suerte, no un plan); o algo que lleve al caminante por encima de la cima [deducido].

## Sección 5: Qué hace el ruido (tercera parte)

Del episodio 10: el gradiente de un minilote casi siempre se desvía un poco, en una dirección al azar, incluso en el fondo. En la cresta de juguete eso es el empujoncito: un equilibrio perfecto no dura.

**Un empujoncito, no una cura.** La revisión de Ruder, en la frase siguiente a la que cita el episodio en §3, describe los puntos silla como rodeados por lo general de una meseta donde el gradiente es casi cero en todas las direcciones, lo que hace difícil que el descenso de gradiente estocástico salga de ellos [S58, §3]. Por eso el episodio dice que salir de un punto silla de verdad todavía puede ser lento.

**Los dos lados** [S58, §2.2]: la fluctuación "enables it to jump to new and potentially better local minima" (es decir, le permite saltar a mínimos locales nuevos y quizá mejores), y "complicates convergence to the exact minimum" (es decir, complica la convergencia al mínimo exacto). Ruder sigue diciendo que con una tasa de aprendizaje que baja despacio este segundo problema desaparece, que es por lo que el episodio dice "con un tamaño de paso fijo". En §2.2 Ruder describe actualizaciones con un ejemplo a la vez; un minilote tiene el mismo tipo de ruido, solo que más chico.

El ruido no hace nada por el tramo plano (se promedia; el notebook muestra que 10,000 pasos con ruido todavía cubren una distancia de más o menos 1) y no promete el valle profundo [deducido].

## Mito: "El descenso de gradiente siempre llega a la mejor respuesta"

**Veredicto: falso, con un argumento real a favor.**

- **A favor.** En un solo tazón, con un paso lo bastante chico, sí lo hace. Ruder: el descenso de gradiente por lotes está "guaranteed to converge to the global minimum for convex error surfaces" (es decir, garantizado a converger al mínimo global en superficies de error convexas) [S58, §2.1]. "Con un paso lo bastante chico" es la condición de este episodio (episodio 9), no la redacción de Ruder; "un solo tazón, sin otras hondonadas" es nuestra glosa de convexa.
- **En contra.** Este episodio: una cresta y un valle poco profundo, donde la caminata se queda corta, y un tramo plano, donde avanza a paso de tortuga.
- **¿Qué tan grave es para los modelos reales?** Ruder reporta que Dauphin et al. sostienen que la dificultad viene "not from local minima but from saddle points" (es decir, no de los mínimos locales sino de los puntos silla) [S58, §3, que reporta a Dauphin et al. 2014 [S76]]. El resumen del propio artículo de Dauphin et al. plantea el argumento para problemas de alta dimensión en particular. Es un argumento, no un resultado establecido.
- **Mínimos locales.** Goodfellow, Bengio y Courville parten de la preocupación: los mínimos locales "can be problematic if they have high cost in comparison to the global minimum" (es decir, pueden ser un problema si tienen un costo alto en comparación con el mínimo global). Dicen que si las redes reales tienen muchos mínimos así es una pregunta abierta, y luego escriben que los expertos "now suspect" (es decir, ahora sospechan) que, en redes suficientemente grandes, "most local minima have a low cost function value" (es decir, la mayoría de los mínimos locales tienen un valor bajo de la función de costo) [S59, §8.2.2]. El "now" (ahora) es el de 2016, y "suspect" (sospechar) no es una demostración.

**La pelota.** Cada paso de este episodio no tiene memoria. Una pelota que rueda lleva su velocidad. El episodio solo pregunta qué haría eso en el tramo plano, el punto silla y la pequeña cima; las respuestas, con números, son el episodio 12.

## Qué es ilustrativo

- **Los dos terrenos son de juguete.** El punto silla z₁² − z₂² y la curva 3z⁴ + 4z³ − 12z² + 32 se inventaron para este episodio para que cada paso se pueda hacer a mano. No son la pérdida de ningún modelo.
- **La "pérdida" del punto silla baja de cero, lo que una pérdida de verdad no puede.** Los errores al cuadrado y la sorpresa nunca son negativos. El punto silla no tiene piso (−2.18 en el paso 18, y sigue bajando), así que sus números son alturas, y la tabla se detiene en el paso 18. En una pérdida de verdad hay un valle más abajo.
- **Las cuentas de pasos pertenecen a estos juguetes.** 18, 35 y 10,000 salen del inicio, la pendiente y la η elegidos. Lo que se traslada es el patrón: crecimiento por un factor en un punto silla, el mismo paso diminuto en un tramo plano.
- **La demostración del ruido es un sustituto.** El notebook le agrega un pequeño error aleatorio a una pendiente; no es un minilote de datos reales. Sus cuentas dependen de la semilla y del tamaño del error.
- **Los terrenos de pérdida reales tienen millones de direcciones, no una o dos.** Las fuentes de arriba difieren en el énfasis sobre qué obstáculo importa más ahí, y el episodio las reporta como argumentos y sospechas, no como hechos sobre todos los modelos.

## Números deducidos (todos comprobados con un assert en el notebook)

| Cantidad | Cálculo | Valor |
|---|---|---|
| Factores del punto silla, η = 0.25 | 1 − 2η; 1 + 2η | ½; 1.5 |
| Paso 1 desde (1, 0.001) | ¼ × 2 = 0.5; ¼ × (−0.002) = −0.0005 | (0.5, 0.0015); pérdida 0.25 |
| Paso 2 | reducir a la mitad; × 1.5 | (0.25, 0.00225); pérdida 1/16 ≈ 0.06 |
| Pérdida a menos de 0.01 de cero | pasos | 4 a 11 (8 pasos) |
| z₂ pasa de 1 | 1.5⁶ ≈ 11; 3 × 6 | paso 18 (z₂ = 1.48; paso 17: 0.985) |
| Pérdida en el paso 18 | 0.000² − 1.478² | −2.18 (más o menos −2.2) |
| Inicio justo en la cresta | 1.5 × 0 | nunca se va |
| Inicio z₂ = 0.000001 | unos 6 × 6 | 35 pasos |
| Tramo plano | 0.1 × 0.001; 1 ÷ 0.0001; η a la mitad | 0.0001; 10,000; 20,000 |
| Pon a prueba lo aprendido 1, η = 0.5 | 1 − 1; 1 + 1; duplicar desde 0.01 | factores 0 y 2; 0.08 después de tres pasos; más o menos 0.03 con η = 0.25 |
| Pendiente de la curva de dos valles | 12z³ + 12z² − 24z | 12z (z − 1)(z + 2) |
| Lugares planos y alturas | f(−2), f(0), f(1) | −2, 0, 1; 0, 32, 27 |
| Caminata desde 0.5 | pendiente −7.5; paso 0.075 | 0.575; termina en 1, pérdida 27 |
| Caminata desde −0.5 | pendiente 13.5; paso 0.135 | −0.635; termina en −2, pérdida 0 |
| Pon a prueba lo aprendido 2, desde 2 | pendiente 96; paso 0.96 | 1.04; termina en 1, pérdida 27 |
| Pruébalo, desde −3 | pendiente −144; paso 1.44 | −1.56; termina en −2, pérdida 0 |
| Ruido sobre la cresta (con semilla) | 200 corridas, error de más o menos una millonésima | todas se van, después de 35 a 51 pasos, más o menos la mitad hacia cada lado |

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S58 | Ruder, "An overview of gradient descent optimization algorithms," arXiv:1609.04747 (v1 2016; v2 Jun 15, 2017). https://arxiv.org/abs/1609.04747 | §2.1: batch gradient descent "guaranteed to converge to the global minimum for convex error surfaces". §2.2: the fluctuation "enables it to jump to new and potentially better local minima" and "complicates convergence to the exact minimum". §3: Dauphin et al. [S76] argue the difficulty comes "not from local minima but from saddle points"; saddle points sit in plateaus that are hard to leave |
| S76 | Dauphin et al., "Identifying and attacking the saddle point problem in high-dimensional non-convex optimization," arXiv:1406.2572 (2014). https://arxiv.org/abs/1406.2572 | The argument Ruder reports in §3; the abstract was read to check that Ruder's summary is fair to it |
| S59 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 8, §8.2.2 (local minima). https://www.deeplearningbook.org/contents/optimization.html | Local minima "can be problematic if they have high cost in comparison to the global minimum"; experts "now suspect" that for sufficiently large networks "most local minima have a low cost function value" |
| S51 | 3Blue1Brown, "Gradient descent, how neural networks learn," *Neural networks*, Chapter 2 (Oct 16, 2017). https://www.3blue1brown.com/lessons/gradient-descent | "no guarantee that the local minimum you land in will be the smallest possible value for the cost function" (the written lesson) |

Cada frase citada es corta y se comprobó palabra por palabra contra la fuente. Se dan números de sección porque los números de página cambian entre ediciones y copias web.

Referencias a episodios: episodio 5 (la pendiente de z², y el patrón de las potencias), episodio 6 (la regla del paso: nuevo = viejo − η × pendiente), episodio 9 (el factor; los excursionistas en la niebla; el mito "una tasa de aprendizaje más chica siempre es más segura"; el valle z² que rebota con η = 1), episodio 10 (el ruido de los minilotes y el temblor en el fondo; la promesa del momentum, ahora el episodio 12).

**Siguiente.** Episodio 12, El momentum, a mano: la pelota que rueda sobre el tramo plano, el punto silla y los dos valles de este episodio. Ya salió: [página del episodio](../Episodio%2012%20-%20El%20momentum%2C%20a%20mano/) · [notebook](../Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb).
