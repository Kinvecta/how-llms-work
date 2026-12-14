# Episodio 7: Qué significa aprender, 1 de 2: la pérdida, a mano

**Serie:** Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers
**Duración:** 11:21 (video en inglés)
**Complemento:** notebook de Colab "Episodio 07 - La pérdida, a mano" (el MSE de las rectas A, B y C, con una comprobación por mínimos cuadrados y con una cuadrícula; la entropía cruzada, la pérdida media y la perplejidad; lo que paga la apuesta, el mito y la pregunta de comprobación; cada número comprobado con un `assert`).

> **Nota.** Este es el episodio 1 de 2 de un mismo tema. El Laboratorio de matemáticas de máxima verosimilitud (la verosimilitud, el logaritmo, la media, el caso gaussiano y sus supuestos), la tabla de las dos pérdidas ("por qué dos pérdidas") y el segundo mito ("una pérdida de entrenamiento baja significa un buen modelo") están en el episodio 8, Qué significa aprender, 2 de 2: máxima verosimilitud.

---

## Objetivos de aprendizaje

Al terminar este episodio, quien lo vea debe poder:

1. Explicar una pérdida como el número que el entrenamiento minimiza, y qué mide la media sobre N términos.
2. Calcular el error cuadrático medio para una salida con valores reales.
3. Calcular la entropía cruzada para una palabra elegida como −ln p del token observado, promediada sobre N tokens.

## Ejemplo de toda la serie

> "El gato se sentó en el tapete porque estaba cansado." (En inglés: "The cat sat on the mat because it was tired.")

El episodio 5 dio la sorpresa de "tapete" después de "El gato se sentó en el" como −ln 0.30 = 1.204 nats [Ep 4; S31], usando el modelo A de juguete del episodio 4, de cuatro palabras (ilustrativo; tapete 0.30, piso 0.20, sofá 0.15, otro 0.35), y no las mediciones de GPT-2 del episodio 1. Este episodio pregunta para qué sirve ese número. Es un término. El entrenamiento promedia muchos términos en una sola pérdida.

**Término:** −ln p es la **sorpresa**, el nombre que le dio el episodio 4. "Puntuación" se reserva para el vector h.

## Notación nueva

| Símbolo | Significado |
|---|---|
| N | Número de términos de la pérdida. La media divide entre N. Un término por token predicho, o por ejemplo |
| L(θ) | La pérdida: la media de las pérdidas por término, como función de los parámetros θ |
| t, i | Índice de un término de la pérdida (t) y de un ejemplo (i, solo en el ejemplo del MSE) |
| y | Etiqueta: el valor objetivo de un ejemplo de regresión. Solo en el ejemplo del MSE |
| ŷ | Predicción para un ejemplo: ŷ = Wu + β. Solo en el ejemplo del MSE |
| u, W, β | Entrada, peso y sesgo (bias) de la capa lineal del Ep 3. En el ejemplo del MSE, u es un solo número y W es de 1 × 1 |

Se reutilizan: θ y p_θ (Ep 1); p, q, H(q, p), ln (Ep 4). La m de Goodfellow aquí es N. (El símbolo de ruido τ llega con el caso gaussiano en el episodio 8.)

## Sección 1: Apertura

Muestra dos ajustes de los mismos puntos dispersos, una recta buena y una mala, con las distancias dibujadas. Pregunta: ¿cómo sabría una máquina cuál es mejor, y por cuánto?

**Idea central.** El entrenamiento necesita un número que empujar hacia abajo. Ese número es la pérdida.

## Sección 2: Aprender es ajustar parámetros

Un modelo es una función con números ajustables θ. En la capa lineal del episodio 3, ŷ = Wu + β, y W y β son los números ajustables. El capítulo en borrador de Jurafsky y Martin dice que los pesos son "adjusted to minimize this average cross-entropy loss over the batch via gradient descent" (es decir, se ajustan para minimizar esta pérdida de entropía cruzada promedio sobre el lote mediante descenso de gradiente) [S53, §7.7, p. 26].

La inferencia es correr el modelo ya entrenado: "at inference time, we iteratively generate the next tokens one at a time" (en el momento de la inferencia, generamos iterativamente los siguientes tokens, uno a la vez) [S53, §7.8, p. 28]. El borrador no dice de forma explícita que los parámetros se congelan en ese momento. Lo damos como nuestra definición: el entrenamiento cambia θ, y la inferencia corre el modelo con θ fijo [S53; deducido].

## Sección 3: Números: error cuadrático medio

Toma pares (u, y). El modelo predice ŷ, y la pérdida promedia las distancias al cuadrado sobre N ejemplos:

L(θ) = (1/N) Σᵢ (yᵢ − ŷᵢ)², con ŷᵢ = Wuᵢ + β y θ = (W, β)

Goodfellow define el mismo error cuadrático medio sobre un modelo gaussiano condicional, con m en lugar de N [S47, ec. 5.66]. La lección de 3Blue1Brown sobre funciones de costo lo plantea igual: el costo de un ejemplo, y luego el promedio sobre "the tens of thousands of training examples" (las decenas de miles de ejemplos de entrenamiento) [S51]. El capítulo 1 ("But what is a Neural Network?", https://3blue1brown.com/lessons/neural-networks) se revisó directamente y no tiene función de costo, así que la lección que hay que citar es la del capítulo 2.

**Ejemplo de juguete (ilustrativo).** u = (1, 2, 3), y = (2, 4, 5).
- Recta A: W = 2, β = 0. Predicciones (2, 4, 6). Errores (0, 0, −1). MSE = 1/3.
- Recta B: W = 1.5, β = 2/3, el ajuste de mínimos cuadrados. Predicciones (13/6, 11/3, 31/6). MSE = 1/18 ≈ 0.056.
- Recta C: W = 1.5, β = 1/2. Predicciones (2, 3.5, 5). Errores (0, 1/2, 0). MSE = 1/12 ≈ 0.083, todavía peor que la recta B [deducido; comprobado con un `assert` en el notebook].

Entrenar significa encontrar los W y β que hacen chica a L [deducido; comprobado numéricamente].

**Analogía.** Dardos: la distancia de cada tiro al centro, elevada al cuadrado y promediada sobre los tiros, es el error cuadrático medio. La recta A le da al centro dos veces y luego falla por mucho; la recta B queda cerca en cada tiro. Elevar al cuadrado hace caro el error grande.

## Sección 4: Palabras: entropía cruzada y sorpresa

Para una palabra, la distribución del modelo es p = p_θ(· | x<ₜ). El objetivo q pone todo su peso en el token observado. La entropía cruzada es H(q, p) = −Σₖ qₖ ln pₖ [S31, ec. 3.51; Ep 4]. Con una q one-hot, sobrevive un solo término:

H(q, p) = −ln p(token observado)

Así que la entropía cruzada por token es la sorpresa del token observado. El borrador escribe el mismo término como el logaritmo negativo de la probabilidad que el modelo le asigna a la siguiente palabra, y lo promedia sobre el lote [S53, ecs. 7.54–7.55, pp. 25–26]. Promediado sobre N términos:

L(θ) = (1/N) Σₜ −ln p_θ(xₜ | x<ₜ)

La perplejidad del episodio 4 es la exponencial de esta media [S53, §7.7.1; la media es la ec. 7.58; Ep 4].

**Momento de la oración de la serie (ilustrativo, N = 2).** Después de "El gato se sentó en el", el modelo le da a "tapete" una probabilidad de 0.30: sorpresa de 1.204 nats. Un segundo token observado recibe una probabilidad de 0.60: sorpresa de 0.511 nats. La pérdida es su media, (1.204 + 0.511) / 2 = 0.857 nats. El 1.204 es un término. La pérdida es el promedio. Su perplejidad es e^0.857 ≈ 2.36 [deducido; comprobado con un `assert` en el notebook].

**Analogía.** Una apuesta: reparte una pila de fichas (probabilidad, no dinero) entre cuatro palabras; se revela la palabra verdadera; pagas −ln de tu parte en ella. Las partes 0.9, 0.5, 0.1 y 0.01 pagan 0.105, 0.693, 2.303 y 4.605 [deducido; comprobado con un `assert` en el notebook]. Entre menos le apostaste a la verdad, más rápido crece la cuenta.

## Sección 5: Mito: "la pérdida cuenta respuestas equivocadas"

**A favor.** Un ajuste perfecto tiene error al cuadrado cero, y un modelo que pone toda su probabilidad en el token observado tiene entropía cruzada cero [deducido].

**En contra.** La entropía cruzada castiga cualquier probabilidad menor que 1 en el token observado, aunque ese token sea la primera opción del modelo. Si el token observado es la primera opción con probabilidad 0.45, su sorpresa es −ln 0.45 = 0.799 nats [deducido]. El modelo acierta y aun así paga un castigo.

*Frase para la narración:* "La pérdida es un castigo que el entrenamiento empuja hacia abajo. No es un conteo de errores."

## Sección 6: Resumen y pregunta de comprobación

**Resumen.** El entrenamiento minimiza un solo número, la pérdida media sobre N términos. Una salida real da el error cuadrático medio: en los tres puntos, 1/3 para la recta A y 1/18 para la recta B. Una palabra da la entropía cruzada, que para un token observado es su sorpresa: 1.204 y 0.511, con media 0.857. Un modelo puede acertar y aun así pagar.

**Pregunta de comprobación.** Un lote tiene N = 2 términos. El modelo le da al token observado una probabilidad de 0.25 en el primer término y de 0.50 en el segundo. (a) ¿Cuál es la sorpresa de cada término? (b) ¿Cuánto vale L? (c) ¿Subir la primera probabilidad a 0.40 baja L?

*Respuesta:* (a) 1.386 y 0.693 nats. (b) L = 1.040 nats. (c) Sí. −ln 0.40 = 0.916, así que L = (0.916 + 0.693) / 2 = 0.805 nats.

**Después de esto, puedes explicar…**
- Qué es una pérdida, y por qué el entrenamiento minimiza un promedio sobre N términos.
- Cómo calcular a mano el error cuadrático medio, y por qué elevar al cuadrado hace caro un error grande.
- Por qué la entropía cruzada para una palabra es la sorpresa del token observado, y por qué la pérdida es la media de esos términos.
- Qué le hacen a θ el entrenamiento y la inferencia.

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S31 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 3, §§3.6, 3.13. https://www.deeplearningbook.org/contents/prob.html | Chain rule; cross-entropy (from Ep 4) |
| S47 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 5, §5.5.1 (pp. 130–131), eq. 5.66. https://www.deeplearningbook.org/contents/ml.html | Mean squared error. Web text |
| S51 | 3Blue1Brown, "Gradient descent, how neural networks learn," *Neural networks*, Chapter 2 (Oct 16, 2017). https://www.3blue1brown.com/lessons/gradient-descent | Cost of one example; average over examples. The series name (Neural networks, Chapter 2) is printed on the lesson page |
| S53 | Jurafsky and Martin, *Speech and Language Processing*, 3rd ed. draft, ch. 7, §§7.6–7.8, eqs. 7.53–7.58. https://web.stanford.edu/~jurafsky/slp3/7.pdf | Training, decoding, inference; average cross-entropy; perplexity. A draft edition; pages inferred from headers |

Las fuentes de la máxima verosimilitud, el caso gaussiano y la tabla de las dos pérdidas (Goodfellow §5.5 y §6.2.1, Bishop) están en el [informe del episodio 8](../Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/research-brief.md).
