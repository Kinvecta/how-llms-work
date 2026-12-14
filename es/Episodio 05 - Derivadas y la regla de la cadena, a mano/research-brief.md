# Episodio 5: Cálculo para el aprendizaje, 1 de 2: derivadas y la regla de la cadena, a mano

> La investigación de *Cálculo para el aprendizaje* cubre los dos episodios. Durante la producción el tema se dividió en dos episodios para poder resolver cada paso más despacio. Este episodio (14:43 en el video en español; 13:09 en el video en inglés) usa las secciones sobre la derivada como pendiente, la regla de la cadena del cálculo y el Laboratorio de matemáticas, además de una demostración en tres líneas de la regla de la potencia para z² y la regla del cociente a través del softmax. El [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) usa las secciones sobre derivadas parciales, el gradiente, el paso y el mito.

Los hechos detrás de los episodios 5 y 6, con sus fuentes. El [notebook complementario](notebook.ipynb) de esta carpeta reproduce los números resueltos.

## Objetivos de aprendizaje

Al terminar los dos episodios, quien los vea debe poder:

1. Leer f′(z) como la pendiente de f en z, y usar f(z + Δ) ≈ f(z) + Δ·f′(z) para un cambio pequeño Δ.
2. Aplicar la regla de la cadena del cálculo, d/dz f(g(z)) = f′(g(z))·g′(z), y mantenerla separada de la regla de la cadena de la probabilidad.
3. Calcular el gradiente de una función de dos variables, y decir hacia dónde apunta.
4. Explicar por qué un paso pequeño en contra del gradiente baja una función, y por qué importa que sea "pequeño".

## Ejemplo de toda la serie

> "El gato se sentó en el tapete porque estaba cansado." (En inglés: "The cat sat on the mat because it was tired.")

El episodio 4 dio la sorpresa de "tapete" después de "El gato se sentó en el" como −ln 0.30 = 1.204 nats [S31], usando su modelo A de juguete, de cuatro palabras (ilustrativo; tapete 0.30, piso 0.20, sofá 0.15, otro 0.35), y no las mediciones de GPT-2 del episodio 1. Este episodio empuja esa sorpresa hacia abajo y sigue cómo se mueven la probabilidad y la sorpresa cuando se empuja la puntuación z de "tapete" en el modelo.

En este episodio la cantidad −ln p se llama **sorpresa**, el término que definió el episodio 4. Todavía no se llama pérdida; la pérdida L se define en el episodio 7 como la media de estos términos. Los números crudos que el softmax convierte en probabilidades se siguen llamando puntuaciones (el vector de puntuaciones h del episodio 4). La puntuación z de "tapete" es una de ellas.

## Notación nueva

| Símbolo | Significado |
|---|---|
| z | Variable del cálculo: un número, o z = (z₁, z₂) para dos entradas. En el ejemplo de toda la serie, z es la puntuación de "tapete" (una entrada de h). No es la z de Goodfellow |
| f, g | Funciones genéricas. f(g(z)) es una composición |
| ∂f/∂z₁ | Derivada parcial: cómo cambia f cuando solo cambia z₁ |
| ∇f | Gradiente: el vector de todas las derivadas parciales |
| D_a f | Derivada direccional: la pendiente de f en la dirección unitaria a |
| Δ | Un cambio pequeño en una entrada |
| η | Tamaño de paso: qué tanto nos movemos en contra del gradiente. El episodio 9 lo llama tasa de aprendizaje |
| R | Peso total de los otros candidatos (aquí 0.70), que se mantiene fijo mientras z cambia |

No se usan: H (sigue siendo la entropía del episodio 4), ε (se reemplaza con Δ y η) ni θ para los ángulos (es φ, del episodio 2).

## Sección 1: Apertura

Una excursionista en la neblina solo puede sentir la pendiente bajo sus botas. Quiere bajar y no tiene mapa. ¿Qué puedes aprender del suelo bajo tus pies? Una derivada es la respuesta local a esa pregunta.

## Sección 2: La derivada como pendiente

La derivada f′(z) es la pendiente de f en z [S37, p. 81]. Para un cambio pequeño Δ, f(z + Δ) ≈ f(z) + Δ·f′(z) [S37, p. 81; el texto no trae número de ecuación]. Necesitamos dos reglas: la regla de la potencia d/dz z² = 2z [S42, Thm 3.3] y d/dz ln z = 1/z [S44, §3.3.1].

## Sección 3: La regla de la cadena del cálculo

Compón dos funciones: primero g, luego f. Entonces

> d/dz f(g(z)) = f′(g(z))·g′(z) [S41]

Llámala la **regla de la cadena del cálculo**. La regla de la cadena de la probabilidad del episodio 4 (la probabilidad de una oración es un producto de probabilidades condicionales [S31]) es otra idea con un nombre parecido.

Léela como causa y efecto. Un empujón en z mueve a g en g′(z) veces el empujón. Ese movimiento de g mueve a f en f′(g(z)) veces su propio tamaño. Multiplica los dos efectos. La lección "Visualizing the chain rule and product rule" (capítulo 5) de 3Blue1Brown enuncia la regla de esta forma [S38].

## Sección 4: Derivadas parciales y el gradiente

Para f(z₁, z₂), la derivada parcial ∂f/∂z_i mide cómo cambia f cuando solo sube z_i [S37, p. 82]. El gradiente ∇f las reúne todas [S37, p. 82].

Ejemplo: f(z₁, z₂) = z₁² + 2z₂². Entonces ∂f/∂z₁ = 2z₁ y ∂f/∂z₂ = 4z₂ [S42, reglas de la potencia y del múltiplo constante], así que ∇f = (2z₁, 4z₂). Sus curvas de nivel son elipses alrededor de (0, 0): un tazón. En (1, 1), f = 3 y ∇f = (2, 4).

## Sección 5: La dirección más empinada, y cuándo se cumple

Para un vector unitario a, la derivada direccional es D_a f = ∇f · a = ‖∇f‖ cos φ, donde φ es el ángulo entre a y ∇f [S43, §14.5; S37, ec. 4.4, donde Goodfellow escribe θ].

- El valor más grande llega cuando φ = 0, es decir, cuando a apunta a lo largo de ∇f. **El gradiente apunta en la dirección del ascenso más empinado**, y ‖∇f‖ es la pendiente en esa dirección [S43].
- El valor más chico llega cuando a apunta en contra de ∇f. Así que **el descenso más empinado es −∇f** [S43; S37, ec. 4.3].

La afirmación se cumple bajo tres condiciones:

1. f es derivable en el punto, así que la fórmula aplica [S43, metadatos de la página].
2. El gradiente no es cero. Con un gradiente cero la dirección no está definida: "the gradient vector ... has no direction" (es decir, el vector gradiente no tiene dirección) [S43, ejemplo 3]. Los puntos silla son puntos de gradiente cero [S37, p. 82].
3. "Unitario" y "más empinado" son euclidianos. Las fórmulas de Goodfellow usan la norma ‖a‖₂ [S37, ec. 4.4].

## Sección 6: Por qué funciona un paso pequeño, y por qué importa que sea "pequeño"

Un paso del gradiente mueve z a z − η∇f [S37, ec. 4.5, p. 83]. Goodfellow afirma que f(x − ε·sign(f′(x))) es menor que f(x) "for small enough ε" (es decir, para una ε suficientemente pequeña) [S37, p. 81]. El límite viene de la curvatura. Una expansión de segundo orden da

> f(z − η∇f) ≈ f(z) − η(∇f)·(∇f) + ½η²·(término de curvatura) [S37, ec. 4.9]

Goodfellow llama al término de η² "the correction we must apply to account for the curvature of the function" (es decir, la corrección que hay que aplicar para tomar en cuenta la curvatura de la función), y advierte que cuando es demasiado grande, "the gradient descent step can actually move uphill" (es decir, el paso del descenso de gradiente en realidad puede subir) [S37, p. 85].

**Ejemplo resuelto, el tazón en (1, 1).** Aquí (∇f)·(∇f) = 20 y el término de curvatura es 72. Entonces, exactamente para este cuadrático, f(η) = 3 − 20η + 36η² (derivado; el término 36η² coincide con la ec. 4.9).

- η = 0.1: f = 1.36. Baja.
- η = 1.0: f = 19. Sube.
- f termina por debajo de su altura inicial de 3 para toda η entre 0 y 0.556 (= 40/72). El mejor paso es η = 20/72 ≈ 0.278, que da f ≈ 0.222. La fórmula del paso óptimo de la ec. 4.10 de Goodfellow da el mismo 0.278 [S37].

Así que "pequeño" quiere decir pequeño comparado con la curvatura. El episodio 9 lo convierte en un control deslizante.

## Sección 7: Laboratorio de matemáticas

Todas las probabilidades son los valores ilustrativos del modelo A del episodio 4 (no las mediciones del episodio 1), y se cumple la identidad del episodio 4, softmax(ln p) = p.

**Paso 1, dos eslabones.** Sea S(z) = f(g(z)), donde f(p) = −ln p y g(z) = e^z / (e^z + R). Aquí z es la puntuación de "tapete". R = 0.20 + 0.15 + 0.35 = 0.70 es el peso de los otros candidatos, que se mantiene fijo. En z = ln 0.30, g(z) = 0.30.

**Paso 2, eslabón externo.** f′(p) = −1/p [S44; S41; regla del múltiplo constante, S42].

**Paso 3, eslabón interno.** Por la regla del cociente [S45] y la derivada de e^z [S41], g′(z) = R·e^z / (e^z + R)². Como 1 − g = R / (e^z + R), esto es igual a g(1 − g) = p(1 − p).

**Paso 4, regla de la cadena del cálculo.** d/dz S = f′(g(z))·g′(z) = (−1/0.30)(0.30)(0.70) = **−0.70** (derivado; comprobado con números).

**Paso 5, el empujoncito.** Subir z en 0.10 mueve p de 0.300 a 0.321 y la sorpresa de 1.204 a 1.135 nats. La estimación de primer orden era −0.070, y el cambio real es −0.069. Un paso de 1.0 cambia la sorpresa en −0.584, contra una estimación de −0.70, así que la estimación en línea recta falla con pasos grandes.

**Nota.** No puedes empujar una probabilidad por sí sola: con el softmax, las demás tienen que moverse para que el total siga siendo 1. La perilla es la puntuación z. El mismo cálculo para los cuatro candidatos da −(1 − p) para "tapete" y +p para cada uno de los otros candidatos. Es un primer vistazo al paso hacia atrás del episodio 17.

## Sección 8: Mito: "el gradiente apunta al fondo"

**A favor de la idea:** cerca de un punto, un paso pequeño en contra del gradiente baja la función [S37, p. 81]. En el tazón, eso es cierto.

**En contra:**

1. El gradiente es local. Te dice hacia dónde es cuesta arriba desde aquí [S37, p. 83].
2. Aun en un tazón, el gradiente casi nunca apunta justo al fondo. En (1, 1), −∇f = (−2, −4) se desvía 18.4° de la dirección del fondo, en (0, 0) (derivado). Las curvas de nivel son elipses, no círculos.
3. Un gradiente cero no da dirección. Los puntos silla son puntos críticos que no son ni máximos ni mínimos [S37, p. 82].

En una línea: "El gradiente te dice hacia dónde es cuesta abajo desde aquí. No te dice dónde está el fondo."

## Sección 9: Resumen y pregunta de comprobación

**Resumen.** Una derivada es una pendiente. La regla de la cadena del cálculo multiplica los efectos a lo largo de una composición. El gradiente reúne las derivadas parciales y apunta cuesta arriba; su negativo apunta hacia el descenso más empinado. Un paso pequeño baja una función, y la curvatura marca qué tan pequeño debe ser "pequeño".

**Pregunta de comprobación.** Para f(z₁, z₂) = z₁² + 2z₂² en (2, 1): (a) ¿Cuánto vale ∇f? (b) ¿Qué dirección unitaria baja f más rápido? (c) Más o menos, ¿cuánto cae f por cada unidad de distancia que te mueves en esa dirección?

<details><summary>Respuesta</summary>

(a) (4, 4). (b) (−1, −1)/√2. (c) Unas ‖∇f‖ = 4√2 ≈ 5.66 por unidad de distancia (derivado).

</details>

**Después de esto, puedes explicar…**
- Qué mide una derivada, y cómo un cambio pequeño Δ mueve una función.
- La regla de la cadena del cálculo, y en qué se distingue de la regla de la cadena de la probabilidad.
- Qué es un gradiente, hacia dónde apunta, y las condiciones bajo las cuales se cumple "más empinado".
- Por qué un paso del gradiente baja una función solo cuando el paso es suficientemente pequeño.

## Lo que se resolvió en el video

- Pendiente por el camino lento para f(z) = z² en 3: los pasos 1, 0.1 y 0.01 dan 7, 6.1 y 6.01; la regla de la potencia da 6.
- La pendiente de la sorpresa en p = 0.30 es −1/p = −3.33; empujar p a 0.32 predice 1.137 contra el 1.139 real.
- Cadena chiquita: g(z) = 3z, f(u) = u² en z = 1 da 6 × 3 = 18, y 9z² → 18z → 18 por el camino largo.
- El gradiente de las cuatro palabras es −0.70, +0.20, +0.15, +0.35 (suma 0), incluido como un primer vistazo a la retropropagación (en inglés, *backpropagation*; episodio 17).
- Respuesta a la pregunta de comprobación, resuelta en el video: ∇f = (4, 4), (−1, −1)/√2, √32 ≈ 5.66.

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S31 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 3, §3.13 (reused from Episode 4). https://www.deeplearningbook.org/contents/prob.html | Surprisal −ln p. Also used in Episode 4 |
| S37 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 4, §4.3 (cited statements on pp. 81–85) and §4.3.1 (pp. 85–86). https://www.deeplearningbook.org/contents/numerical.html | Slope; partial derivatives; gradient; uphill and downhill; directional derivative; small-step condition; curvature; saddle points. Eqs 4.3, 4.4, 4.5, 4.9, 4.10. Read in the free web edition: page numbers and Eq. 4.5 come from that edition, so check them against the printed book |
| S38 | 3Blue1Brown, "Visualizing the chain rule and product rule," *Essence of calculus*, Chapter 5 (2017). https://3blue1brown.com/lessons/chain-rule-and-product-rule | Chapter title and number; chain-rule statement. Lesson page dated May 1, 2017 |
| S41 | OpenStax, *Calculus Volume 1*, Chapter 3, "Key Equations". https://openstax.org/books/calculus-volume-1/pages/3-key-equations | Chain rule; d/dx ln g = g′/g; d/dx e^g = e^g·g′. The page has no section numbers |
| S42 | OpenStax, *Calculus Volume 1*, §3.3, "Differentiation Rules". https://openstax.org/books/calculus-volume-1/pages/3-3-differentiation-rules | Power rule (Thm 3.3, n a positive integer); constant-multiple and sum rules. The excerpt read ends before the quotient rule; S45 covers that |
| S43 | Guichard, *Calculus*, §14.5, "Directional Derivatives" (LibreTexts). https://math.libretexts.org/Bookshelves/Calculus/Calculus_(Guichard)/14%3A_Partial_Differentiation/14.05%3A_Directional_Derivatives | D_a f = ∇f·a; steepest ascent and descent; zero-gradient case |
| S44 | *Applied Calculus* (based on Boelkins, *Active Calculus*), §3.3.1, "Derivatives of Log Functions". https://mathbooks.unl.edu/AppliedCalculus/sec-2-7-der-log.html | d/dx ln x = 1/x; d/dx ln g = g′/g |
| S45 | Chabot College MTH 15, *Applied Calculus I*, §3.3, "Product and Quotient Rules" (LibreTexts). https://math.libretexts.org/Courses/Chabot_College/MTH_15%3A_Applied_Calculus_I/03%3A_The_Derivative/3.03%3A_Product_and_Quotient_Rules | Quotient rule |
| S55 | 3Blue1Brown, "The Essence of Calculus," Chapter 1, and "The paradox of the derivative," Chapter 2 (2017). https://3blue1brown.com/lessons/essence-of-calculus | Series name (Chapter 1 page title and slug; the text says "this series"); Chapter 2 introduces the derivative |

Comprobaciones que no son fuentes: el listado del libro de Manning *3Blue1Brown: Essence of Calculus* y la página del tema de cálculo de 3Blue1Brown se consultaron solo para confirmar el título de la serie. El título se toma de S55, cuya página del capítulo 1 y cuyo texto nombran la serie.
