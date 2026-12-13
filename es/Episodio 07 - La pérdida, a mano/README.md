# Episodio 7 · La pérdida, a mano

[![Ver en YouTube, en inglés](https://img.shields.io/badge/ver-YouTube%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/ia7aFhn_20k) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/07/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20traducida-lightgrey)](transcripcion/Episodio%2007%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/qzDae9gvggc)

**Video en español:** próximamente. Mientras tanto, puedes ver la [versión en inglés](https://youtu.be/ia7aFhn_20k) · [Página del episodio en inglés](../../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/)

> **Un aviso sobre el inglés.** Por ahora el video y las diapositivas de este episodio solo existen en inglés. Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground ya están en español. Las palabras de juguete se tradujeron (*mat* = tapete, *floor* = piso, *sofa* = sofá, *other* = otro), y los números son exactamente los mismos: las probabilidades de este episodio son un ejemplo de juguete, no salidas de un modelo real. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 11:21 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · **Matemáticas:** ŷ = Wu + β, L(θ) = (1/N) Σ (yᵢ − ŷᵢ)², H(q, p) = −Σ q ln p y perplejidad = e^L · **Código:** NumPy y matplotlib, corre en cualquier lado

Tres puntos en una cuadrícula. Dos rectas que pasan entre ellos. Una recta falla un solo punto, por uno; la otra falla los tres, pero solo un poquito. ¿Cuál es mejor? Seguro tienes una corazonada. Una computadora necesita un número, y no solo "mejor": cuánto mejor. En el episodio 6 aprendimos a dar un paso cuesta abajo; este episodio, el primero de dos sobre qué significa aprender, le pone nombre a la altura sobre la que bajamos: la pérdida. Cada paso se resuelve a mano: el error cuadrático medio de dos rectas (1/3 y 1/18, seis veces más chico), una tercera recta para confirmar, la entropía cruzada de una palabra que se reduce a un solo término, ln 0.30 a partir de ln 3 y ln 10, y una pérdida de 0.857 nats para dos palabras. Y luego el mito: un modelo que acierta todavía puede pagar.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, unos 20 minutos) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 7](https://kinvecta.github.io/how-llms-work/es/07/playground.html): tres escenas, *Rectas y cuadrados*, *El paisaje de la pérdida* y *La pérdida para palabras*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/07/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 7: Rectas y cuadrados · El paisaje de la pérdida · La pérdida para palabras"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 3](../Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/) (la capa lineal ŷ = Wu + β), el [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) (la sorpresa y la perplejidad) y el [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) (dar un paso cuesta abajo). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Los tiempos son los del video en inglés. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/07/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video en inglés (24 capítulos)</summary>

- [0:00](https://youtu.be/ia7aFhn_20k?t=0) Intro, y luego: dos rectas, ¿cuál es mejor?
- [0:35](https://youtu.be/ia7aFhn_20k?t=35) ¿La altura de qué? La pérdida
- [1:01](https://youtu.be/ia7aFhn_20k?t=61) Tres partes
- [1:28](https://youtu.be/ia7aFhn_20k?t=88) Un modelo es una función con perillas
- [1:48](https://youtu.be/ia7aFhn_20k?t=108) Entrenamiento contra inferencia
- [2:11](https://youtu.be/ia7aFhn_20k?t=131) Tres ejemplos
- [2:37](https://youtu.be/ia7aFhn_20k?t=157) La recta A a mano: predicciones y errores · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=2)
- [3:06](https://youtu.be/ia7aFhn_20k?t=186) Eleva al cuadrado, suma, divide: MSE = 1/3 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=6)
- [3:34](https://youtu.be/ia7aFhn_20k?t=214) La recta B a mano · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=4)
- [4:07](https://youtu.be/ia7aFhn_20k?t=247) La pérdida de la recta B: 1/18 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#landscape&m=3)
- [4:31](https://youtu.be/ia7aFhn_20k?t=271) Fallar un poco en todos los puntos gana (mínimos cuadrados, recta C) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=3)
- [5:09](https://youtu.be/ia7aFhn_20k?t=309) Dardos: una imagen del error al cuadrado · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=7)
- [5:30](https://youtu.be/ia7aFhn_20k?t=330) La pérdida para palabras
- [5:55](https://youtu.be/ia7aFhn_20k?t=355) Entropía cruzada: solo sobrevive un término
- [6:27](https://youtu.be/ia7aFhn_20k?t=387) −ln 0.30 a mano = 1.204 nats · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=1)
- [7:00](https://youtu.be/ia7aFhn_20k?t=420) Un término contra la pérdida: 0.857 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=2)
- [7:37](https://youtu.be/ia7aFhn_20k?t=457) Pérdida y perplejidad · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=3)
- [7:54](https://youtu.be/ia7aFhn_20k?t=474) Una apuesta: el castigo para palabras · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=6)
- [8:27](https://youtu.be/ia7aFhn_20k?t=507) Mito: la pérdida cuenta respuestas equivocadas · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=5)
- [8:58](https://youtu.be/ia7aFhn_20k?t=538) Resumen
- [9:29](https://youtu.be/ia7aFhn_20k?t=569) Tu turno · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=4)
- [9:51](https://youtu.be/ia7aFhn_20k?t=591) La respuesta
- [10:25](https://youtu.be/ia7aFhn_20k?t=625) Inténtalo esta semana
- [10:53](https://youtu.be/ia7aFhn_20k?t=653) Siguiente: ¿por qué estas dos pérdidas?

</details>

<sub>Los tiempos siguen la lista de capítulos del video en inglés.</sub>

## Lo que vas a aprender

- Qué cambia el aprendizaje: las perillas θ (aquí W y β; millones en un modelo de lenguaje), y la diferencia entre entrenamiento e inferencia
- Cómo calcular a mano el error cuadrático medio (ECM; en las fórmulas lo escribimos MSE, sus siglas en inglés): predice, saca el error, elévalo al cuadrado, suma y divide entre N
- Por qué la recta que falla todos los puntos (1/18) le gana a la que acierta dos veces y falla una (1/3), y por qué es el ajuste de mínimos cuadrados
- Por qué la entropía cruzada contra un objetivo one-hot conserva un solo término: la sorpresa de la palabra observada
- Cómo resolver a mano −ln 0.30 = 1.204 nats, y por qué un término no es la pérdida: la pérdida es la media, 0.857 nats
- Por qué la pérdida y la perplejidad son la misma medida en dos unidades: e^0.857 ≈ 2.36
- Por qué "la pérdida cuenta respuestas equivocadas" es un mito

## Ideas clave

> **En palabras sencillas.** Piensa en una ronda de dardos donde cada tiro paga el cuadrado de lo que se alejó del centro, y la pérdida es el pago promedio. Entrenar es practicar: mover las perillas del modelo hasta que ese promedio sea lo más chico posible. Una palabra se paga distinto: el pago es qué tan sorprendido quedó el modelo con la palabra que de verdad llegó.

- Un modelo es una función con perillas. Aprender significa mover las perillas θ para que un solo número sea chico: la pérdida. El entrenamiento cambia θ; la inferencia corre el modelo con θ fijo.
- La pérdida es una media de N términos. Para un número, cada término es un error al cuadrado: L(θ) = (1/N) Σ (yᵢ − ŷᵢ)².
- Elevar al cuadrado evita que un error hacia arriba y uno hacia abajo se cancelen, y hace que un error grande salga caro.
- Para una palabra, el objetivo q es un vector one-hot (1 para la palabra observada, 0 para las demás), así que la entropía cruzada H(q, p) = −Σ q ln p es solo −ln p de la palabra observada: su sorpresa.
- La pérdida para palabras es la sorpresa media, L(θ) = (1/N) Σ −ln p_θ(token observado). La perplejidad es e^L: si bajas una, la otra baja con ella.
- La pérdida es un castigo que el entrenamiento empuja hacia abajo. No es un conteo de errores: una respuesta correcta con 0.45 todavía paga 0.799 nats.

## Resuelto a mano

**Los datos y el modelo.** Tres ejemplos (u, y): (1, 2), (2, 4), (3, 5), así que N = 3. El modelo: ŷ = Wu + β, dos perillas.

<sub>Mira esta parte (en inglés): [1:28 Un modelo es una función con perillas](https://youtu.be/ia7aFhn_20k?t=88) · [2:11 Tres ejemplos](https://youtu.be/ia7aFhn_20k?t=131)</sub>

> **En palabras sencillas.** Imagina una regla acostada sobre tres puntos, con dos perillas: una decide qué tan inclinada está la regla (W) y la otra a qué altura queda (β). Cada punto es un ejemplo: una entrada u y la respuesta correcta y.

**Recta A: W = 2, β = 0.**

<sub>Mira esta parte (en inglés): [2:37 La recta A a mano: predicciones y errores](https://youtu.be/ia7aFhn_20k?t=157) · [3:06 Eleva al cuadrado, suma, divide: MSE = 1/3](https://youtu.be/ia7aFhn_20k?t=186)</sub>

> **En palabras sencillas.** Piensa en cada punto como el centro de una diana y en la predicción de la recta como un dardo. El error es la distancia entre los dos, y cada dardo paga esa distancia al cuadrado. Suma los tres pagos y divide entre N = 3.

| u | Etiqueta y | Predicción ŷ | Error y − ŷ | Cuadrado |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 2 | 2 × 1 = 2 | 0 | 0 |
| 2 | 4 | 2 × 2 = 4 | 0 | 0 |
| 3 | 5 | 2 × 3 = 6 | 5 − 6 = −1 | (−1)² = 1 |
| | | | Suma | 1 |
| | | | ÷ N = 3 | **MSE = 1/3 ≈ 0.333** |

**Qué observar:** dos de los tres errores son exactamente 0, así que la columna de cuadrados dice 0, 0, 1 y solo el tercer punto aporta a la suma.

**Recta B: W = 1.5, β = 2/3** (el ajuste de mínimos cuadrados).

<sub>Mira esta parte (en inglés): [3:34 La recta B a mano](https://youtu.be/ia7aFhn_20k?t=214) · [4:07 La pérdida de la recta B: 1/18](https://youtu.be/ia7aFhn_20k?t=247)</sub>

> **En palabras sencillas.** Ahora inclina y sube la regla hasta que sea la recta B, y lee las tres distancias nuevas. Esta vez ninguna es cero, así que cada dardo paga un poquito.

| u | Etiqueta y | Predicción ŷ | Error y − ŷ | Cuadrado |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 2 | 1.5 + 2/3 = 13/6 | −1/6 | 1/36 |
| 2 | 4 | 3 + 2/3 = 11/3 | +1/3 | 1/9 = 4/36 |
| 3 | 5 | 4.5 + 2/3 = 31/6 | −1/6 | 1/36 |
| | | | Suma | 6/36 = 1/6 |
| | | | ÷ N = 3 | **MSE = 1/18 ≈ 0.056** |

**Qué observar:** ninguno de los tres errores es 0, y los signos cambian: el punto en u = 2 queda arriba de la recta (+1/3) y los otros dos quedan abajo (−1/6 cada uno). Los tres cuadrados comparten el denominador 36, así que se suman como 1/36 + 4/36 + 1/36 = 6/36.

<!--fig new:ep07-squares | Las rectas A y B sobre los tres puntos, con cada error dibujado como un cuadrado de verdad, a la misma escala. El único error de la recta A, de 1, es un cuadrado de área 1. Los tres errores de la recta B son cuadrados de área 1/36, 4/36 y 1/36, que juntos suman 1/6. Divide cada total entre N = 3: 1/3 contra 1/18.-->

La recta B falla todos los puntos, y su pérdida es seis veces más chica que la de la recta A. Ningún otro par de W y β lo hace mejor. Una más: la **recta C**, W = 1.5, β = 1/2, predice 2, 3.5 y 5; los errores son 0, 1/2 y 0, y el MSE es **1/12 ≈ 0.083**, todavía peor que la recta B.

<sub>Mira esta parte (en inglés): [4:31 Fallar un poco en todos los puntos gana (mínimos cuadrados, recta C)](https://youtu.be/ia7aFhn_20k?t=271)</sub>

<details class="deeper"><summary>Para profundizar: ¿cuadrados o valores absolutos?</summary>

**¿Cuadrados o valores absolutos?** Tomar el valor absoluto de cada error también evitaría que un error hacia arriba y uno hacia abajo se cancelen. Elevar al cuadrado hace algo más: un error grande cuenta más que en proporción, así que un error de 1 cuesta 36 veces lo que uno de 1/6, no 6 veces. Con estos puntos, el error absoluto medio de la recta A es 1/3 y el de la recta B, 2/9: solo 1.5 veces peor; al cuadrado, es 1/3 contra 1/18, seis veces peor. Con valores absolutos gana la recta C (error absoluto medio de 1/6, contra 2/9 de la recta B), así que la pérdida que elijas decide cuál recta es la mejor. Goodfellow, Bengio y Courville escriben el error cuadrático medio sobre el conjunto de entrenamiento como la ec. 5.66 (§5.5.1). El [episodio 8](../../Episode%2008%20-%20Maximum%20Likelihood/) (en inglés) explica de dónde sale el cuadrado.

</details>

**La pérdida para palabras** (después de "El gato se sentó en el"; las probabilidades son el modelo A de juguete, de cuatro palabras, del episodio 4, y son ilustrativas; la palabra observada es tapete).

<sub>Mira esta parte (en inglés): [5:55 Entropía cruzada: solo sobrevive un término](https://youtu.be/ia7aFhn_20k?t=355) · [6:27 −ln 0.30 a mano = 1.204 nats](https://youtu.be/ia7aFhn_20k?t=387) · [7:00 Un término contra la pérdida: 0.857](https://youtu.be/ia7aFhn_20k?t=420) · [7:37 Pérdida y perplejidad](https://youtu.be/ia7aFhn_20k?t=457)</sub>

> **En palabras sencillas.** Una palabra no tiene una distancia que elevar al cuadrado: el modelo reparte probabilidades y los datos revelan una sola palabra. Solo cuenta la probabilidad que le tocó a esa palabra, y el pago es su sorpresa, −ln p. Promedia los pagos de todas las palabras y tienes la pérdida.

| Paso | Cuenta | Resultado |
|---|---|---|
| Cuatro términos | −(1 · ln 0.30 + 0 · ln 0.20 + 0 · ln 0.15 + 0 · ln 0.35) | −ln 0.30 |
| A mano | ln 0.3 = ln 3 − ln 10 ≈ 1.099 − 2.303 = −1.204 | **1.204 nats** |
| Segunda palabra, p = 0.60 | −(ln 6 − ln 10) = −(1.792 − 2.303) | **0.511 nats** |
| La pérdida, N = 2 | (1.204 + 0.511) / 2 = 1.715 / 2 | **0.857 nats** |
| Perplejidad | e^0.857 | **≈ 2.36** |

**Qué observar:** de los cuatro términos solo queda −ln 0.30.

<!--fig new:ep07-one-term | El objetivo es 1 para tapete y 0 para las demás. Objetivo por −ln p da los cuatro términos 1.204, 0, 0 y 0, que suman −ln 0.30 = 1.204.-->

<details class="deeper"><summary>Para profundizar: objetivos que no son one-hot</summary>

**Objetivos que no son one-hot.** La entropía cruzada H(q, p) = −Σ q ln p está definida para cualquier distribución objetivo q (Goodfellow, Bengio y Courville, §3.13, ec. 3.51; consulta el [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/)). Una q one-hot es el caso especial que deja un solo término. Si q le diera 0.5 a tapete y 0.5 a piso, el modelo A pagaría 0.5 × (−ln 0.30) + 0.5 × (−ln 0.20) ≈ 1.407 nats. La fórmula necesita p > 0 donde q > 0, porque −ln 0 es infinito. En aritmética exacta el softmax nunca da 0, así que la pérdida se queda finita; el código trabaja con log-softmax para que también se quede finita en punto flotante.

</details>

Un término no es la pérdida. La pérdida, 0.857, queda entre las dos sorpresas, 1.204 y 0.511, porque es su media, y la perplejidad es e elevado a ese único número.

<!--fig new:ep07-mean-loss | La pérdida es la media de los términos. La sorpresa de tapete es 1.204 y la de la siguiente palabra, 0.511; su media, 0.857 nats, queda justo a la mitad entre las puntas de las dos barras. La perplejidad es e elevado a ese número, más o menos 2.36.-->

<details class="deeper"><summary>Para profundizar: sobre qué se toma la media</summary>

**Sobre qué se toma la media.** Cada término es un token predicho, condicionado a los tokens anteriores: L(θ) = (1/N) Σₜ −ln p_θ(xₜ | x<ₜ), donde N cuenta los tokens del lote (Jurafsky y Martin, §7.7, ecs. 7.54–7.55). La perplejidad (§7.7.1, ec. 7.57) es la exponencial de esa media (ec. 7.58), así que la base de la exponencial tiene que coincidir con la base del logaritmo. Con logaritmos naturales la pérdida está en nats y la perplejidad es e^L; con logaritmos base 2 la pérdida está en bits y la perplejidad es 2^L, el mismo valor. El [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) presentó los nats, los bits y la perplejidad.

</details>

**La apuesta, el mito y la pregunta de comprobación.**

<sub>Mira esta parte (en inglés): [7:54 Una apuesta: el castigo para palabras](https://youtu.be/ia7aFhn_20k?t=474) · [8:27 Mito: la pérdida cuenta respuestas equivocadas](https://youtu.be/ia7aFhn_20k?t=507) · [9:29 Tu turno](https://youtu.be/ia7aFhn_20k?t=569) · [9:51 La respuesta](https://youtu.be/ia7aFhn_20k?t=591)</sub>

> **En palabras sencillas.** Imagina las probabilidades como una pila de fichas repartida entre las cuatro palabras. Se revela la palabra verdadera y pagas −ln de la parte que estaba sobre ella. La cuenta es un pago, no un conteo de aciertos y errores.

| Paso | Cuenta | Resultado |
|---|---|---|
| Apuesta: parte en la palabra verdadera | 0.9 · 0.5 · 0.1 · 0.01, pagas −ln(parte) | **0.105 · 0.693 · 2.303 · 4.605** |
| Mito: acierta con 0.45 | −ln 0.45 | **0.799 nats** |
| Pregunta: dos términos | −ln 0.25 · −ln 0.50 | **1.386 · 0.693** |
| Pregunta: la pérdida | (1.386 + 0.693) / 2 | **1.040 nats** |
| Pregunta: la primera sube a 0.40 | −ln 0.40 = 0.916; (0.916 + 0.693) / 2 | **0.805 nats**, baja |

**Qué observar:** en la fila de la apuesta, una parte diez veces más chica cuesta una cantidad fija extra: de 0.1 a 0.01 la cuenta pasa de 2.303 a 4.605, que es más o menos ln 10 ≈ 2.30 más.

<!--fig new:ep07-bet-bills | Lo que paga la apuesta, a escala: 0.105, 0.693, 2.303 y 4.605 nats por partes de 0.9, 0.5, 0.1 y 0.01 en la palabra verdadera. La última barra es el caso del mito: la palabra verdadera es la primera opción, con 0.45, y aun así paga 0.799.-->

## Términos clave

| Término | Significado |
|---|---|
| Parámetros, θ | Las perillas del modelo: aquí W y β, millones en un modelo de lenguaje |
| Entrenamiento | Cambiar θ para que la pérdida sea chica |
| Inferencia | Correr el modelo con θ fijo |
| Etiqueta, y | La respuesta correcta de un ejemplo |
| Predicción, ŷ | Lo que da el modelo: ŷ = Wu + β |
| Pérdida, L(θ) | Un solo número, la media de N castigos (uno por término), que el entrenamiento empuja hacia abajo |
| Error cuadrático medio (ECM, en inglés MSE) | La pérdida para números: (1/N) Σ (yᵢ − ŷᵢ)² |
| Ajuste de mínimos cuadrados | Los W y β con el MSE más chico: aquí, la recta B |
| Objetivo one-hot, q | 1 para la palabra observada, 0 para todas las demás |
| Entropía cruzada, H(q, p) | −Σ q ln p; con una q one-hot, la sorpresa de la palabra observada |
| Sorpresa | −ln p de la palabra que de verdad llegó después, en nats (episodio 4) |
| Perplejidad | e elevado a la pérdida: la misma medida en otra unidad |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de ejercicios con fracciones exactas, grafica las rectas, las distancias y sus cuadrados, y comprueba cada valor con un `assert`. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | Las perillas ŷ = Wu + β y los tres datos | (1, 2), (2, 4), (3, 5) · N = 3 |
| 2 | `mse_by_hand` para las rectas A, B y C; la recta B comprobada con `np.polyfit` y con una cuadrícula de 150,801 combinaciones de perillas; las tres rectas con sus distancias y sus cuadrados (gráfica) | 1/3 ≈ 0.333 · 1/18 ≈ 0.056 · 1/12 ≈ 0.083 |
| 3 | La entropía cruzada escrita como cuatro términos; ln 0.30 = ln 3 − ln 10; la segunda palabra; la media; la perplejidad, comprobada como 1/√0.18; las probabilidades y las dos barras de castigo (gráfica) | 1.204 · 0.511 · 0.857 · 2.36 |
| 4 | Lo que paga la apuesta sobre la curva −ln p (gráfica); el mito; la pregunta de comprobación | 0.105 · 0.693 · 2.303 · 4.605 · 0.799 · 1.040 → 0.805 |
| 5 | Pruébalo tú: tus propios W y β, tu propia probabilidad para tapete y tres palabras que tú elijas, cada una con su autocomprobación | tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 07 - La pérdida, a mano/notebook.ipynb"
# PASS  es/Episodio 07 - La pérdida, a mano/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. Elige tus propios W y β para los tres puntos y calcula a mano el error cuadrático medio. ¿Puedes bajar de 1/18? Pon tus perillas y tu respuesta en `my_W`, `my_beta` y `my_mse` del notebook para comprobarla.
2. En el notebook, cambia la probabilidad de tapete (`my_p_mat`) y mira cómo cambia su sorpresa.
3. Calcula la pérdida para tres palabras que tú elijas, luego e elevado a esa pérdida, y compárala con la perplejidad (`my_probs`, `my_loss`, `my_perplexity`).

El error que debes evitar: leer la pérdida como un conteo de errores. Un modelo que acierta con 0.45 todavía paga.

## Pon a prueba lo aprendido

1. ¿Qué cambia el entrenamiento, y qué hace la inferencia con eso?
2. La recta A (W = 2, β = 0) predice 2, 4 y 6 para las etiquetas 2, 4 y 5. ¿Cuál es su error cuadrático medio, paso a paso?
3. La recta B falla todos los puntos y la recta A acierta dos exactamente. ¿Por qué la recta B tiene la pérdida más chica? ¿Hay otros W y β que le ganen?
4. El modelo le da a tapete 0.30, a piso 0.20, a sofá 0.15 y a otro 0.35, y la palabra observada es tapete. ¿Por qué sobrevive un solo término de la entropía cruzada, y cuál es?
5. Un lote tiene dos términos. El modelo le da a la palabra observada una probabilidad de 0.25 la primera vez y de 0.50 la segunda. ¿Cuál es la sorpresa de cada término, cuál es la pérdida, y subir la primera probabilidad a 0.40 la baja?
6. Verdadero o falso: la pérdida cuenta respuestas equivocadas.

<details><summary>Respuestas</summary>

1. El entrenamiento cambia los parámetros θ (las perillas, aquí W y β) para que la pérdida sea chica. La inferencia corre el modelo con θ fijo.
2. Errores 0, 0, −1; cuadrados 0, 0, 1; suma 1; divide entre N = 3: MSE = 1/3 ≈ 0.333.
3. Elevar al cuadrado hace caro el error grande. El único error de 1 de la recta A cuesta 1; los errores de 1/6, 1/3 y 1/6 de la recta B cuestan 1/36 + 4/36 + 1/36 = 1/6 en total, así que su MSE es 1/18 ≈ 0.056, seis veces más chico. No: la recta B es el ajuste de mínimos cuadrados, así que ningún otro par de W y β da un MSE más chico para estos tres puntos.
4. El objetivo q es one-hot: 1 para tapete y 0 para las demás, así que todos los otros términos se multiplican por cero. Lo que queda es −ln 0.30 = −(ln 3 − ln 10) ≈ −(1.099 − 2.303) = 1.204 nats, la sorpresa de tapete.
5. 1.386 y 0.693 nats; la pérdida es su media, 1.040 nats. Sí: −ln 0.40 = 0.916, así que la pérdida queda en (0.916 + 0.693) / 2 = 0.805 nats.
6. Falso. Un ajuste perfecto tiene error al cuadrado cero, y poner toda la probabilidad en la palabra observada da entropía cruzada cero, pero un modelo cuya primera opción, con 0.45, es la palabra observada todavía paga −ln 0.45 = 0.799 nats. La pérdida es un castigo que el entrenamiento empuja hacia abajo, no un conteo de errores.

</details>

## Errores comunes

Los tres tropiezos que más detecta el playground, cada uno con la idea correcta.

1. **"La recta A es mejor: acierta dos puntos exactamente."** Dos aciertos perfectos suenan mejor que tres fallas. Pero un error de 1 al cuadrado vale 1, más que los tres errores chiquitos de la recta B juntos. La pérdida de la recta A es 1/3; la de la recta B, 1/18. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=3)
2. **"Suma los errores y ya tienes la pérdida."** Los errores sin elevar de la recta B, −1/6 + 1/3 − 1/6, suman exactamente 0: los de arriba y los de abajo se cancelan. Por eso cada error se eleva al cuadrado primero. El 1/6 que obtienes después de elevar al cuadrado todavía hay que dividirlo entre N = 3. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=6)
3. **"Una probabilidad más grande en la palabra correcta sube la pérdida."** Un número más grande se siente como una pérdida más grande. Pero el costo es −ln p, que baja cuando p sube: pasar el primer término de 0.25 a 0.40 baja la pérdida de 1.040 a 0.805. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=4)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, ["Gradient descent, how neural networks learn"](https://www.3blue1brown.com/lessons/gradient-descent) (*Neural networks*, capítulo 2): el costo de un ejemplo, y luego el promedio sobre los ejemplos de entrenamiento.
- Google for Developers, ["Linear regression: Loss"](https://developers.google.com/machine-learning/crash-course/linear-regression/loss) (Machine Learning Crash Course): el error cuadrático medio en unas cuantas pantallas.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016): [capítulo 5](https://www.deeplearningbook.org/contents/ml.html), §5.5.1 (error cuadrático medio, ec. 5.66) y [capítulo 3](https://www.deeplearningbook.org/contents/prob.html), §3.13 (entropía cruzada).
- Jurafsky y Martin, [*Speech and Language Processing*](https://web.stanford.edu/~jurafsky/slp3/7.pdf), borrador de la 3.ª edición, capítulo 7: §7.6 (decodificación) y §7.7 (entrenar con la pérdida de entropía cruzada promedio, y la perplejidad en §7.7.1).

**El artículo**

- Bengio, Ducharme, Vincent y Jauvin, ["A Neural Probabilistic Language Model"](https://www.jmlr.org/papers/v3/bengio03a.html), *Journal of Machine Learning Research* 3 (2003): uno de los primeros modelos de lenguaje neuronales, entrenado con las probabilidades de la siguiente palabra.

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 7".

## Correcciones

- El video (en inglés) dice que las probabilidades de juguete después de "El gato se sentó en el" (tapete 0.30, piso 0.20, sofá 0.15, otro 0.35) vienen del "episode one", el episodio 1. En realidad son el modelo de juguete de cuatro palabras (modelo A) que presentó el episodio 4; el episodio 1 midió las probabilidades reales de GPT-2, que son otras. Ningún número de este episodio cambia. La [transcripción traducida](transcripcion/Episodio%2007%20-%20transcripcion.txt) lleva una nota.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 7: La pérdida, a mano [edición en español del episodio 7, *What Learning Means, Part 1: The Loss, by Hand*]. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/ia7aFhn_20k

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep07,
  author = {Espinoza, Mark D.},
  title  = {Episodio 7: La pérdida, a mano},
  note   = {Edición en español de "Episode 7: What Learning Means, Part 1: The Loss, by Hand"},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/ia7aFhn_20k}
}
```

</details>

---

**Anterior:** [Episodio 6, El gradiente y el paso, a mano](https://youtu.be/SQzDj2jtptc) · [página del episodio](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/)

**Siguiente:** [Episodio 8, Máxima verosimilitud](https://youtu.be/u1bSbpKfF6g) (por ahora solo en inglés) · [página del episodio, en inglés](../../Episode%2008%20-%20Maximum%20Likelihood/). ¿Por qué estas dos pérdidas, y no otras? Multiplica 0.30 por 0.60, saca un logaritmo y sale algo sorprendente.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
