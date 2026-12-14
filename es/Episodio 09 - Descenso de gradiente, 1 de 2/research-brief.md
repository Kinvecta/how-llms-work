# Episodio 9: Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano

**Serie:** Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers
**Duración:** 16:44 (video en inglés)
**Complemento:** notebook de Colab "Episodio 09 - Descenso de gradiente, 1 de 2" (la regla de actualización y un paso en el tazón del episodio 6; pasos que se achican solos; el valle κz² y el factor 1 − 2ηκ; seis tasas de aprendizaje, las zonas y el conteo de pasos; el tazón z₁² + 2z₂², su límite, el mejor paso repetido y la carrera contra 0.278; tazones alargados, incluidos los tres puntos del episodio 7; la sorpresa de tapete; el mito; la pregunta de comprobación; cada número comprobado con un `assert`).

> **Nota.** Este es el episodio 1 de 2 de un mismo tema. El archivo de investigación original, "Gradient Descent: Walking Downhill", se planeó como un solo video de unos 16 minutos y se dividió en dos. Este informe conserva la primera mitad: la regla de actualización y la tasa de aprendizaje (sección 2), el control deslizante de la tasa de aprendizaje sobre la pérdida de tapete (sección 3), los pasos 1 a 3 del Laboratorio de matemáticas (el valle de una perilla, los casos, y el tazón con sus parientes alargados) y el primer mito ("una tasa de aprendizaje más chica siempre es más segura"). El **episodio 10, Descenso de gradiente, 2 de 2,** se queda con los pasos 4 y 5 del Laboratorio de matemáticas (la escala 1/N de la media contra la suma, y los gradientes de minilote (en inglés, mini-batch)) y con la sección 4 (minilotes), además del inciso (c) de la pregunta de comprobación del archivo de investigación, la suma de cuatro copias de 3z². Esa segunda mitad se volvió a dividir al producirse: el **episodio 11, Dónde se atora el descenso de gradiente,** se queda con la sección 5 (lo que el descenso de gradiente no promete: puntos silla, regiones planas, mínimos locales) y con el mito de que el descenso de gradiente siempre llega a la mejor respuesta. El momentum, al que apuntaba el paso 6, ya tiene su propio episodio: el **episodio 12, El momentum, a mano.**
>
> **Numeración.** El archivo de investigación usaba el orden anterior de los episodios. Todas las referencias de aquí usan el actual: su "episodio 5" del tazón y el excursionista es el **episodio 6** (el gradiente); su "el episodio 5 movió z para tapete" es el **episodio 5** (derivadas); su "juguete del episodio 6" es el **episodio 7** (la pérdida, tres puntos); su episodio de "los pesos detrás de z" es el **episodio 17** (retropropagación). Temas que siguen: episodio 10, descenso de gradiente 2 de 2 (media contra suma, minilotes); 11, dónde se atora el descenso de gradiente; 12, momentum; 13, generalización; 14, ejemplos de entrenamiento; 15, tokens y embeddings; 16, la neurona; 17, retropropagación; 18, el entrenamiento de principio a fin (Adam); 19, representaciones; 20, contar palabras.

---

## Objetivos de aprendizaje

Al terminar este episodio, quien lo vea debe poder:

1. Escribir la actualización θ ← θ − η∇_θ L(θ) y decir qué hace cada parte.
2. Deducir el factor 1 − 2ηκ para el valle κz² y usarlo para predecir, antes de correr nada, si una tasa de aprendizaje se desliza hacia el fondo, llega en un paso, salta, rebota o se dispara.
3. Explicar por qué, en un tazón con varias direcciones, la dirección más empinada pone el límite de η, y por qué un tazón alargado es lento para toda η.
4. Explicar por qué el mejor paso individual no es el mejor paso para repetir, y por qué "una tasa de aprendizaje más chica siempre es más segura" es un mito.

## Ejemplo de toda la serie

> "El gato se sentó en el tapete porque estaba cansado." (En inglés: "The cat sat on the mat because it was tired.")

El episodio 5 movió la puntuación z de "tapete" (los demás candidatos con un peso total de R = 0.70), con pendiente −0.70 para la sorpresa de tapete respecto a su puntuación. Este episodio hace girar z con una tasa de aprendizaje, sobre una pérdida con **N = 1** término: la sorpresa de "tapete", −ln 0.30 = 1.204 nats [Ep 4; S31]. Aquí z es la única perilla; en un modelo real, lo que se ajusta son los pesos que están detrás de z (episodio 17). Las probabilidades son ilustrativas.

Los ejemplos principales resueltos son cuadráticas exactas: el valle f(z) = κz² y el tazón del episodio 6, f = z₁² + 2z₂² desde (1, 1), con altura 3.

## Notación nueva

| Símbolo | Significado |
|---|---|
| ∇_θ L(θ) | Gradiente de la pérdida respecto a todas las perillas (episodio 6) |
| η | La tasa de aprendizaje (se nombra en el episodio 8). Goodfellow escribe ε; esta serie usa η, como Ruder |
| κ | Inclinación de f(z) = κz², κ > 0 (no a: los episodios 2 y 5 usan a) |
| z⁽ᵏ⁾, z_k | z después de k pasos; k es un contador de pasos, un índice mudo como la k sumada del episodio 3 |
| 1 − 2ηκ | "El factor": por lo que un paso multiplica z |

Se reutilizan: θ (Ep 1); ln, sorpresa (Ep 4); pendientes y la regla de la potencia (Ep 5); el gradiente y el tazón (Ep 6); L(θ), N, los tres puntos, u, y, W, β (Ep 7).

## Sección 1: Apertura

Tres excursionistas empiezan en la misma colina con niebla y sienten la misma pendiente: pasos diminutos (todavía cerca de la cima al atardecer), saltos gigantes (lanzados del otro lado) y pasos justo del tamaño correcto (pronto en el fondo).

**Idea central.** Los tres caminan igual; solo cambia la zancada, y la zancada lo decide todo. Cuando un modelo de lenguaje aprende, camina cuesta abajo sobre su pérdida, y la zancada es la tasa de aprendizaje. El episodio 6 dio un paso en el tazón (3 → 1.36 con η = 0.1; 3 → 19 con η = 1). El entrenamiento da miles.

## Sección 2: La regla de actualización y la tasa de aprendizaje

El episodio 6 encontró la dirección: contra el gradiente. Goodfellow escribe el paso x′ = x − ε∇ₓf(x), donde ε es "the learning rate, a positive scalar determining the size of the step" (la tasa de aprendizaje, un escalar positivo que determina el tamaño del paso) [S37, §4.3, ec. 4.5]. Ruder escribe θ = θ − η·∇θJ(θ) [S58, §2.1]. Aquí:

> θ ← θ − η ∇_θ L(θ)

Léela pieza por pieza: θ son todas las perillas; el gradiente es la lista de pendientes y apunta cuesta arriba lo más rápido posible; el signo menos nos hace ir cuesta abajo; η es qué tan lejos ir. Repite hasta que el gradiente sea cero o muy cercano a cero [S37, §4.3]. El capítulo en borrador de Jurafsky y Martin dice que el entrenamiento de un modelo de lenguaje corre mediante descenso de gradiente [S53, §7.7].

**Los pasos se achican solos.** El paso es η × pendiente, así que, a medida que el terreno se aplana cerca del fondo, los pasos se achican incluso con una η fija [deducido; en z² con η = 0.1 los pasos son 0.2, 0.16, 0.128, …].

**Por qué η necesita cuidado.** Ruder nombra las dos fallas: "painfully slow convergence" (convergencia dolorosamente lenta) cuando es muy chica, y una fluctuación "or even to diverge" (o incluso divergir) cuando es muy grande [S58, §3]. 3Blue1Brown describe el pasarse y el oscilar [S51].

## Laboratorio de matemáticas, paso 1: una perilla

f(z) = κz², κ > 0, así que f′(z) = 2κz [S42; Ep 5]. Entonces

z⁽ᵏ⁺¹⁾ = z⁽ᵏ⁾ − η·2κz⁽ᵏ⁾ = (1 − 2ηκ) z⁽ᵏ⁾, así que z⁽ᵏ⁾ = (1 − 2ηκ)ᵏ z⁽⁰⁾ [deducido].

Como el fondo está en 0, z es la distancia al fondo: un factor de 0.8 conserva el 80% de ella en cada paso.

**Seis tasas de aprendizaje** (κ = 1, z⁽⁰⁾ = 1) [deducido; comprobado con asserts en el notebook]:

| η | Factor | z después de 1, 2, 3 pasos | |
|---|---|---|---|
| 0.1 | 0.8 | 0.8, 0.64, 0.512 (luego 0.4096) | se desliza hacia el fondo, despacio |
| 0.25 | 0.5 | 0.5, 0.25, 0.125 | a la mitad |
| 0.5 | 0 | 0 | un paso: la pendiente en z = 1 es 2, y 0.5 × 2 = 1 = la distancia |
| 0.75 | −0.5 | −0.5, 0.25, −0.125 | salta de lado, se achica |
| 1 | −1 | −1, 1, −1 | rebota para siempre |
| 1.25 | −1.5 | −1.5, 2.25, −3.375 | diverge |

## Laboratorio de matemáticas, paso 2: los casos

|1 − 2ηκ| < 1 exactamente cuando 0 < η < 1/κ: converge. Entre 0 y 1/(2κ), z se desliza hacia el fondo desde un lado. Con η = 1/(2κ) cae en 0 en un paso. Entre 1/(2κ) y 1/κ, z salta al otro lado de 0 pero se achica. Con η = 1/κ el factor es −1: z rebota entre ±z⁽⁰⁾ para siempre. Por encima de 1/κ crece: divergencia [deducido].

**Pasos para llegar a |z| ≤ 0.01** (κ = 1, z⁽⁰⁾ = 1): 228 con η = 0.01, 7 con 0.25, 1 con 0.5. Para η chica, la cuenta es más o menos ln 100 / (2η) ≈ 2.3/η [deducido; dentro del 2% para η ≤ 0.01 en el notebook].

## Laboratorio de matemáticas, paso 3: el tazón del episodio 6

f = z₁² + 2z₂², ∇f = (2z₁, 4z₂). La regla se separa por coordenada: desde (1, 1), z₁⁽ᵏ⁾ = (1 − 2η)ᵏ y z₂⁽ᵏ⁾ = (1 − 4η)ᵏ, así que f⁽ᵏ⁾ = (1 − 2η)²ᵏ + 2(1 − 4η)²ᵏ. Los dos factores necesitan tamaño menor que 1: η < 1 y η < 0.5. La dirección más empinada pone el límite.

| η | f después de 0, 1, 2, 3 pasos |
|---|---|
| 0.1 | 3, 1.36, 0.669, 0.355 (factores 0.8 y 0.6: 0.64 + 0.72 = 1.36) |
| 1/3 | 3, 0.333, 0.037, 0.004 (exactamente 3/9ᵏ) |
| 0.278 | 3, 0.222, 0.039, 0.008 |
| 0.5 | 3, 2, 2, 2 (z₂ = −1, 1, −1) |
| 0.52 | 3, 2.334, 2.721 |
| 1 | 3, 19, 163, 1459 |

Los primeros pasos reproducen el 1.36 y el 19 del episodio 6. El límite de 0.556 (5/9) y el mejor paso individual (η ≈ 0.278, es decir 5/18, altura 0.222) del episodio 6 son para un paso desde (1, 1); repetir la regla es estable solo por debajo de 0.5, y con η = 0.52 el segundo paso devuelve lo que ganó el primero [deducido].

**El mejor paso para repetir.** Hace que los dos factores tengan el mismo tamaño: 1 − 2η = −(1 − 4η), así que η = 1/3 y los dos factores son 1/3. Cinco pasos dejan las dos coordenadas a menos de 0.01 ((1/3)⁴ ≈ 0.0123, (1/3)⁵ ≈ 0.0041). La carrera: 0.278 va adelante después de un paso (0.222 contra 0.333), atrás en el paso 2 (0.039 contra 0.037) y más o menos al doble de altura en el paso 3 (0.008 contra 0.004) [deducido].

**Por qué una inclinación despareja es lenta.** Para f = z₁² + κz₂², la mejor η repetida es 1/(1 + κ) y el mejor factor es (κ − 1)/(κ + 1). Con una dirección 50 veces más empinada (f = z₁² + 50z₂²), el mejor factor es 49/51 ≈ 0.961 y se necesitan 116 pasos para achicar la distancia 100 veces. La pérdida del episodio 7 para los tres puntos (u = (1, 2, 3), y = (2, 4, 5), ŷ = Wu + β, MSE) es uno de esos tazones: su matriz de curvatura es (2/3)[[14, 6], [6, 3]], así que κ = 5.546 y 0.1202 a lo largo de sus dos direcciones principales (unos 5.55 y 0.120; razón 46.1), mejor factor 0.958, y 106.2, o sea unos 107 pasos para achicar 100 veces [deducido]. Goodfellow: el mal condicionamiento "can manifest by causing SGD to get 'stuck'" (puede manifestarse haciendo que el SGD se quede "atorado") [S59, §8.2.1].

**Analogía (original).** Un patinador en una media tubería larga que baja suavemente: paredes empinadas, piso suave. Una zancada segura para las paredes es diminuta a lo largo del piso.

## Sección 3: El control deslizante sobre la pérdida de la oración

N = 1. L(z) = −ln p, con p = e^z / (e^z + R), R = 0.70. Empieza en z = ln 0.30 = −1.204: p = 0.300, L = 1.204. El gradiente es dL/dz = −(1 − p) = −0.70 [Ep 5; deducido]. Un paso es z ← z + 0.70η, así que después de un paso p = 1 / (1 + (7/3)·e^(−0.70η)). Los pasos siguientes repiten la regla (deducido, redondeado a tres decimales, comprobado con asserts en el notebook):

| η | Después de 1 paso: p, L | Después de 10 pasos: p, L |
|---|---|---|
| 0.1 | 0.315, 1.155 | 0.447, 0.806 |
| 1 | 0.463, 0.770 | 0.894, 0.112 |
| 5 | 0.934, 0.068 | 0.984, 0.016 |

Una η más grande es más rápida en todas las corridas revisadas (η de 0.01 a 1000, después de 1 y de 10 pasos; revisado numéricamente, no demostrado), y nada se dispara: dL/dz es negativa en todas partes, así que L baja siempre que z sube, para toda η [deducido]. No hay un fondo del que pasarse, y p solo se acerca a 1, así que la pérdida sigue bajando hacia cero y nunca lo alcanza. El tazón es el caso difícil. El video muestra solo los valores de p después de un paso.

## Sección 4: Mito: "una tasa de aprendizaje más chica siempre es más segura"

**A favor.** Cualquier η en (0, 1/κ) es estable; una demasiado grande puede divergir [S58, §3].

**En contra.** Los pasos necesarios crecen como 1/η (228 con 0.01 contra 7 con 0.25, paso 2). En las regiones planas el gradiente ya es chico, así que una η chica se arrastra [S59, §8.2.3; deducido]. La mejor η del tazón (1/3) no es la más chica (paso 3). Los entrenamientos reales tienen un presupuesto: "atorarse" aquí significa que el presupuesto se acaba antes de que llegues, no un teorema.

## Sección 5: Resumen y pregunta de comprobación

**Resumen.** El descenso de gradiente repite θ ← θ − η∇_θ L(θ). En el valle κz², cada paso multiplica la distancia al fondo por el mismo factor, 1 − 2ηκ, así que η debe quedarse por debajo de 1/κ, y exactamente la mitad de eso llega en un paso. En un tazón con varias direcciones, la más empinada pone el límite. Cuando un tazón está alargado, toda η es lenta.

**Pregunta de comprobación.** f(z) = 3z². (1) ¿Para qué η converge el descenso de gradiente? (2) Desde z = 1 con η = 0.1, ¿cuánto valen z y f después de un paso? (3) ¿Qué η llega exactamente al fondo en un solo paso?

*Respuesta:* (1) κ = 3, así que 0 < η < 1/3. (2) El factor es 1 − 2(0.1)(3) = 1 − 0.6 = 0.4, así que z = 0.4 y f = 3 × 0.16 = 0.48, cuando antes valía 3. (3) La mitad de 1/3: η = 1/6 [deducido]. (El inciso (c) del archivo de investigación, la suma de cuatro copias de f, es del episodio 10.)

**Inténtalo.** Elige tu propia κ y encuentra la η de un paso; en el notebook, mueve η alrededor de 1/κ; en el tazón, haz una carrera de cinco pasos con 0.278 contra cinco con 1/3. El error que debes evitar: juzgar una tasa de aprendizaje por un solo paso.

**Después de esto, puedes explicar…**
- Qué hace cada pieza de la regla de actualización, y por qué los pasos se achican cerca del fondo.
- Por qué el factor 1 − 2ηκ lo decide todo en un valle de una perilla, y por qué η debe quedarse por debajo de 1/κ.
- Por qué "demasiado grande" depende de la dirección más empinada, y por qué un tazón alargado es lento.
- Por qué el mejor paso individual no es el mejor paso para repetir.

## Plan visual

| Momento | Imagen | Fuente de la idea |
|---|---|---|
| Apertura | Tres excursionistas en la niebla, tres zancadas | Adaptación de Kinvecta de `x_gradient`, `x_learnrate` |
| Regla de actualización | La regla con etiquetas; huellas, no una pelota rodando | Original; Ruder usa la pelota para el momentum [S58, §4.1] |
| Valle | Caminante sobre κz², flechas doradas numeradas, medidor del factor, barras de distancia | Original |
| Zonas | Recta numérica de η: se desliza / un paso / salta / rebota / se dispara | Original |
| Tazón | El tazón del episodio 6, caminos para η = 0.1, 1/3, 0.5; la carrera contra 0.278 | Original |
| Alargado | Tazón de 50 a 1; la pérdida del episodio 7; el patinador en la media tubería | Original |
| Tapete | Control deslizante de la tasa de aprendizaje sobre la pérdida de tapete, lecturas de p | Original |
| Mito | Pasos para converger contra η | Original |

## Números deducidos (todos comprobados con asserts en el notebook)

| Cantidad | Cuenta | Valor |
|---|---|---|
| Un paso del episodio 6 | (1, 1) − η(2, 4), η = 0.1 y 1 | 1.36; 19 |
| Factor, κ = 1 | 1 − 2η para η = 0.1, 0.25, 0.5, 0.75, 1, 1.25 | 0.8, 0.5, 0, −0.5, −1, −1.5 |
| Sucesiones | factorᵏ | 0.8, 0.64, 0.512 (0.4096) · 0.5, 0.25, 0.125 · 0 · −0.5, 0.25, −0.125 · −1, 1, −1 · −1.5, 2.25, −3.375 |
| Llegada en un paso, κ = 1 | 0.5 × pendiente 2 | 1 = la distancia |
| Pasos hasta 0.01 | κ = 1, z⁽⁰⁾ = 1 | 228 (η 0.01), 7 (0.25), 1 (0.5); ≈ 2.3/η |
| Factores del tazón, η = 0.1 | 1 − 2η, 1 − 4η; 0.8² + 2 × 0.6² | 0.8, 0.6; 0.64 + 0.72 = 1.36 |
| Alturas del tazón | η = 0.1 · 0.5 · 1 · 0.52 | 3, 1.36, 0.669, 0.355 · 3, 2, 2, 2 · 3, 19, 163, 1459 · 3, 2.334, 2.721 |
| Límite del tazón | min(1, 0.5) | 0.5 |
| Resultados de un paso (Ep 6) | 5/9; 5/18 → altura | 0.556; 0.278 → 0.222 |
| Mejor paso repetido | 1 − 2η = −(1 − 4η) | η = 1/3, alturas 3/9ᵏ: 0.333, 0.037, 0.004; 5 pasos hasta 0.01 |
| La carrera, η = 0.278 | alturas | 0.222, 0.039, 0.008 |
| Alargado 50 a 1 | 49/51; ln 0.01 / ln(49/51) | 0.961; 116 pasos |
| Los tres puntos del episodio 7 | valores propios de (2/3)[[14, 6], [6, 3]], a la mitad | κ 5.546, 0.1202; razón 46.1; factor 0.958; 106.2 → 107 pasos |
| Tapete, un paso | p desde 0.30, η = 0.1, 1, 5 | 0.315, 0.463, 0.934 (L 1.155, 0.770, 0.068) |
| Tapete, diez pasos | igual | 0.447, 0.894, 0.984 (L 0.806, 0.112, 0.016) |
| Pregunta de comprobación | κ = 3 | η < 1/3; factor 0.4 → z 0.4, f 0.48; η = 1/6 |

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S31 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 3, §3.13. https://www.deeplearningbook.org/contents/prob.html | Surprisal (from Ep 4) |
| S37 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 4, §4.3, eq. 4.5. https://www.deeplearningbook.org/contents/numerical.html | The update rule; "a positive scalar determining the size of the step"; stopping when the gradient is near zero. Inner pages vary between fetches: cite by section |
| S42 | OpenStax, *Calculus Volume 1*, §3.3, "Differentiation Rules", §3.3. https://openstax.org/books/calculus-volume-1/pages/3-3-differentiation-rules | Power rule: the slope of z² is 2z (from Ep 5) |
| S51 | 3Blue1Brown, "Gradient descent, how neural networks learn," *Neural networks*, Chapter 2 (Oct 16, 2017). https://www.3blue1brown.com/lessons/gradient-descent | Overshooting and oscillating |
| S53 | Jurafsky and Martin, *Speech and Language Processing*, 3rd ed. draft, ch. 7, §7.7. https://web.stanford.edu/~jurafsky/slp3/7.pdf | Language-model training by gradient descent (from Ep 8) |
| S58 | Ruder, "An overview of gradient descent optimization algorithms," arXiv:1609.04747 (v1 2016; v2 Jun 15, 2017). https://arxiv.org/abs/1609.04747 | §2.1 the update θ = θ − η·∇θJ(θ); §3 "painfully slow convergence", "or even to diverge"; §4.1 (the ball is momentum) |
| S59 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 8, §8.2.1 (ill-conditioning) and §8.2.3 (flat regions). https://www.deeplearningbook.org/contents/optimization.html | "can manifest by causing SGD to get 'stuck'". Web text |

Referencias a otros episodios: episodio 5 (derivadas; la regla de la potencia; la pendiente −0.70 de tapete con R = 0.70), episodio 6 (el gradiente; el tazón f = z₁² + 2z₂² desde (1, 1); un paso, 1.36 y 19; límite de un paso, 0.556, y mejor paso individual, 0.278), episodio 7 (la pérdida; los tres puntos y el error cuadrático medio), episodio 8 (máxima verosimilitud; se nombra η; la media, no la suma, fija la escala del gradiente). Las fuentes de los minilotes y de la escala 1/N están en el informe del episodio 10; las de los puntos silla y los mínimos locales están en el informe del episodio 11.

## Pendientes

- Revisión opcional en la edición impresa de Goodfellow §4.3 (ec. 4.5) y §8.2.1, y de los números de ecuación de Ruder.
- Redacción: la frase de Goodfellow sobre "stuck" habla del SGD; la narración dice "descenso de gradiente". Es suficientemente cercano para el video (el SGD es descenso de gradiente sobre minilotes, episodio 10), pero en una publicación impresa hay que citarlo como SGD.
- "Más grande fue más rápido en todas las corridas que revisamos" para la pérdida de tapete es una comprobación numérica (η de 0.01 a 1000), no una demostración; el video dice "en todas las corridas que revisamos".
- La regla práctica de 2.3/η pasos hasta 0.01 es aproximada: 230 contra los 228 exactos con η = 0.01.
- Los calendarios de la tasa de aprendizaje (η que disminuye) y "época": se definen en el episodio 10 (ruido de los minilotes) o en el episodio 18 (el entrenamiento de principio a fin).
- La página publicada y el video del episodio 8 dicen que la generalización es el "episodio diez"; ahora es el episodio 13 (el 11 hasta que el descenso de gradiente pasó a ser tres episodios, el 12 hasta que el momentum tuvo el suyo). La nota está en el README del episodio 8.
