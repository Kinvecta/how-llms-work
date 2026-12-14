# Episodio 4: Probabilidad, entropía y perplejidad, resueltas a mano

**Serie:** Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers
**Duración:** 21:44 (video en español)
**Complemento:** notebook de Colab "Episodio 04 - Probabilidad, entropía y perplejidad, resueltas a mano" (la distribución, la regla de la cadena, el softmax a mano, la sorpresa, la entropía, la perplejidad, el mito y la pregunta de comprobación; cada número del video, con un `assert`), y Transformer Explainer [S72], que muestra en vivo las probabilidades del token siguiente en tu navegador.

---

Los hechos detrás del episodio 4, con sus fuentes. El [notebook complementario](notebook.ipynb) de esta carpeta reproduce los números resueltos.

## Objetivos de aprendizaje

Al terminar este episodio, quien lo vea debe poder:

1. Escribir la regla de la cadena de una oración como un producto de probabilidades del token siguiente, y decir en qué se condiciona cada factor.
2. Calcular un softmax a partir de una lista de puntuaciones, y explicar por qué sus salidas son positivas y suman 1.
3. Calcular la entropía en nats y en bits, y explicarla como la sorpresa promedio de una distribución.
4. Calcular la perplejidad como la exponencial de la entropía cruzada promedio por token, y decir cuándo "número de opciones" es solo una intuición.

## Ejemplo de toda la serie

> "El gato se sentó en el tapete porque estaba cansado." (En inglés: "The cat sat on the mat because it was tired.")

Este episodio presenta un modelo de juguete de cuatro palabras, el **modelo A**, para la palabra que sigue después de "El gato se sentó en el": tapete 0.30, piso 0.20, sofá 0.15, otro 0.35. Estos números son ilustrativos, no medidos. No son los del episodio 1: allí GPT-2 small dio "floor" 7.6%, "couch" 5.4% y "mat" 0.40% (lugar 31). Los episodios siguientes reutilizan el modelo A tal cual. Las salidas de capa del episodio 3 no son probabilidades y no aparecen aquí.

## Notación nueva

| Símbolo | Significado |
|---|---|
| p | Una distribución de probabilidad sobre resultados. Para el modelo, p es p_θ(· \| x<ₜ) del episodio 1 |
| q | Una segunda distribución: la distribución objetivo (los datos) en la entropía cruzada |
| ln | Logaritmo natural, base e. Los bits usan log₂ |
| h | El vector de puntuaciones, la entrada del softmax. Es el símbolo h = Wu + β del episodio 3 |
| softmax(h)ᵢ | exp(hᵢ) / Σⱼ exp(hⱼ) |
| s | Una constante que se suma a todas las puntuaciones (solo en el Laboratorio de matemáticas) |
| c | Número de resultados igual de probables (solo el caso uniforme) |
| H(p) | Entropía: −Σᵢ pᵢ ln pᵢ, en nats |
| H(q, p) | Entropía cruzada de q bajo el modelo p |
| PP | Perplejidad |
| exp(x) | eˣ |

Se reutilizan: V, x<ₜ, Σ, i y j, n (longitud de la secuencia). Se evitan: N (la pérdida media del episodio 7), y y ŷ (etiquetas) y σ (reservada para la sigmoide).

## Sección 1: Apertura, ¿qué modelo está más seguro?

Toma las cuatro candidatas del modelo A, y un segundo modelo que pone 0.97 en una sola palabra. ¿Cuál de los dos está más seguro de sí mismo? Los dos tienen una barra alta. La pregunta es cómo medir la diferencia.

El artículo de Shannon de 1951, "Prediction and Entropy of Printed English", estimó qué tan predecible es el inglés [S2]. Su artículo de 1948 definió la medida misma: un solo número para cualquier distribución de probabilidad, hecho para capturar la incertidumbre [S30].

## Sección 2: Probabilidad y regla de la cadena

Una distribución de probabilidad le da a cada resultado un número entre 0 y 1, y los números suman 1. Una probabilidad condicional es la probabilidad de un resultado dado cierto contexto [S31 §3.6]. En un modelo de lenguaje, p(xₜ | x<ₜ) es la distribución del token siguiente dado el prefijo.

La regla de la cadena de la probabilidad multiplica estos factores [S31 ec. 3.6; S33 ec. 3.4]:

> P(x₁, …, xₙ) = Π (t = 1 hasta n) p(xₜ | x<ₜ)

El primer factor tiene un prefijo vacío (episodio 14: sin token de inicio, el modelo califica solo los factores posteriores). Cada factor posterior se condiciona a todo lo que lo precede. En el ejemplo de toda la serie, el factor de "tapete" después de "El gato se sentó en el" es 0.30 (modelo A; ilustrativo).

Nota: la regla de la cadena del cálculo (episodio 5) es otra regla con el mismo nombre.

## Sección 3: Softmax, de puntuaciones a probabilidades

La última capa de un modelo de lenguaje produce un vector de puntuaciones h, un número por cada token del vocabulario V. Las puntuaciones pueden ser negativas y no tienen que sumar nada en particular. El softmax las convierte en una distribución [S28 §6.2.2.3, ec. 6.29]:

> softmax(h)ᵢ = exp(hᵢ) / Σⱼ exp(hⱼ)

Goodfellow llama z a este mismo vector [S28 §6.2.2.3, ec. 6.28]; esta serie lo llama h. De la fórmula salen tres propiedades:

- Toda salida es positiva, porque exp es positiva.
- Las salidas suman 1, porque el denominador es la suma de los numeradores.
- La puntuación más grande recibe la probabilidad más grande. Goodfellow señala que el softmax está "más estrechamente relacionado con la función arg máx que con la función máx" (en el original: "more closely related to the arg max function than the max function") [S28 §6.2.2.3].

Sumar el mismo número s a todas las puntuaciones no cambia nada, porque exp(s) se cancela en el cociente (Laboratorio de matemáticas, paso 3). Por eso la forma numéricamente estable resta la puntuación más grande [S28 §6.2.2.3, ec. 6.33].

## Sección 4: La entropía como sorpresa promedio

La sorpresa de un resultado con probabilidad p es −ln p. Los resultados raros tienen sorpresa alta. Goodfellow define la autoinformación como I(x) = −ln P(x), en nats, y señala que "enterarse de que ocurrió un evento improbable da más información que enterarse de que ocurrió uno probable" (en el original: "learning that an unlikely event has occurred is more informative than learning that a likely event has occurred") [S31 §3.13, ec. 3.48].

La entropía es la sorpresa promedio bajo una distribución [S31 ec. 3.49]:

> H(p) = −Σᵢ pᵢ ln pᵢ

Shannon presentó esta medida en 1948 como una medida de elección e incertidumbre: H = −K Σ pᵢ log pᵢ, donde la constante K "solo equivale a elegir una unidad de medida" (en el original: "merely amounts to a choice of a unit of measure") [S30]. La base 2 da bits [S30 §1]. Shannon también escribe que "solo cuando estamos seguros del resultado se anula H" (en el original: "only when we are certain of the outcome does H vanish") [S30]. Así que H es cero para un resultado seguro y crece a medida que los resultados se reparten. El signo menos hace que H no sea negativa, porque ln p ≤ 0 para p ≤ 1; el signo está impreso en el propio artículo: en la página renderizada de la copia del MIT CSAIL, el teorema 2 dice H = −K Σ pᵢ log pᵢ, y la oración que define la entropía dice H = −Σ pᵢ log pᵢ [S30]. Una precaución si lo revisas tú mismo: cuando copias el texto de las copias web del artículo, el signo menos se pierde, así que mira la imagen de la página, no el texto copiado.

## Sección 5: Entropía cruzada y perplejidad

Supón que los resultados vienen de una distribución objetivo q, pero el modelo dice p. La entropía cruzada es la sorpresa promedio bajo el modelo [S31 ec. 3.51]:

> H(q, p) = −Σᵢ qᵢ ln pᵢ

Se separa en la entropía propia del objetivo más un término de desajuste [S31 §3.13, ecs. 3.50–3.51]:

> H(q, p) = H(q) + D_KL(q ‖ p)

La divergencia KL nunca es negativa, y es cero solo cuando p = q [S31 §3.13; S71 §2.6, ec. 2.46 (desigualdad de Gibbs)]. Así que la entropía cruzada es por lo menos la entropía del objetivo, con igualdad solo cuando el modelo coincide con el objetivo.

Para un texto de prueba de n tokens, los tokens observados dan una entropía cruzada por token, CE = −(1/n) Σₜ ln p(xₜ | x<ₜ). La perplejidad es su exponencial [S33 ecs. 3.14, 3.42]:

> PP = exp(CE)

Jurafsky y Martin escriben la misma cantidad en bits, PP = 2^H(W), con H(W) = −(1/N) log₂ P(W), donde su N es nuestra n [S33 §3.7, ec. 3.42]. Las dos formas coinciden porque 2^(x / ln 2) = eˣ. Aquí evitamos N porque el episodio 7 la usa para la pérdida media.

Dos puntos más del mismo capítulo: la perplejidad se puede pensar como el "factor de ramificación promedio ponderado de un lenguaje" (en el original: "weighted average branching factor of a language") [S33 §3.3.1], y dos modelos solo se pueden comparar si usan vocabularios idénticos [S33 cap. 3].

## Laboratorio de matemáticas

Todas las probabilidades son los valores ilustrativos del modelo A (la distribución de juguete de este episodio, no las mediciones del episodio 1). Los logaritmos son naturales.

**Paso 1, comprueba la distribución.** p = (tapete 0.30, piso 0.20, sofá 0.15, otro 0.35). La suma es 1.00.

**Paso 2, el softmax la devuelve.** Toma h = (ln 0.30, ln 0.20, ln 0.15, ln 0.35) ≈ (−1.20, −1.61, −1.90, −1.05). Entonces exp(hᵢ) = pᵢ, y el denominador es la suma de las pᵢ, que es 1. Así que softmax(h) = p exacta. Un segundo ejemplo: h = (0, 1, 2) da (0.090, 0.245, 0.665).

**Paso 3, la prueba del desplazamiento.** Sumar s a todas las puntuaciones multiplica cada numerador y el denominador por exp(s). El cociente no cambia. Sumar 5 a (0, 1, 2) da (5, 6, 7), y el softmax sigue dando (0.090, 0.245, 0.665).

**Paso 4, entropía.** Sorpresas: tapete 1.20 nats (1.74 bits); piso 1.61 (2.32); sofá 1.90 (2.74); otro 1.05 (1.51).
H(p) = 0.30(1.204) + 0.20(1.609) + 0.15(1.897) + 0.35(1.050) = 1.335 nats = 1.93 bits.

**Paso 5, perplejidad de esta distribución.** exp(1.335) = 3.80. Es cercana a 4, pero no es 4, porque los resultados no son iguales. Para c resultados igual de probables, H = ln c y exp(H) = c. Para c = 4, H = 1.386 nats (2 bits) y exp(H) = 4.

**Paso 6, la cubeta agrupada.** "Otro" representa muchos tokens. Si lo separas en sus tokens, H_completa = 1.335 + 0.35 × H(tokens dentro de "otro"), y el término agregado es cero o más. Así que 1.335 nats es una cota inferior de la entropía sobre todo el vocabulario.

**Paso 7, perplejidad de un token observado.** Si el token siguiente verdadero es "tapete", la entropía cruzada es −ln 0.30 = 1.204 nats, y PP = exp(1.204) = 3.33 = 1/0.30. Un solo token observado siempre da PP = 1/p.

## Mito: "la perplejidad es el número de opciones"

La intuición es en parte correcta. Para una distribución, exp(H) es el número de opciones igual de probables que darían la misma entropía. Es exacto solo para una distribución uniforme (paso 5). Tres límites:

- **Alcance.** Para un modelo evaluado sobre un texto, la perplejidad es exp de la sorpresa promedio de los tokens observados, no exp(H) de las predicciones del propio modelo. Como H(q, p) ≥ H(q) [S31; S71], la perplejidad es por lo menos exp de la entropía del objetivo, e igual a ella solo cuando el modelo coincide con el objetivo.
- **Seguro no es correcto.** La entropía depende solo de las probabilidades del modelo. Si el modelo le da 0.97 a "sofá" y 0.01 a cada una de las otras palabras, su entropía es 0.17 nats, que es baja. Si el token observado es "tapete", su perplejidad es 1/0.01 = 100 [deducido de las definiciones].
- **Comparabilidad.** Las perplejidades se comparan solo sobre vocabularios idénticos [S33].

La analogía del video es un pronóstico del clima. Un meteorólogo dice 97% de lluvia: distribución concentrada, entropía baja, unos 0.17 nats. Otro les da a cuatro tipos de clima un cuarto a cada uno: distribución repartida, entropía alta. El día que llega el clima improbable, el meteorólogo seguro tenía entropía baja y estaba muy equivocado. Concentrada quiere decir segura; no quiere decir correcta.

El resultado del mapa de taxis del episodio 1 es la misma lección a gran escala: una exactitud casi perfecta al predecir el token siguiente junto con un mapa implícito que no coincide con las calles [S6].

En una línea: "La perplejidad dice qué tan sorprendido está el modelo con el texto que ve. No dice si el modelo tiene razón."

## Resumen y pregunta de comprobación

**Resumen.** La regla de la cadena convierte una oración en un producto de probabilidades del token siguiente. El softmax convierte puntuaciones en esas probabilidades. La entropía es la sorpresa promedio de una distribución. La perplejidad es la exponencial de la sorpresa promedio de los tokens observados.

**Pregunta de comprobación.** Un modelo reparte su probabilidad por igual entre cuatro palabras candidatas. (a) ¿Cuál es su entropía, en nats y en bits? (b) ¿Cuál es su perplejidad? (c) Un segundo modelo le da 0.97 a "tapete" y 0.01 a cada una de las otras tres. ¿Su entropía es mayor o menor que la del primer modelo?

*Respuesta:* (a) ln 4 = 1.39 nats = 2 bits. (b) 4. (c) Menor: 0.17 nats contra 1.39.

**Después de esto, puedes explicar…**
- Por qué la probabilidad de una oración es un producto de probabilidades del token siguiente, y en qué se condiciona cada factor.
- Cómo el softmax convierte puntuaciones en probabilidades, y por qué sumar una constante a todas las puntuaciones no cambia nada.
- La entropía como la sorpresa promedio de una distribución, en nats y en bits.
- Qué mide la perplejidad, por qué es exp de la entropía cruzada y cuándo "número de opciones" es solo una intuición.

## Lo que se resolvió en el video

- La regla de la cadena con los factores medidos de GPT-2 small (notebook del episodio 1): p(on | The cat sat) ≈ 0.22, p(the | The cat sat on) ≈ 0.45, producto 0.099; los diez tokens calificados ≈ 1.5 × 10⁻¹⁷; sorpresa promedio 3.88 nats, perplejidad ≈ 48; dos tokens: (1.51 + 0.80) ÷ 2 = 1.16 nats, perplejidad ≈ 3.2 = 1 ÷ √0.099.
- Softmax resuelto completo: e⁰ = 1, e¹ = 2.718, e² = 7.389, suma 11.107; desplazamiento +5: 148.4, 403.4, 1096.6, suma 1648.5; forma estable (−2, −1, 0): 0.135, 0.368, 1, suma 1.503; todos dan 0.090, 0.245, 0.665.
- Entropía término por término: uniforme 4 × 0.347 = 1.386 nats (2 bits); modelo A 0.361 + 0.322 + 0.285 + 0.367 = 1.335 nats (1.93 bits); modelo B 0.030 + 3 × 0.046 ≈ 0.17 nats.
- La entropía de GPT-2 small sobre los 50,257 tokens después de "The cat sat on the": unos 5.4 nats (notebook del episodio 1), mucho más ancha que la imagen de cuatro barras.

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S2 | Shannon, "Prediction and Entropy of Printed English," *Bell System Technical Journal* 30(1), 50–64 (1951). https://doi.org/10.1002/j.1538-7305.1951.tb01366.x | Cold open. Also used in Episode 1 |
| S6 | Vafa et al., "Evaluating the World Model Implicit in a Generative Model," NeurIPS 2024, arXiv:2406.03689. https://arxiv.org/abs/2406.03689 | Taxi-map limit. Also used in Episode 1 |
| S10 | Jurafsky and Martin, *Speech and Language Processing*, 3rd edition draft (chapters online). https://web.stanford.edu/~jurafsky/slp3/ | Chapter numbers. A draft edition (Aug 19, 2026): chapter numbers can change between drafts |
| S72 | Polo Club, Transformer Explainer (interactive tool). https://poloclub.github.io/transformer-explainer/ | Live next-token probabilities. An interactive tool, not a paper |
| S30 | Shannon, "A Mathematical Theory of Communication," *Bell System Technical Journal* 27 (1948), 379–423 and 623–656. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x | Entropy as choice and uncertainty; K as a unit; bits; H vanishes when certain. Read in two free web copies (Glasgow, MIT CSAIL). Their copied text drops the minus sign in H = −K Σ pᵢ log pᵢ; the sign is printed on the page image of the MIT CSAIL copy (printed p. 11, Theorem 2 and the entropy definition). Page numbers are from a reprint |
| S31 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 3, §3.6 (Eq 3.6) and §3.13 (Eqs 3.48–3.51). https://www.deeplearningbook.org/contents/prob.html | Chain rule; self-information; entropy; cross-entropy; KL divergence and the identity H(P,Q) = H(P) + D_KL(P‖Q) (stated just before Eq 3.51); KL is non-negative and zero only when P = Q; nats |
| S28 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 6, §6.2.2.3 (Eqs 6.28, 6.29, 6.33). https://www.deeplearningbook.org/contents/mlp.html | Softmax; argmax; stable form. §6.2.2.3 read in full |
| S33 | Jurafsky and Martin, *Speech and Language Processing*, 3rd ed. draft, ch. 3, §§3.3, 3.3.1, 3.7 (Eqs 3.4, 3.14, 3.42). https://web.stanford.edu/~jurafsky/slp3/3.pdf | Perplexity; base-2 form; branching factor; vocabulary caveat. A draft edition: section numbers were taken from the PDF text and can change between drafts |
| S71 | MacKay, *Information Theory, Inference, and Learning Algorithms* (Cambridge University Press, 2003), §2.6 (Eqs 2.45–2.46). https://www.inference.org.uk/itprnn/book.pdf | Gibbs' inequality: D_KL(P‖Q) ≥ 0, with equality only if P = Q. A second source for the statement in S31 |
