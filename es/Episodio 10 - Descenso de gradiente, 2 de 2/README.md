# Episodio 10 · Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes

[![Ver en YouTube, en inglés](https://img.shields.io/badge/ver-YouTube%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/775cpR2pelw) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/10/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20traducida-lightgrey)](transcripcion/Episodio%2010%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/ADgzE4Fm898)

**Video en español:** próximamente. Mientras tanto, puedes ver la [versión en inglés](https://youtu.be/775cpR2pelw) · [Página del episodio en inglés](../../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/)

> **Un aviso sobre el inglés.** Por ahora el video y las diapositivas de este episodio solo existen en inglés. Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground ya están en español. Los números son exactamente los mismos que en el video: las pendientes 0, 0, 6 y las demás cifras de este episodio son un ejemplo de juguete con tres puntos, no salidas de un modelo real. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 17:47 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · **Matemáticas:** la pendiente de un promedio es el promedio de las pendientes, η en la suma actúa como N × η en la media, varianza ∝ 1/tamaño del lote · **Código:** NumPy y matplotlib, corre en cualquier lado

Toma los tres puntos y la recta A del episodio 7, y da un paso de descenso de gradiente con un tamaño de paso de 0.1. La pérdida baja de 1/3 a más o menos 0.133: un paso tranquilo. Ahora cambia una palabra en cómo se escribe la pérdida. En lugar de promediar las tres penalizaciones, súmalas. Los mismos puntos, la misma recta, el mismo tamaño de paso, y la pérdida se va a 1.2, luego a 5.95, luego a 31.7. Una palabra convirtió una caminata tranquila en una explosión. Ese es el primer acertijo de este episodio. El segundo: un modelo de lenguaje real aprende de miles de millones de palabras, y sin embargo nunca las mira todas antes de dar un paso. Toma un puñado pequeño, da un paso y toma otro, como una chef que prueba a cucharadas un guiso con trozos en lugar de comerse toda la olla. Este episodio resuelve los dos acertijos a mano: el gradiente punto por punto, la media y la suma lado a lado, por qué sumar hace el valle N veces más empinado, y luego los minilotes, donde un puñado al azar casi siempre se equivoca en una extracción, acierta en promedio y tiene un ruido que puedes medir con un lápiz.

> **Cómo enseña este episodio.** Este está hecho para un lápiz. Antes de cada resultado, el video hace una pregunta, muestra en pantalla todo lo que necesitas y se detiene unos segundos para que predigas la respuesta antes de que se revele. Dos comprobaciones más largas, una al final de cada parte, te piden pausar y resolver un problema completo. El notebook marca los mismos momentos con **Predice primero**.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, unos 20 minutos) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 10](https://kinvecta.github.io/how-llms-work/es/10/playground.html): tres escenas, *¿Media o suma?*, *Minilotes* y *El temblor*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/10/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 10: ¿Media o suma? · Minilotes · El temblor"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) (la tasa de aprendizaje y el valle κz²) y el [episodio 7](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) (la pérdida con tres puntos, y por qué es una media). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Los tiempos son los del video en inglés. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/10/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video en inglés (37 capítulos)</summary>

- [0:00](https://youtu.be/775cpR2pelw?t=0) Intro, y luego: un experimento. Haz tu apuesta
- [0:45](https://youtu.be/775cpR2pelw?t=45) Una palabra, y la pérdida explota
- [1:08](https://youtu.be/775cpR2pelw?t=68) Segundo acertijo: una chef probando un guiso
- [1:39](https://youtu.be/775cpR2pelw?t=99) Dos partes hoy
- [2:11](https://youtu.be/775cpR2pelw?t=131) Recordatorio: mientras más empinado el valle, más chico el paso seguro
- [2:46](https://youtu.be/775cpR2pelw?t=166) Primera parte: la pendiente de un promedio
- [3:20](https://youtu.be/775cpR2pelw?t=200) La pendiente de un punto, pieza por pieza
- [3:59](https://youtu.be/775cpR2pelw?t=239) El punto 3 a mano: 6 para W, 2 para β
- [4:32](https://youtu.be/775cpR2pelw?t=272) Tu turno: el punto 1
- [4:44](https://youtu.be/775cpR2pelw?t=284) Un gradiente por punto
- [5:06](https://youtu.be/775cpR2pelw?t=306) Media contra suma: la misma dirección, 3 veces más largo
- [5:37](https://youtu.be/775cpR2pelw?t=337) Un paso con la media: un paso tranquilo · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=1)
- [6:03](https://youtu.be/775cpR2pelw?t=363) Tu turno: el paso con la suma
- [6:23](https://youtu.be/775cpR2pelw?t=383) El paso con la suma a mano: volamos por encima del valle · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=2)
- [6:59](https://youtu.be/775cpR2pelw?t=419) Por qué explotó: un valle N veces más empinado · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=3)
- [7:36](https://youtu.be/775cpR2pelw?t=456) La regla: η en la suma = N × η en la media · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=4)
- [8:01](https://youtu.be/775cpR2pelw?t=481) Una maestra y el promedio del grupo
- [8:35](https://youtu.be/775cpR2pelw?t=515) En el código de verdad, y el error común · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=6)
- [8:58](https://youtu.be/775cpR2pelw?t=538) Pon a prueba lo aprendido 1: cuatro copias de un valle · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=5)
- [9:25](https://youtu.be/775cpR2pelw?t=565) Pon a prueba lo aprendido 1: la respuesta
- [9:59](https://youtu.be/775cpR2pelw?t=599) Segunda parte: miles de millones de términos
- [10:25](https://youtu.be/775cpR2pelw?t=625) Revolver, una cucharada, un paso: el minilote
- [10:54](https://youtu.be/775cpR2pelw?t=654) ¿Dirección equivocada? Pasos rápidos, inclinándose cuesta abajo
- [11:28](https://youtu.be/775cpR2pelw?t=688) Un minilote de uno, a mano
- [12:00](https://youtu.be/775cpR2pelw?t=720) 60 extracciones: el promedio se asienta en 2 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=1)
- [12:16](https://youtu.be/775cpR2pelw?t=736) Insesgado, y por qué la chef tiene que revolver
- [12:42](https://youtu.be/775cpR2pelw?t=762) El costo: la varianza, a mano · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=2)
- [13:15](https://youtu.be/775cpR2pelw?t=795) Tu turno: dos puntos por lote · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=3)
- [13:37](https://youtu.be/775cpR2pelw?t=817) Nueve pares: la mitad de la varianza
- [14:16](https://youtu.be/775cpR2pelw?t=856) La falla típica se encoge despacio · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=4)
- [14:39](https://youtu.be/775cpR2pelw?t=879) 100 veces el trabajo por 10 veces la precisión · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=5)
- [14:59](https://youtu.be/775cpR2pelw?t=899) Pon a prueba lo aprendido 2: otra vez tu turno · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=6)
- [15:21](https://youtu.be/775cpR2pelw?t=921) Pon a prueba lo aprendido 2: la respuesta
- [15:53](https://youtu.be/775cpR2pelw?t=953) Una sorpresa en el fondo: el temblor nunca se detiene · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#jiggle&m=2)
- [16:31](https://youtu.be/775cpR2pelw?t=991) Resumen
- [16:58](https://youtu.be/775cpR2pelw?t=1018) Inténtalo esta semana
- [17:24](https://youtu.be/775cpR2pelw?t=1044) Siguiente: dónde se atora el descenso de gradiente

</details>

<sub>Los tiempos siguen la lista de capítulos del video en inglés.</sub>

## Lo que vas a aprender

- Por qué la pendiente de un promedio es el promedio de las pendientes, y por eso el gradiente se puede encontrar un punto a la vez
- Cómo calcular a mano las pendientes de un punto: −2 × entrada × error para W, y −2 × error para β
- Por qué el gradiente de la suma apunta hacia el mismo lado que el de la media y es exactamente N veces más largo
- Por qué el mismo tamaño de paso, 0.1, es tranquilo con la media y explosivo con la suma, y cómo predecirlo antes de correr nada
- Por qué la media es lo usual, y el error común de copiar una tasa de aprendizaje sin revisar si es media o suma
- Qué es un minilote (en inglés, mini-batch), qué quiere decir estocástico, y por qué un puñado al azar es insesgado: casi siempre se equivoca en una extracción, pero acierta en promedio
- Cómo medir el ruido con la varianza, por qué baja como 1/tamaño del lote, y por qué la falla típica se encoge más despacio
- Por qué un paso con un minilote todavía se mueve en el fondo, y por qué la tasa de aprendizaje se baja con el tiempo

## Ideas clave

> **En palabras sencillas.** Una maestra puede planear la clase de mañana con el promedio del grupo en el examen de hoy o con el total de los puntos que todos fallaron. El total dice lo mismo, solo que N veces más fuerte, así que reaccionar a él como si fuera el promedio te hace pasarte. Y una chef prueba una cucharada, no toda la olla, y revuelve primero para que esa cucharada sea una muestra justa.

- La pérdida es el promedio de N penalizaciones, una por punto: su error, elevado al cuadrado. Si mueves W un poquito, cada penalización cambia según su propia pendiente, así que su promedio cambia según el promedio de esas pendientes. La pendiente de un promedio es el promedio de las pendientes.
- El error es la altura del punto menos la altura de la recta. Para un punto, la pendiente respecto a W es −2 × entrada × error, y respecto a β es −2 × error. Un punto que la recta ya toca tiene error 0, así que no jala nada.
- En la recta A los tres gradientes son (0, 0), (0, 0) y (6, 2). Su media es (2, 2/3); su suma es (6, 2). La misma dirección, exactamente 3 veces más largo: 3, porque hay tres puntos.
- Sumar en lugar de promediar multiplica cada pendiente por N. Eso hace el valle N veces más empinado, y se aplica la frase del episodio 9: mientras más empinado el valle, más chico el paso seguro. Con los tres puntos, el límite seguro es de más o menos 0.18 para la media y de más o menos 0.06 para la suma. Un tamaño de paso de 0.1 queda justo entre los dos.
- Dicho de otra forma: un tamaño de paso en la suma actúa como N veces ese tamaño de paso en la media. Así, 0.1 en la suma de 3 puntos actúa como 0.3 en la media, más allá del límite de 0.18.
- La media es lo usual porque el mismo tamaño de paso sigue funcionando cuando cambia la cantidad de datos. La pérdida de entropía cruzada de PyTorch promedia por defecto (`reduction='mean'`); no todo el código lo hace.
- En un modelo de lenguaje, N son miles de millones. En el artículo de revisión de Ruder, el descenso de gradiente por lotes "can be very slow and is intractable for datasets that do not fit in memory" (es decir, puede ser muy lento y es inmanejable con conjuntos de datos que no caben en la memoria), y el descenso de gradiente con minilotes "is typically the algorithm of choice" (es decir, suele ser el algoritmo preferido). Un minilote es un puñado pequeño y al azar; el lote completo son los N términos; estocástico solo quiere decir aleatorio.
- El gradiente de un minilote es insesgado. Saca al azar una de las pendientes para W, 0, 0, 6: nunca te sale el gradiente completo, 2, pero el promedio a la larga es exactamente 2. Necesita elecciones al azar: la chef tiene que revolver.
- El costo es el ruido. La varianza de una extracción es 8; con dos por lote es 4; con ocho es 1. La varianza baja como 1/tamaño del lote, pero la falla típica es su raíz cuadrada: más o menos 2.8, luego 2, luego 1. Goodfellow, Bengio y Courville: 100 veces más ejemplos reducen el error estándar solo 10 veces. Muchos pasos rápidos le ganan a unos cuantos perfectos.
- En la mejor recta, la recta B, el gradiente completo es 0, pero la pendiente de ningún punto por sí solo lo es. Un paso con un minilote todavía se mueve en el fondo, y el ruido "does not vanish even when we arrive at a minimum" (es decir, no desaparece ni siquiera cuando llegamos a un mínimo; Goodfellow et al.), así que la tasa de aprendizaje se baja con el tiempo.

## Resuelto a mano

**Los datos.** Los puntos (1, 2), (2, 4), (3, 5), así que N = 3. El modelo es ŷ = W·u + β. La recta A es W = 2, β = 0: sus errores son 0, 0, −1, y su pérdida es 1/3.

**Las pendientes de un punto en la recta A.** Error = la altura del punto − la altura de la recta.

<sub>Mira esta parte (en inglés): [3:20 La pendiente de un punto, pieza por pieza](https://youtu.be/775cpR2pelw?t=200) · [3:59 El punto 3 a mano: 6 para W, 2 para β](https://youtu.be/775cpR2pelw?t=239)</sub>

> **En palabras sencillas.** Piensa que cada punto jala la recta hacia él. El error dice qué tanto y hacia dónde falla la recta, y el jalón crece en proporción a él. Para la inclinación W, el mismo error jala más fuerte en un punto con una entrada más grande.

| Punto | La recta dice | El punto está en | Error | Pendiente de W: −2 × entrada × error | Pendiente de β: −2 × error |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | 2 | 2 | 0 | 0 | 0 |
| 2 | 4 | 4 | 0 | 0 | 0 |
| 3 | 6 | 5 | 5 − 6 = −1 | −2 × 3 × (−1) = **6** | −2 × (−1) = **2** |

**Qué observar:** en cada fila, la pendiente de W es la pendiente de β por la entrada del punto (6 = 3 × 2 para el punto 3), porque las dos salen del mismo error.

<details class="deeper"><summary>Para profundizar: cualquier cantidad de puntos</summary>

**Cualquier cantidad de puntos.** Con errores eᵢ = yᵢ − (W uᵢ + β) y la pérdida L = (1/N) Σᵢ eᵢ², las pendientes son ∂L/∂W = (1/N) Σᵢ (−2 uᵢ eᵢ) y ∂L/∂β = (1/N) Σᵢ (−2 eᵢ). Cada término es la pendiente de un punto de la tabla, y el 1/N hace la media. Lo mismo vale para cualquier pérdida que sume una penalización por ejemplo, como la entropía cruzada del [episodio 8](../Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/). Muchos textos escriben el error como ŷ − y; entonces los signos menos desaparecen de las pendientes y el gradiente es el mismo.

</details>

**Combínalas, de las dos formas.**

<sub>Mira esta parte (en inglés): [5:06 Media contra suma: la misma dirección, 3 veces más largo](https://youtu.be/775cpR2pelw?t=306)</sub>

| | W | β |
|---|:--:|:--:|
| Media | (0 + 0 + 6)/3 = **2** | (0 + 0 + 2)/3 = **2/3** |
| Suma | **6** | **2** |

<!--fig new:ep10-mean-sum-gradient | Los dos gradientes de la recta A como flechas, dibujadas a la misma escala en los dos ejes: están sobre una misma línea que pasa por el origen, y los puntos abiertos muestran que la suma mide exactamente tres veces lo que mide la media.-->

**Un paso con η = 0.1, de las dos formas.** Las dos veces, la puntuación se mantiene como el promedio de los errores al cuadrado.

<sub>Mira esta parte (en inglés): [5:37 Un paso con la media: un paso tranquilo](https://youtu.be/775cpR2pelw?t=337) · [6:23 El paso con la suma a mano: volamos por encima del valle](https://youtu.be/775cpR2pelw?t=383)</sub>

> **En palabras sencillas.** Los dos pasos usan el mismo tamaño de paso, 0.1, y salen de la recta A en la misma dirección. Pero el gradiente de la suma es tres veces más largo, así que su paso llega tres veces más lejos: un salto que pasa el fondo del valle, y la pérdida sube. El paso de la media es corto y cuidadoso, y la pérdida baja.

| | W nueva | β nueva | Errores | Pérdida |
|---|---|---|---|---|
| Media | 2 − 0.1 × 2 = 1.8 | 0 − 0.1 × 2/3 = −1/15 ≈ −0.07 | 4/15, 7/15, −1/3 | 2/15 ≈ **0.133**, abajo de 1/3 |
| Suma | 2 − 0.1 × 6 = 1.4 | 0 − 0.1 × 2 = −0.2 | 0.8, 1.4, 1 (la recta queda demasiado baja en todos lados) | 0.64 + 1.96 + 1 = 3.6; ÷ 3 = **1.2** |

**Qué observar:** lo único que cambia es el gradiente que entra.

Sigue dando pasos con la suma y la pérdida llega a 5.95, luego a 31.7.

<!--fig new:ep10-loss-steps | Tres pasos de tamaño 0.1 desde la recta A, los dos medidos como el error cuadrático medio y dibujados a la misma escala. Las barras de la media se quedan cerca del piso; las de la suma crecen con cada paso.-->

**Por qué.**

<sub>Mira esta parte (en inglés): [6:59 Por qué explotó: un valle N veces más empinado](https://youtu.be/775cpR2pelw?t=419) · [7:36 La regla: η en la suma = N × η en la media](https://youtu.be/775cpR2pelw?t=456)</sub>

> **En palabras sencillas.** Sumar N pendientes hace la ladera N veces más empinada, y en una ladera más empinada el mismo tamaño de paso se pasa antes. Así que el tamaño de paso seguro de la suma es N veces más chico, y un tamaño de paso tranquilo con la media puede ser demasiado grande con la suma. Es otra vez el total de la maestra: N veces más fuerte, así que ella tiene que reaccionar N veces más suave.

| | Límite seguro para η | η = 0.1 |
|---|:--:|---|
| Media | ≈ 0.18 | se asienta |
| Suma | ≈ 0.18 ÷ 3 ≈ 0.06 | explota: actúa como 0.3 en la media |

**Qué observar:** un límite seguro pertenece a la pérdida que escribiste, no solo a los puntos. Los mismos tres puntos dan dos límites distintos, uno por cada forma de combinar.

<!--fig new:ep10-safe-limits | Los tamaños de paso que se asientan y los que explotan con cada pérdida. El tamaño de paso 0.1 queda debajo del límite de la media, 0.18, y arriba del de la suma, 0.06; el 0.1 de la suma hace el trabajo de 0.3 en la media.-->

<details class="deeper"><summary>Para profundizar: de dónde salen 0.18 y 0.06</summary>

**De dónde salen los límites.** Con estos puntos, la pérdida media es exactamente un tazón, con matriz de curvatura C = (2/N) [[Σu², Σu], [Σu, N]] = (2/3) [[14, 6], [6, 3]], construida con las entradas u = 1, 2, 3. A lo largo de una dirección de curvatura c (un vector propio de C), un paso multiplica la distancia al fondo por 1 − ηc, así que los pasos repetidos se asientan exactamente cuando 0 < η < 2/c_max. Aquí c_max ≈ 11.09, lo que da 0.1803; el mismo cálculo con la suma da 0.0601. Es el 1/κ del [episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) con κ = c/2. "Seguro" quiere decir que se asienta, no que sea rápido: con 0.18, la dirección más empinada todavía cambia de lado y conserva el 99.7% de su distancia en cada paso.

</details>

**Pon a prueba lo aprendido 1.** La suma de cuatro copias de 3z² es 12z², así que κ = 12 y el límite seguro es 1/12 ≈ 0.083. Con η = 0.1: 2 × 0.1 × 12 = 2.4, y 1 − 2.4 = −1.4. Cada paso cae del otro lado, 1.4 veces más lejos.

<sub>Mira esta parte (en inglés): [8:58 Pon a prueba lo aprendido 1: cuatro copias de un valle](https://youtu.be/775cpR2pelw?t=538) · [9:25 Pon a prueba lo aprendido 1: la respuesta](https://youtu.be/775cpR2pelw?t=565)</sub>

**La varianza de un minilote de uno** (pendientes de W 0, 0, 6; gradiente completo 2).

<sub>Mira esta parte (en inglés): [12:42 El costo: la varianza, a mano](https://youtu.be/775cpR2pelw?t=762)</sub>

> **En palabras sencillas.** La varianza mide cuánto se tambalea una cucharada alrededor de la respuesta verdadera: toma la distancia de cada extracción a ella y elévala al cuadrado, para que las fallas hacia arriba y hacia abajo no se cancelen, y luego promedia. Su raíz cuadrada, la falla típica, es el tamaño del tambaleo que puedes imaginar.

| Extracción | Distancia a 2 | Al cuadrado |
|:--:|:--:|:--:|
| 0 | 2 | 4 |
| 0 | 2 | 4 |
| 6 | 4 | 16 |

4 + 4 + 16 = 24, y 24 ÷ 3 = **8**.

**Qué observar:** la única extracción que está lejos, 6, aporta 16 de los 24. Elevar al cuadrado hace que las fallas grandes pesen más.

**Dos por lote** (regresa el punto: 3 × 3 = 9 pares igual de probables).

<sub>Mira esta parte (en inglés): [13:15 Tu turno: dos puntos por lote](https://youtu.be/775cpR2pelw?t=795) · [13:37 Nueve pares: la mitad de la varianza](https://youtu.be/775cpR2pelw?t=817)</sub>

| Promedio del par | 0 | 3 | 6 |
|---|:--:|:--:|:--:|
| Número de pares | 4 | 4 | 1 |

La media sigue siendo 2. La varianza es (4 × 4 + 4 × 1 + 1 × 16)/9 = 36/9 = **4**: el doble de puntos, la mitad de la varianza.

**Qué observar:** un par promedia 6 solo cuando las dos elecciones son el punto 3: 1 par de 9, contra 1 extracción de 3 con un solo punto. La falla grande se volvió más rara.

**Tamaño del lote contra ruido.**

<sub>Mira esta parte (en inglés): [14:16 La falla típica se encoge despacio](https://youtu.be/775cpR2pelw?t=856) · [14:39 100 veces el trabajo por 10 veces la precisión](https://youtu.be/775cpR2pelw?t=879)</sub>

| Puntos por lote | 1 | 2 | 8 |
|---|:--:|:--:|:--:|
| Varianza | 8 | 4 | 1 |
| Falla típica (√varianza) | ≈ 2.8 | 2 | 1 |

**Qué observar:** ocho veces los puntos reducen la varianza ocho veces, de 8 a 1, pero la falla típica menos de tres veces, de más o menos 2.8 a 1.

<!--fig new:ep10-batch-noise | Todos los promedios posibles de un lote con las pendientes de W 0, 0, 6, regresando cada punto después de sacarlo. Cada fila promedia el gradiente completo, 2 (la línea punteada); con más puntos por lote, las barras se juntan más cerca de él.-->

<details class="deeper"><summary>Para profundizar: por qué 1/tamaño del lote, y regresar el punto</summary>

**Por qué 1/tamaño del lote.** Si un lote promedia m extracciones que no se influyen entre sí, la varianza del promedio del lote es la varianza de una extracción dividida entre m, y su falla típica es la falla de una extracción dividida entre √m. Una extracción tiene aquí varianza 8, lo que da 8, 4 y 1; Goodfellow, Bengio y Courville enuncian la misma regla para el error estándar (§8.1.3). Necesita elecciones independientes, que es lo que da regresar el punto. El entrenamiento real casi siempre revuelve y reparte los ejemplos sin regresarlos; entonces la varianza se multiplica por (N − m)/(N − 1), una corrección estándar de muestreo que el paso 17 del notebook comprueba exactamente. Con pares de tres puntos es 1/2, pero con N = 3 mil millones y m = 256 es 0.9999999, en la práctica 1.

</details>

**Pon a prueba lo aprendido 2.** Pendientes 0, 3, 9: el promedio es 4; las distancias son 4, 1, 5; los cuadrados 16, 1, 25 suman 42; 42 ÷ 3 = 14. Dos por lote reduce la varianza a la mitad, a 7, pero la falla típica solo baja de más o menos 3.7 a más o menos 2.6.

<sub>Mira esta parte (en inglés): [14:59 Pon a prueba lo aprendido 2: otra vez tu turno](https://youtu.be/775cpR2pelw?t=899) · [15:21 Pon a prueba lo aprendido 2: la respuesta](https://youtu.be/775cpR2pelw?t=921)</sub>

**La recta B** (W = 1.5, β = 2/3). Las pendientes de W por punto son 1/3, −4/3 y 1. Suman 0, pero ninguna es 0 por sí sola.

<sub>Mira esta parte (en inglés): [15:53 Una sorpresa en el fondo: el temblor nunca se detiene](https://youtu.be/775cpR2pelw?t=953)</sub>

<details class="deeper"><summary>Para profundizar: cuándo desaparecería el temblor</summary>

**Cuándo desaparecería el temblor.** En un mínimo suave de la pérdida media, las pendientes por ejemplo siempre suman 0: eso es lo que quiere decir "el gradiente completo es 0". Que cada una sea 0 depende del modelo. Si un modelo se ajustara exactamente a cada ejemplo, todos los errores serían 0, así que todas las pendientes por ejemplo serían 0 también, y los pasos con minilotes también se detendrían ahí; el [episodio 13](../../Episode%2013%20-%20Generalization/) (en inglés) dibuja una curva que pasa por los tres puntos. Goodfellow, Bengio y Courville (§8.3.1) escriben que el ruido "does not vanish even when we arrive at a minimum" (es decir, no desaparece ni siquiera cuando llegamos a un mínimo), que es lo que pasa en la recta B.

</details>

## Términos clave

| Término | Significado |
|---|---|
| Media | Otra palabra para promedio. La pérdida como media: el promedio de las N penalizaciones |
| Error | La altura del punto menos la altura de la recta. Negativo quiere decir que la recta queda demasiado alta |
| Tamaño de paso, η (eta) | La tasa de aprendizaje: qué tan lejos llega cada paso (episodio 9) |
| Lote completo | Los N términos de la pérdida, usados juntos para un paso |
| Minilote | Un puñado pequeño y al azar de los términos, usado para un paso |
| Descenso de gradiente estocástico | Descenso de gradiente donde cada paso usa un minilote al azar. Estocástico solo quiere decir aleatorio |
| Insesgado | Casi siempre se equivoca en una extracción, pero acierta en promedio |
| Varianza | La distancia promedio al cuadrado a la media. Al cuadrado, para que las fallas hacia arriba y hacia abajo no se cancelen |
| Falla típica | La raíz cuadrada de la varianza (la desviación estándar; para un promedio de extracciones, también se llama error estándar) |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de ejercicios con fracciones exactas, grafica el experimento, los límites seguros, las extracciones y el temblor en el fondo, y comprueba cada valor con un `assert`. Donde el video se detiene, el notebook dice **Predice primero**. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | El experimento: un paso con la media, y luego pasos con la suma (gráficas) | 1/3 → 0.133 · 1.2, 5.95, 31.7 |
| 2 | Las pendientes por punto comprobadas contra un empujoncito numérico; los tres gradientes; la media y la suma; los dos pasos a mano con fracciones exactas | (0, 0), (0, 0), (6, 2) · (2, 2/3) · (6, 2) · 4/15, 7/15, −1/3 · 0.8, 1.4, 1 |
| 3 | Por qué: lo empinado de la pérdida media, el límite seguro para la media y para la suma, un barrido de η a través de los dos límites (gráfica), la regla "η en la suma = N × η en la media" como caminatas idénticas, y los mismos límites con diez veces más datos | ≈ 0.18 · ≈ 0.06 · 0.1 → 0.3 |
| 4 | Pon a prueba lo aprendido 1: la suma de cuatro copias de 3z² | 12z² · 1/12 ≈ 0.083 · 2.4 · −1.4 |
| 5 | Minilotes: extracciones con semilla y su promedio corrido (gráfica); todos los minilotes posibles de uno, dos y ocho, con su varianza y su falla típica (gráficas); una nota sobre el muestreo sin regresar el punto; 100 veces los ejemplos | 2 · 8, 4, 1 · ≈ 2.8, 2, 1 · 100× → 10× |
| 6 | La recta B: pendientes que suman cero, y pasos con minilotes alrededor del fondo con una η fija contra una η que se encoge (gráficas) | 1/3, −4/3, 1 |
| 7 | Pon a prueba lo aprendido 2: pendientes 0, 3, 9 | 4 · 14 · 7 · ≈ 3.7 → ≈ 2.6 |
| 8 | Pruébalo tú: la media contra la suma con tu propia η, minilotes de uno, dos y ocho, y tres pendientes tuyas, cada una con su autocomprobación | tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 10 - Descenso de gradiente, 2 de 2/notebook.ipynb"
# PASS  es/Episodio 10 - Descenso de gradiente, 2 de 2/notebook.ipynb
```

## Inténtalo

Un lápiz y un cuarto de hora.

1. En el notebook, corre la recta A con la media y con la suma, y mira cómo una se asienta y la otra explota (`my_eta`, `my_guess_mean`, `my_guess_sum`).
2. Saca minilotes de uno, dos y ocho, y comprueba que el promedio se queda en 2 mientras la dispersión se encoge (`my_sizes`, `my_draws`).
3. Inventa tres pendientes tuyas y calcula la varianza a mano (`my_slopes`, `my_average`, `my_variance`).

El error que debes evitar: reusar una tasa de aprendizaje sin revisar si la pérdida es una media o una suma.

## Pon a prueba lo aprendido

1. ¿Por qué el gradiente de la pérdida se puede encontrar un punto a la vez?
2. En la recta A, el punto 3 tiene entrada 3 y error −1. ¿Cuáles son sus pendientes para W y para β? ¿Por qué las pendientes de los puntos 1 y 2 son las dos 0?
3. ¿Cómo se comparan el gradiente de la media y el gradiente de la suma, en dirección y en largo?
4. Con η = 0.1, ¿por qué el paso se asienta con la media y explota con la suma?
5. El valle del episodio 9 era f(z) = 3z², y un tamaño de paso de 0.1 se asentaba ahí. Para la suma de cuatro copias: ¿cuál es el valle nuevo, cuál es el nuevo límite seguro y qué pasa con 0.1?
6. Un minilote de uno saca de las pendientes 0, 0, 6 y nunca da el gradiente completo, 2. ¿En qué sentido acierta de todos modos?
7. Tres ejemplos tienen pendientes 0, 3 y 9. ¿Cuál es el gradiente completo? ¿Cuál es la varianza de un minilote de uno? Con dos por lote, ¿el paso es el doble de preciso?
8. En la recta B el gradiente completo es exactamente 0. ¿Por qué un paso con un minilote todavía se mueve, y qué calma el temblor?

<details><summary>Respuestas</summary>

1. Porque la pérdida es un promedio de penalizaciones, una por punto, y la pendiente de un promedio es el promedio de las pendientes. Encuentra las pendientes de cada punto y luego combínalas.
2. Para W: −2 × 3 × (−1) = 6. Para β: −2 × (−1) = 2. La recta A pasa exactamente por los puntos 1 y 2, así que sus errores son 0, y cualquier cosa por 0 es 0: un punto que la recta ya toca no jala.
3. La media es (2, 2/3) y la suma es (6, 2): la misma dirección, y la suma es exactamente N veces más larga. Aquí N = 3.
4. Sumar multiplica cada pendiente por N, lo que hace el valle N veces más empinado, así que el paso seguro es N veces más chico: más o menos 0.18 para la media, más o menos 0.06 para la suma. Un tamaño de paso de 0.1 queda entre los dos. Dicho de otra forma, 0.1 en la suma actúa como 0.3 en la media, más allá de 0.18.
5. Cuatro copias de 3z² suman 12z², así que κ = 12 y el límite seguro es 1/12 ≈ 0.083. Con 0.1: 2 × 0.1 × 12 = 2.4, y 1 − 2.4 = −1.4, que en tamaño es mayor que 1. Cada paso cae del otro lado, 1.4 veces más lejos: se dispara.
6. Es insesgado. Cada punto sale una tercera parte de las veces, así que el promedio a la larga es (0 + 0 + 6)/3 = 2, exactamente el gradiente completo: casi siempre se equivoca en una extracción, pero acierta en promedio. Necesita que las elecciones sean al azar.
7. El gradiente completo es (0 + 3 + 9)/3 = 4. Las distancias a 4 son 4, 1 y 5; al cuadrado, 16, 1 y 25; eso es 42, y 42 ÷ 3 = 14. Dos por lote reduce la varianza a la mitad, a 7, pero el paso no es el doble de preciso: la falla típica solo baja de más o menos 3.7 a más o menos 2.6.
8. Las pendientes de W por punto en la recta B son 1/3, −4/3 y 1. Suman 0, pero ninguna es 0 por sí sola, así que un puñado de puntos todavía da una pendiente que no es 0. Un paso es η × pendiente, así que la única forma de calmar el temblor es encoger η con el tiempo.

</details>

## Errores comunes

Tres tropiezos que el playground detecta más seguido, cada uno con la idea correcta.

1. **"La suma apunta hacia otro lado, así que el paso fue cuesta arriba."** La suma parece un gradiente nuevo. Pero apunta hacia el mismo lado que la media, solo que 3 veces más larga con 3 puntos, y un paso más largo se pasa del valle. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=3)
2. **"100 veces el trabajo compra 100 veces la precisión."** La falla típica solo baja con la raíz cuadrada: 100 veces los puntos compran 10 veces la precisión. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=5)
3. **"Empieza justo en el fondo y nada se mueve."** El gradiente completo es 0 ahí. Pero un paso con un minilote usa solo un punto, cuya pendiente no es 0, así que el caminante tiembla alrededor del fondo. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/10/playground.html#jiggle&m=2)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, [Backpropagation, intuitively](https://www.3blue1brown.com/lessons/backpropagation) (*Neural networks*; el video "What is backpropagation really doing?"), la sección sobre el descenso de gradiente estocástico.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), [capítulo 8](https://www.deeplearningbook.org/contents/optimization.html): §8.1.3 (algoritmos por lotes y por minilotes) y §8.3.1 (descenso de gradiente estocástico).
- Documentación de PyTorch, [`torch.nn.CrossEntropyLoss`](https://docs.pytorch.org/docs/2.15/generated/torch.nn.CrossEntropyLoss.html) (versión 2.15, la que fijan los notebooks): el valor por defecto es `reduction='mean'`.

**Los artículos**

- Ruder, ["An overview of gradient descent optimization algorithms"](https://arxiv.org/abs/1609.04747), arXiv:1609.04747 (2016), §2.1 (por lotes) y §2.3 (descenso de gradiente con minilotes).
- Bottou, Curtis y Nocedal, ["Optimization Methods for Large-Scale Machine Learning"](https://arxiv.org/abs/1606.04838), arXiv:1606.04838: una revisión de los métodos de gradiente estocástico.

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 10".

## Correcciones

- Numeración: el video (en inglés) dice que el momentum llegará en el episodio 11. Ahora tiene su propio episodio, el [episodio 12](../../Episode%2012%20-%20Momentum%2C%20by%20Hand/) (en inglés); el episodio 11 es donde se atora el descenso de gradiente. La [transcripción traducida](transcripcion/Episodio%2010%20-%20transcripcion.txt) lleva una nota.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 10: Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes [edición en español del episodio 10, *Gradient Descent, Part 2: Mean vs Sum, and Mini-batches*]. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/775cpR2pelw

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep10,
  author = {Espinoza, Mark D.},
  title  = {Episodio 10: Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes},
  note   = {Edición en español de "Episode 10: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches"},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/775cpR2pelw}
}
```

</details>

---

**Anterior:** [Episodio 9, Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano](https://youtu.be/9H0EDfR4wFo) (video en inglés) · [página del episodio](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/)

**Siguiente:** [Episodio 11, Dónde se atora el descenso de gradiente](https://youtu.be/eEh0VeqEbX4) (por ahora solo en inglés) · [página del episodio, en inglés](../../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/). Los puntos silla, con forma de papa frita, un tramo plano donde cada paso es diminuto y valles que no son el más profundo. El momentum, la pelota rodando que este video promete para el episodio 11, tiene su propio episodio: [Episodio 12, El momentum, a mano](../../Episode%2012%20-%20Momentum%2C%20by%20Hand/) (por ahora solo en inglés).

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
