# Episodio 8: Qué significa aprender, 2 de 2: máxima verosimilitud, a mano

**Serie:** Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers
**Duración:** 10:36 (video en inglés)
**Complemento:** notebook de Colab "Episodio 08 - Máxima verosimilitud" (dos caminos hacia 0.857; la verosimilitud a partir de la regla de la cadena y un segundo modelo; el subdesbordamiento; el logaritmo, el arg max, dividir entre N y cambiar el signo; la log-verosimilitud negativa gaussiana con dispersión τ, las rectas A y B y una búsqueda en cuadrícula; el gradiente de la suma contra el de la media; la pregunta de comprobación; cada número comprobado con un `assert`).

> **Nota.** Este es el episodio 2 de 2 de un mismo tema. La pérdida misma (aprender como ajustar θ, entrenamiento e inferencia, el error cuadrático medio de las rectas A, B y C, la entropía cruzada de una palabra como la sorpresa del token observado, la media sobre N términos, la perplejidad, la analogía de la apuesta y el mito "la pérdida cuenta respuestas equivocadas") está en el episodio 7, Qué significa aprender, 1 de 2: la pérdida, a mano. Este informe conserva la mitad de máxima verosimilitud del archivo de investigación original: el Laboratorio de matemáticas (verosimilitud, logaritmo, media, el caso gaussiano y sus supuestos), la tabla de las dos pérdidas ("por qué dos pérdidas") y el segundo mito ("una pérdida de entrenamiento baja significa un buen modelo"). Los números de episodio se actualizaron al orden final: la generalización es el episodio 13; el descenso de gradiente son tres episodios, la tasa de aprendizaje en el episodio 9, la media contra la suma y los mini-batches (o minilotes) en el episodio 10, y dónde se atora en el episodio 11; el momentum es el episodio 12.

---

## Objetivos de aprendizaje

Al terminar este episodio, quien lo vea debe poder:

1. Enunciar la verosimilitud de un texto como un producto de probabilidades condicionales (la regla de la cadena), con los datos fijos y θ variando.
2. Convertir la verosimilitud en la pérdida media (logaritmo, dividir entre N, cambiar el signo) y explicar por qué maximizar una es minimizar la otra.
3. Deducir la log-verosimilitud negativa gaussiana y nombrar el supuesto de ruido que hay detrás del error cuadrático medio.
4. Enunciar los supuestos detrás de la equivalencia, y por qué dividir entre N importa para el gradiente.

## Ejemplo de toda la serie

> "El gato se sentó en el tapete porque estaba cansado." (En inglés: "The cat sat on the mat because it was tired.")

El episodio 7 le dio a "tapete" después de "El gato se sentó en el" una probabilidad de 0.30 (sorpresa de 1.204 nats) y a un segundo token observado una de 0.60 (0.511 nats); su media, 0.857 nats, es la pérdida [Ep 7]. Las probabilidades son ilustrativas. Este episodio multiplica las mismas dos probabilidades en vez de promediar sus sorpresas, y llega al mismo número.

**Término:** −ln p es la **sorpresa** (episodio 4). "Puntuación" se reserva para el vector h.

## Notación nueva

| Símbolo | Significado |
|---|---|
| Lik(θ) | La verosimilitud: la probabilidad que el modelo le da a los datos de entrenamiento, como función de θ |
| τ | Desviación estándar (dispersión) del ruido gaussiano fijo. Goodfellow escribe σ; esta serie reserva σ para la sigmoide |
| η | Tamaño de paso (tasa de aprendizaje). Se nombra aquí; se usa en el episodio 9 |

Se reutilizan: θ y p_θ (Ep 1); p, q, H(q, p), ln, regla de la cadena (Ep 4); N, L(θ), y, ŷ, u, W, β (Ep 7). La m de Goodfellow aquí es N.

## Sección 1: Apertura

Multiplica las dos probabilidades: 0.30 × 0.60 = 0.18. Saca menos el logaritmo: −ln 0.18 = 1.715. Divide entre dos: 0.857. Esa es la pérdida del episodio 7, que allá se encontró promediando sorpresas, (1.204 + 0.511) / 2 = 0.857 [deducido; comprobado con un `assert` en el notebook].

**Idea para decir.** Dos caminos, un número. No es casualidad: es la razón por la que existe la pérdida.

## Sección 2 (Laboratorio de matemáticas): la verosimilitud

**Paso 1, la verosimilitud.** Supón que los datos de entrenamiento son M secuencias, tomadas de forma independiente. Dentro de una secuencia, la regla de la cadena de la probabilidad [S31 §3.6; Ep 4] da la probabilidad de la secuencia como un producto exacto de condicionales, sin suponer independencia entre sus tokens. Así que la verosimilitud de los N términos es

Lik(θ) = Π_t p_θ(xₜ | x<ₜ)

Los datos se quedan fijos; θ varía. Un buen modelo le da a los datos reales mucha probabilidad.

**Dos modelos (ilustrativos).** Modelo 1: 0.30 × 0.60 = 0.18, pérdida 0.857. Modelo 2 (la pregunta de comprobación del episodio 7): 0.40 × 0.50 = 0.20 > 0.18, pérdida 0.805 < 0.857. Mayor verosimilitud, menor pérdida [deducido].

**Paso 2, el logaritmo.** Los productos de probabilidades sufren subdesbordamiento (underflow): 0.5¹⁰⁰⁰ ≈ 9.33 × 10⁻³⁰² (unos 10⁻³⁰¹), y 0.5¹⁰⁷⁵ se redondea a 0 en doble precisión IEEE-754 (float64), cuyo valor positivo más chico es 2⁻¹⁰⁷⁴ [deducido; comprobado con un `assert` en el notebook]. El logaritmo convierte el producto en una suma,

ln Lik(θ) = Σₜ ln p_θ(xₜ | x<ₜ), por ejemplo ln(0.3 × 0.6) = −1.204 + (−0.511) = −1.715,

y no cambia el maximizador [S47, §5.5]: sacar el logaritmo "does not change its arg max" (es decir, no cambia su arg max). El logaritmo solo sube: ln 0.20 = −1.609 > ln 0.18 = −1.715.

**Paso 3, la media.** Dividir entre N no cambia el maximizador [S47, §5.5, p. 129]: −1.715 / 2 = −0.857. Cambia el signo: como (1/N) ln Lik(θ) = −L(θ),

argmax_θ Lik(θ) = argmin_θ L(θ)

La máxima verosimilitud es minimizar la sorpresa media, que es la entropía cruzada media contra objetivos one-hot. Goodfellow afirma que el costo es "the negative log-likelihood, equivalently described as the cross-entropy" (es decir, la log-verosimilitud negativa, que también se describe como la entropía cruzada) [S28, §6.2.1.1, ec. 6.12].

## Sección 3 (Laboratorio de matemáticas): el caso gaussiano

**Paso 4, el caso gaussiano.** Si y = ŷ + ruido, con ruido gaussiano de τ fija, la densidad de y es p(y | u; θ) = (2πτ²)^(−1/2) exp(−(y − ŷ)² / (2τ²)). Entonces

−ln p = ½ ln(2πτ²) + (y − ŷ)² / (2τ²)

Con τ fija, minimizar la log-verosimilitud negativa sumada sobre θ es minimizar los errores al cuadrado [S47, ecs. 5.63–5.66; S28, ec. 6.13].

**A mano, τ = 1 (los puntos y las rectas del episodio 7).** La constante ½ ln 2π: 2π ≈ 6.283, ln 6.283 ≈ 1.838, la mitad es 0.919. El error de 1 de la recta A paga 0.919 + 1²/2 = 1.419; un acierto perfecto paga 0.919. Sobre tres puntos, la parte constante es 3 × 0.919 = 2.757. Recta A: 2.757 + ½ × 1 = 3.257. Recta B: 2.757 + ½ × 1/6 = 2.757 + 0.083 = 2.840. La constante es la misma para las dos rectas; solo cambia la mitad de la suma de los errores al cuadrado, así que con τ fija la mayor verosimilitud es la recta de mínimos cuadrados [deducido; una cuadrícula de 150,801 combinaciones de W y β en el notebook pone el MSE más bajo y la mayor verosimilitud en el mismo punto, W = 1.5, β ≈ 2/3].

## Sección 4: Por qué dos pérdidas

| Salida | Distribución supuesta | Pérdida | Fuentes |
|---|---|---|---|
| Un número real | Gaussiana, τ fija | Error cuadrático medio | S47 §5.5.1; S28 §6.2.1.1 |
| Una palabra del vocabulario | Categórica (softmax sobre el vocabulario) | Entropía cruzada | S28 §6.2.1.1; S28 §6.2.2.3 |

Goodfellow señala que una capa de salida lineal "is often used to produce the mean of a conditional Gaussian distribution" (es decir, se usa con frecuencia para producir la media de una distribución gaussiana condicional) [S28, §6.2.2.1, ec. 6.17]. Bishop llama a la log-verosimilitud negativa "an error function" (es decir, una función de error) [S49, §1.2.3, p. 23] y trata la regresión logística multiclase, con su función de error de entropía cruzada sobre objetivos 1-de-K, en el capítulo 4 [S49, §4.3.4, ec. 4.108]. Un principio da las dos pérdidas. Solo cambia la distribución de salida supuesta.

## Sección 5 (Laboratorio de matemáticas): los supuestos y la escala

**Paso 5, los supuestos.**
1. **Independencia.** Las secuencias (o los ejemplos) se toman de forma independiente: "drawn independently" (es decir, tomadas de forma independiente) [S47, §5.5, p. 128], más adelante i.i.d. [S47, §5.5.1, p. 130]. Los tokens dentro de una secuencia no necesitan ese supuesto (paso 1).
2. **Familia de modelos fija.** θ recorre solo p_θ. Si los datos quedan fuera de ella, la mejor θ es el miembro más cercano en entropía cruzada, no la verdad [deducido de H(q, p) = H(q) + D_KL(q‖p), S31].
3. **Muestra de entrenamiento.** El ajuste usa los datos de entrenamiento. La generalización es el episodio 13.
4. **Ruido fijo para el MSE.** Si τ también se aprende, el término N ln τ ya no desaparece de la log-verosimilitud negativa, así que la pérdida deja de ser error cuadrático simple [deducido].

**Paso 6, la escala.** Dividir entre N cambia la escala de la pérdida. No cambia el minimizador, pero sí el tamaño del gradiente [S47, §5.5, p. 129]. La suma de las dos palabras, 1.715, tiene un gradiente del doble que la media, 0.857 (N = 2); con millones de palabras, millones de veces más grande. Así que el tamaño de paso η se fija con la media: la tasa de aprendizaje del episodio 9, y la media contra la suma del episodio 10 [deducido; comprobado con un `assert` en el notebook].

## Sección 6: Verificación del mito: "una pérdida de entrenamiento baja significa un buen modelo"

**A favor.** Una pérdida baja significa una verosimilitud alta [paso 3].

**En contra.** La pérdida es un promedio sobre los datos de entrenamiento [S47, §5.5]. Un modelo puede memorizarlos y aun así tropezar con un texto que nunca ha visto. Si el modelo generaliza o no es otra pregunta, para el episodio 13.

## Sección 7: Resumen y pregunta de comprobación

**Resumen.** La verosimilitud es la probabilidad que el modelo le da a los datos que de verdad pasaron. Saca su logaritmo, divide entre N, cambia el signo, y obtienes la pérdida media, así que maximizar la verosimilitud es minimizar la pérdida. Para palabras, esa pérdida es la entropía cruzada. Para números con ruido gaussiano fijo, es el error cuadrático medio. Se apoya en muestras independientes, una familia de modelos fija, los datos de entrenamiento y una τ fija.

**Pregunta de comprobación.** Un lote tiene tres palabras, y el modelo les da a las palabras observadas probabilidades de 0.5, 0.25 y 0.8. (1) ¿Cuál es la verosimilitud? (2) ¿Cuánto vale la pérdida media L? (3) Con τ = 1, ¿cuánto paga, en log-verosimilitud negativa, una predicción que falla por dos?

*Respuesta:* (1) 0.5 × 0.25 = 0.125, × 0.8 = 0.1. (2) −ln 0.1 = 2.303, ÷ 3 = 0.768 nats. (3) 0.919 + 2²/2 = 0.919 + 2 = 2.919.

**Pruébalo.** Multiplica tres probabilidades y suma sus logaritmos; corre la búsqueda en cuadrícula del notebook; calcula la log-verosimilitud negativa gaussiana de la recta C (W = 1.5, β = 1/2). La respuesta de la recta C es una autocomprobación del notebook y no se muestra en la lámina de Pruébalo.

**Después de esto, puedes explicar…**
- Qué es la verosimilitud, y por qué la regla de la cadena la vuelve un producto de las probabilidades que un modelo de lenguaje ya da.
- Por qué maximizar la verosimilitud es minimizar la pérdida media: logaritmo, dividir entre N, cambiar el signo.
- Por qué el error cuadrático medio es máxima verosimilitud para una salida real con ruido gaussiano de τ fija, y la entropía cruzada para una palabra.
- Los supuestos detrás de esa equivalencia, y por qué la media, no la suma, fija la escala del gradiente.

## Números deducidos (todos comprobados en el notebook)

| Cantidad | Cuenta | Valor |
|---|---|---|
| Dos caminos | 0.30 × 0.60; −ln 0.18; ÷ 2 · (1.204 + 0.511) / 2 | 0.18; 1.715; 0.857 · 0.857 |
| Modelo 2 | 0.40 × 0.50; pérdida (Ep 7) | 0.20; 0.805 |
| Subdesbordamiento | 0.5¹⁰⁰⁰ · 0.5¹⁰⁷⁵ (float64) | 9.33 × 10⁻³⁰² · 0 |
| Logaritmo, producto → suma | ln 0.3 + ln 0.6 | −1.204 + (−0.511) = −1.715 |
| El logaritmo es monótono | ln 0.20 contra ln 0.18 | −1.609 > −1.715 |
| Dividir entre N, cambiar el signo | −1.715 / 2; × −1 | −0.857; 0.857 |
| Constante gaussiana, τ = 1 | 2π; ln 2π; ½ ln 2π | 6.283; 1.838; 0.919 |
| El error de 1 de la recta A | 0.919 + 1²/2 | 1.419 |
| Tres constantes | 3 × 0.919 | 2.757 |
| Total de la recta A | 2.757 + ½ × 1 | 3.257 |
| Total de la recta B | 2.757 + ½ × 1/6 | 2.840 |
| Total de la recta C (autocomprobación de Pruébalo, no sale en pantalla) | 2.757 + ½ × 1/4 | 2.882 |
| Gradiente de la suma contra la media | N = 2 | × 2 |
| Pregunta de comprobación | 0.5 × 0.25 × 0.8; −ln 0.1 / 3; 0.919 + 2²/2 | 0.1; 0.768; 2.919 |

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S31 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 3, §§3.6, 3.13. https://www.deeplearningbook.org/contents/prob.html | Chain rule; cross-entropy and KL (from Ep 4) |
| S28 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 6, §6.2.1 "Cost Functions", §6.2.1.1 (pp. 173–174, eqs. 6.12–6.13), §6.2.2.1 (p. 177, eq. 6.17), §6.2.2.3. https://www.deeplearningbook.org/contents/mlp.html | Cross-entropy as negative log-likelihood; MSE from a Gaussian; linear Gaussian output; softmax (from Ep 4). Web text |
| S47 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 5, §5.5 (pp. 128–129) and §5.5.1 (pp. 130–131), eqs. 5.56–5.66. https://www.deeplearningbook.org/contents/ml.html | Maximum likelihood; log and 1/N; independence; Gaussian and MSE. Web text |
| S49 | Bishop, *Pattern Recognition and Machine Learning* (Springer, 2006): ch. 4 (p. 179), §4.3.4 (p. 209, eqs. 4.107–4.108), §1.2.3 (p. 23), §1.1 (p. 9). https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/ | Titles; "error function"; least squares as maximum likelihood; multiclass cross-entropy with 1-of-K targets (§4.3.4). Read in a full copy of the book; cite by section |
| S53 | Jurafsky and Martin, *Speech and Language Processing*, 3rd ed. draft, ch. 7, §7.7, eqs. 7.54–7.58. https://web.stanford.edu/~jurafsky/slp3/7.pdf | Average cross-entropy over the batch (the loss being maximized as a likelihood). A draft edition; pages inferred from headers |

Las fuentes del error cuadrático medio y la entropía cruzada como pérdidas, el entrenamiento y la inferencia, y la lección de 3Blue1Brown sobre la función de costo están en el informe del episodio 7.

## Pendientes

- Revisión en la versión impresa de Goodfellow pp. 128–131 y 173–177 (se cita por sección mientras tanto).
- Bishop ecs. 4.90 y 4.108, y §3.1.1: comprobadas en una copia completa (4.90 es el error de entropía cruzada de dos clases, 4.108 el multiclase; §3.1.1 es "Maximum likelihood and least squares").
- Redacción del supuesto 4 (resuelto). El borrador de investigación decía que si τ también se aprende, "the least-squares answer is no longer the winner" (es decir, la respuesta de mínimos cuadrados deja de ser la ganadora). Con una sola τ compartida y aprendida junto con lo demás, la log-verosimilitud negativa es N ln τ + Σ(y − ŷ)²/(2τ²) + una constante, así que para cada τ los mejores W y β siguen siendo los de mínimos cuadrados (y τ² sale igual al MSE); lo que cambia es que la pérdida deja de ser error cuadrático simple. La narración se volvió a grabar para decir exactamente eso ("Learn tau too, and the loss is no longer plain squared error", es decir, si aprendes también tau, la pérdida deja de ser error cuadrático simple).
- Convención para contar N: si el primer token de una secuencia es un término de la pérdida. Se fija en el episodio 9.
