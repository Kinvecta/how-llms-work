# Episodio 6 · El gradiente y el paso, a mano

[![Ver en YouTube](https://img.shields.io/badge/ver-YouTube%20en%20espa%C3%B1ol-red?logo=youtube&logoColor=white)](https://youtu.be/SQzDj2jtptc) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/06/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20en%20espa%C3%B1ol-lightgrey)](transcripcion/Episodio%2006%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/QMFLrOGVr0o)

**Video en español:** [youtu.be/SQzDj2jtptc](https://youtu.be/SQzDj2jtptc) · [Versión en inglés de este episodio](https://youtu.be/5emurxC67Mw) · [Página del episodio en inglés](../../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/)

> **Un aviso sobre el inglés.** El video y la transcripción de este episodio están en español. Las diapositivas en PDF, por ahora, solo existen en inglés. Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground están en español. Las palabras de juguete se tradujeron (*mat* = tapete, *floor* = piso, *sofa* = sofá, *other* = otro), y los números son exactamente los mismos: las probabilidades de este episodio son un ejemplo de juguete, no salidas de un modelo real. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 13:31 · **Parte I:** Fundamentos · **Matemáticas:** ∂f/∂z₁, ∇f, ∇f · a = ‖∇f‖ cos φ y z − η∇f · **Código:** NumPy y matplotlib, corre en cualquier lado

Estás en un valle con forma de tazón, a una altura de 3. Das un paso, directo cuesta abajo, y caes a una altura de 19. La misma dirección, solo un paso más grande. El episodio 5 encontró una pendiente, −0.70 para la puntuación de tapete; un modelo real tiene millones de números. Este episodio, el segundo de dos sobre cálculo para el aprendizaje, junta todas sus pendientes en una sola flecha, el gradiente, da un paso en contra de ella y encuentra exactamente cuándo ese paso sale contraproducente. Cada paso se resuelve a mano: el gradiente del softmax de cuatro palabras, un gradiente y tres direcciones sobre un tazón, dos pasos, uno que baja a 1.36 y otro que sube a 19, y la curva 3 − 20η + 36η² deducida línea por línea. Y luego el mito: la bajada más empinada no le atina al fondo por 18.4°.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, con respuestas) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 6](https://kinvecta.github.io/how-llms-work/es/06/playground.html): tres escenas, *El gradiente*, *Direcciones* y *El paso*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/06/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 6: El gradiente · Direcciones · El paso"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 5](../Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/) (la pendiente, la regla de la potencia y la regla de la cadena) y el [episodio 2](../Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/) (el producto punto y el coseno). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Cada tiempo te lleva a ese momento del video en español. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/06/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video (23 capítulos)</summary>

- [0:00 Intro, y luego: un paso cuesta abajo, ¿y caes más arriba?](https://youtu.be/SQzDj2jtptc?t=0)
- [0:34 De una pendiente a millones](https://youtu.be/SQzDj2jtptc?t=34)
- [1:07 Tres partes](https://youtu.be/SQzDj2jtptc?t=67)
- [1:39 Derivadas parciales y el gradiente](https://youtu.be/SQzDj2jtptc?t=99)
- [2:00 Tu primer gradiente de verdad: las puntuaciones del softmax](https://youtu.be/SQzDj2jtptc?t=120)
- [2:40 Un tazón estirado](https://youtu.be/SQzDj2jtptc?t=160) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#gradient&m=3)
- [3:07 A mano: el gradiente en (1, 1)](https://youtu.be/SQzDj2jtptc?t=187) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#gradient&m=1)
- [3:43 A mano: pendientes en tres direcciones](https://youtu.be/SQzDj2jtptc?t=223) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#directions&m=1)
- [4:29 Por qué el gradiente apunta cuesta arriba](https://youtu.be/SQzDj2jtptc?t=269) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#directions&m=4)
- [5:14 El paso de gradiente](https://youtu.be/SQzDj2jtptc?t=314)
- [5:34 A mano: un paso pequeño (η = 0.1)](https://youtu.be/SQzDj2jtptc?t=334) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=1)
- [6:09 A mano: un paso ambicioso (η = 1)](https://youtu.be/SQzDj2jtptc?t=369) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=2)
- [6:34 La curvatura pone el límite](https://youtu.be/SQzDj2jtptc?t=394) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=3)
- [7:21 Cómo deducir 3 − 20η + 36η²](https://youtu.be/SQzDj2jtptc?t=441) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=6)
- [8:15 A mano: el límite 0.556 y el mejor paso 0.278](https://youtu.be/SQzDj2jtptc?t=495) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=4)
- [9:01 La excursionista en la neblina](https://youtu.be/SQzDj2jtptc?t=541)
- [9:32 Mito: ¿el gradiente apunta hacia el fondo?](https://youtu.be/SQzDj2jtptc?t=572) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#gradient&m=5)
- [10:21 Por qué no le atina: curvas de nivel estiradas](https://youtu.be/SQzDj2jtptc?t=621) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#gradient&m=4)
- [10:46 Resumen](https://youtu.be/SQzDj2jtptc?t=646)
- [11:22 Una pregunta](https://youtu.be/SQzDj2jtptc?t=682)
- [11:47 La respuesta](https://youtu.be/SQzDj2jtptc?t=707)
- [12:20 Inténtalo esta semana](https://youtu.be/SQzDj2jtptc?t=740)
- [12:56 Siguiente episodio: qué significa aprender](https://youtu.be/SQzDj2jtptc?t=776)

</details>

<sub>Los tiempos siguen la lista de capítulos del video en español.</sub>

## Lo que vas a aprender

- Qué es una derivada parcial, y cómo el gradiente junta todas en un solo vector
- Tu primer gradiente de verdad, a partir del softmax: −0.70, +0.20, +0.15, +0.35, que suman cero
- Cómo calcular un gradiente a mano: ∇f = (2, 4) en (1, 1) sobre el tazón z₁² + 2z₂², con longitud √20 ≈ 4.47
- Cómo probar direcciones a mano (2, 4 y 4.47), y por qué el gradiente apunta hacia la subida más empinada
- El paso de gradiente z − η∇f: por qué un paso pequeño baja a 1.36 y uno grande sube a 19
- Cómo deducir la altura a lo largo del paso, f(η) = 3 − 20η + 36η², y leer sus límites: 0.556, 0.278, 0.222
- Por qué "el gradiente apunta hacia el fondo" es un mito

## Ideas clave

> **En palabras sencillas.** Imagina que estás en una colina con niebla y quieres bajar, y que cada perilla que el modelo puede girar es una dirección en la que puedes caminar. Si te mueves en una sola dirección y las demás se quedan quietas, sientes una pendiente; el gradiente es la lista de todas esas pendientes, y apunta hacia la subida más empinada. Da el paso contrario, pero corto: una zancada larga te puede llevar más allá del fondo del valle y subirte por la ladera de enfrente.

<!--fig new:ep06-freeze-one-knob | Congela una perilla y el tazón se vuelve una curva común. Por (1, 1), si congelas z₂ queda z₁² + 2, con pendiente 2; si congelas z₁ queda 1 + 2z₂², con pendiente 4. Juntas forman ∇f = (2, 4).-->

- La derivada parcial ∂f/∂z₁ mide cómo cambia f cuando solo se mueve z₁, con todo lo demás congelado. El gradiente ∇f es el vector de todas las parciales.
- Para la sorpresa de tapete con el softmax, la parcial con respecto a cada puntuación es la probabilidad de esa palabra menos su objetivo: tapete −0.70, piso +0.20, sofá +0.15, otro +0.35. Suman cero.
- La pendiente en una dirección unitaria a es ∇f · a = ‖∇f‖ cos φ, máxima en φ = 0. Así que ∇f apunta hacia la subida más empinada y −∇f hacia la bajada más empinada (para una f suave, un gradiente distinto de cero y la distancia euclidiana ordinaria).
- Un paso de gradiente z ← z − η∇f baja f solo si η es lo bastante pequeña, pequeña comparada con la curvatura. Si es demasiado grande, el paso va cuesta arriba.
- A lo largo del paso desde (1, 1), la altura es 3 − 20η + 36η²: el 20 es ∇f · ∇f, el jalón cuesta abajo; el 36η² es el término de curvatura, y crece rápido.
- El gradiente es local: te dice hacia dónde es cuesta abajo desde aquí, no dónde está el fondo.

## Resuelto a mano

**El gradiente del softmax de cuatro palabras** (pendiente de la sorpresa de tapete con respecto a cada puntuación; las cuatro probabilidades son el modelo A, la distribución de juguete del episodio 4, no los números medidos de GPT-2 del episodio 1).

<sub>Mira esta parte: [2:00 Tu primer gradiente de verdad: las puntuaciones del softmax](https://youtu.be/SQzDj2jtptc?t=120)</sub>

> **En palabras sencillas.** El modelo no fija las probabilidades directamente. Fija una puntuación para cada palabra, y el softmax convierte las puntuaciones en probabilidades que suman 1. Entonces, para cada puntuación preguntamos: si la subes un poquito, ¿la sorpresa de tapete (qué tan sorprendido queda el modelo al ver tapete) sube o baja, y qué tan rápido?

| Palabra | Probabilidad | Objetivo | Pendiente |
|---|---|---|---|
| tapete | 0.30 | 1 | 0.30 − 1 = **−0.70** |
| piso | 0.20 | 0 | **+0.20** |
| sofá | 0.15 | 0 | **+0.15** |
| otro | 0.35 | 0 | **+0.35** |
| Suma | | | **0** |

**Qué observar:** las cuatro pendientes suman cero, y solo la de tapete es negativa. Subir la puntuación de tapete es el único empujón que baja su sorpresa.

<!--fig new:ep06-softmax-slopes | Cada pendiente es la probabilidad menos el objetivo. La de tapete es 0.30 − 1 = −0.70; las otras tres suman +0.20 + 0.15 + 0.35 = +0.70, así que las cuatro se cancelan hasta cero.-->

<details class="deeper"><summary>Para profundizar: cualquier vocabulario</summary>

**Cualquier vocabulario.** Escribe h para las puntuaciones, p = softmax(h), y q para el objetivo: 1 para la palabra observada k y 0 para todas las demás (la distribución objetivo del episodio 4). La sorpresa es S = −ln pₖ = −hₖ + ln Σⱼ exp(hⱼ). Su parcial con respecto a la puntuación hⱼ es pⱼ − qⱼ, así que el gradiente completo es p − q. La entrada de tapete es el −(1 − p) del episodio 5; cada una de las otras palabras recibe +pⱼ. Las pendientes siempre suman Σⱼ pⱼ − Σⱼ qⱼ = 1 − 1 = 0, ya sean 4 palabras o las 50,257 de GPT-2. Este patrón regresa en el episodio 17, como retropropagación (en inglés, *backpropagation*).

</details>

**El tazón f(z₁, z₂) = z₁² + 2z₂² en (1, 1).**

<sub>Mira esta parte: [3:07 A mano: el gradiente en (1, 1)](https://youtu.be/SQzDj2jtptc?t=187) · [3:43 A mano: pendientes en tres direcciones](https://youtu.be/SQzDj2jtptc?t=223)</sub>

> **En palabras sencillas.** Ahora un paisaje que sí puedes imaginar: un tazón estirado hasta volverse un óvalo, con el fondo en (0, 0). Parado en (1, 1), en la niebla, calculamos qué tan alto estamos, qué tan empinado es el suelo a lo largo de cada perilla y cuál es la dirección más empinada de todas.

| Paso | Cuenta | Resultado |
|---|---|---|
| Altura | 1² + 2 × 1² = 1 + 2 | **3** |
| Gradiente | ∂f/∂z₁ = 2z₁ = 2 · ∂f/∂z₂ = 4z₂ = 4 | **∇f = (2, 4)** |
| Qué tan empinado | √(2² + 4²) = √(4 + 16) = √20 | **≈ 4.47** |
| Dirección (1, 0) | 2 × 1 + 4 × 0 | **2** |
| Dirección (0, 1) | 2 × 0 + 4 × 1 | **4** |
| Dirección (2, 4)/√20 | (2 × 2 + 4 × 4) ÷ 4.47 = 20 ÷ 4.47 | **4.47**, más empinada que las dos |

**Qué observar:** la pendiente depende de hacia dónde mires. Mirar a lo largo del gradiente da la mayor, 4.47, la longitud del propio gradiente.

<!--fig new:ep06-directional-slopes | A la izquierda: desde (1, 1), ∇f es perpendicular a la curva de nivel. A la derecha: la pendiente en una dirección unitaria es la sombra de ∇f = (2, 4) sobre esa dirección: 2 a lo largo de (1, 0), 4 a lo largo de (0, 1) y la longitud completa, 4.47, a lo largo del propio gradiente.-->

<details class="deeper"><summary>Para profundizar: por qué ∇f · a</summary>

**Por qué ∇f · a.** Para una distancia pequeña t a lo largo de un vector unitario a, la regla del cambio pequeño del episodio 5 (Taylor de primer orden) da f(z + ta) ≈ f(z) + t ∇f · a. Así que la pendiente en esa dirección es D_a f = ∇f · a = ‖∇f‖ cos φ (Goodfellow, Bengio y Courville, ec. 4.4). Es máxima (4.47 aquí) en φ = 0 y mínima (−4.47) en φ = 180°. Hay tres condiciones: f debe ser suave en el punto; ∇f no debe ser cero, porque un punto plano, como un punto silla, no tiene una dirección de mayor pendiente de primer orden ([episodio 11](../Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/)); y "unitario" significa la longitud euclidiana de siempre.

</details>

**Dos pasos, y la curva detrás de ellos.**

<sub>Mira esta parte: [5:34 A mano: un paso pequeño (η = 0.1)](https://youtu.be/SQzDj2jtptc?t=334) · [6:09 A mano: un paso ambicioso (η = 1)](https://youtu.be/SQzDj2jtptc?t=369) · [7:21 Cómo deducir 3 − 20η + 36η²](https://youtu.be/SQzDj2jtptc?t=441) · [8:15 A mano: el límite 0.556 y el mejor paso 0.278](https://youtu.be/SQzDj2jtptc?t=495) · [9:32 Mito: ¿el gradiente apunta hacia el fondo?](https://youtu.be/SQzDj2jtptc?t=572) · [10:21 Por qué no le atina: curvas de nivel estiradas](https://youtu.be/SQzDj2jtptc?t=621)</sub>

> **En palabras sencillas.** Dar un paso significa caminar en contra del gradiente, y η fija qué tan lejos llegas. Desde la altura 3, un paso corto (η = 0.1) cae más abajo, en 1.36, mientras que uno largo (η = 1) pasa volando sobre el fondo del valle y cae más arriba, en la ladera de enfrente, a 19. Una sola fórmula da entonces la altura para todos los tamaños de paso a la vez, y una última comprobación muestra que la bajada más empinada no apunta al fondo.

| Paso | Cuenta | Resultado |
|---|---|---|
| η = 0.1 | (1, 1) − (0.2, 0.4) = (0.8, 0.6); 0.64 + 2 × 0.36 = 0.64 + 0.72 | **1.36** (baja) |
| η = 1 | (1, 1) − (2, 4) = (−1, −3); 1 + 2 × 9 = 1 + 18 | **19** (sube) |
| El punto después de η | (1 − 2η, 1 − 4η) | |
| Primer término | (1 − 2η)² = 1 − 4η + 4η² | |
| Segundo término, al doble | 2(1 − 4η)² = 2 − 16η + 32η² | |
| Suma | | **f(η) = 3 − 20η + 36η²** |
| Comprobación | η = 0.1: 3 − 2 + 0.36 · η = 1: 3 − 20 + 36 | **1.36** · **19** |
| De regreso a 3 | 36η² = 20η, así que η = 20/36 | **0.556** |
| Mejor paso | a la mitad: 20/72; 3 − 5.56 + 2.78 | η ≈ **0.278** → f ≈ **0.222** |
| El mito | −∇f = (−2, −4) contra (−1, −1): 6 ÷ (√20 × √2) = 6 ÷ 6.325 = 0.949 | ángulo ≈ **18.4°** |

**Qué observar:** una sola fórmula da los dos pasos, y puede quedar por debajo de 3 para unos tamaños de paso y no para otros.

<!--fig ep06:step-downhill | Desde (1, 1), η = 0.1 cae a una altura de 1.36 y η = 1, a 19. La curva f(η) = 3 − 20η + 36η² queda por debajo de 3 hasta η = 0.556 y es más baja en 0.278, y la bajada más empinada no le atina al fondo por 18.4°.-->

<details class="deeper"><summary>Para profundizar: el límite exacto del paso</summary>

**El límite exacto.** Escribe C para la matriz de curvatura de las segundas parciales (la matriz hessiana, que casi siempre se llama H, pero en esta serie H es la entropía); aquí tiene 2 y 4 en la diagonal. El desarrollo de segundo orden f(z − η∇f) ≈ f(z) − η ∇f · ∇f + ½η² ∇fᵀC∇f (Goodfellow, Bengio y Courville, ec. 4.9) es exacto para una cuadrática como este tazón. Así que, cuando ∇fᵀC∇f > 0, el paso aterriza más abajo exactamente cuando 0 < η < 2(∇f · ∇f) ÷ (∇fᵀC∇f). Aquí ∇fᵀC∇f = 2 × 2² + 4 × 4² = 72: el límite es 40/72 ≈ 0.556, y el mejor paso es la mitad, 20/72 ≈ 0.278 (ec. 4.10). Los pasos repetidos tienen un límite más estricto: el punto 2 de Inténtalo te deja encontrarlo, y el [episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) lo calcula.

</details>

## Términos clave

| Término | Significado |
|---|---|
| Derivada parcial, ∂f/∂z₁ | Cómo cambia f cuando solo se mueve z₁, con todo lo demás congelado |
| Gradiente, ∇f | El vector de todas las derivadas parciales; apunta hacia la subida más empinada |
| Derivada direccional, D_a f | La pendiente en una dirección unitaria a: ∇f · a = ‖∇f‖ cos φ |
| Curva de nivel | Una curva donde f tiene un solo valor; en este tazón, elipses alrededor de (0, 0) |
| Paso de gradiente | z ← z − η∇f |
| Tamaño del paso, η | Cuánto se mueve cada paso en contra del gradiente; el episodio 9 lo llama tasa de aprendizaje |
| Curvatura | Qué tan rápido cambia la propia pendiente; en f(η) = 3 − 20η + 36η² es el término 36η² el que hace que los pasos grandes vayan cuesta arriba |
| Descenso de gradiente | Dar pasos de gradiente una y otra vez |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de ejercicios, grafica el tazón y las curvas, y comprueba cada valor con un `assert`. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | El gradiente del softmax de cuatro palabras, comprobado moviendo cada puntuación; la altura, el gradiente y la longitud del tazón | −0.70, +0.20, +0.15, +0.35 · 3 · (2, 4) · √20 ≈ 4.47 |
| 2 | Tres direcciones a mano, cada una medida; la más empinada entre 3,600 direcciones unitarias | 2 · 4 · 4.47 |
| 3 | `gradient_step_by_hand` para η = 0.1 y η = 1; la curva 3 − 20η + 36η² desarrollada línea por línea y comprobada contra el tazón; los límites; f(η) con la zona de bajada (gráfica) | 1.36 · 19 · 0.556 · 0.278 → 0.222 |
| 4 | El ángulo del mito; las curvas de nivel del tazón con ∇f, −∇f, el camino al fondo y los dos puntos de llegada (gráfica); la pregunta de comprobación | 18.4° · la pregunta de comprobación (respuestas ocultas) |
| 5 | Pruébalo tú: η = 0.5 y 0.6, un ciclo de descenso de gradiente con tu propia η (gráfica) y la pendiente a lo largo de (1, 1)/√2 | tus predicciones y la pendiente, comprobadas |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 06 - El gradiente y el paso, a mano/notebook.ipynb"
# PASS  es/Episodio 06 - El gradiente y el paso, a mano/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. Desde (1, 1), prueba η = 0.5 y η = 0.6 con la fórmula 3 − 20η + 36η², y fíjate de qué lado de 3 cae cada una.
2. En el notebook, corre el descenso de gradiente con tu propio tamaño del paso y mira cómo se asienta, o cómo se dispara.
3. Encuentra a mano la pendiente en la dirección (1, 1)/√2. Pon tu respuesta en `my_slope` del notebook para comprobarla.

## Pon a prueba lo aprendido

1. La sorpresa de tapete con el softmax tiene pendientes −0.70, +0.20, +0.15 y +0.35 con respecto a las cuatro puntuaciones. ¿A cuánto suman, y por qué no puedes subir una sola probabilidad por sí sola?
2. En el tazón f = z₁² + 2z₂², ¿cuáles son la altura, el gradiente y la longitud del gradiente en (1, 1)?
3. En (1, 1), ¿cuál es la pendiente en las direcciones (1, 0), (0, 1) y (2, 4)/√20? ¿Por qué la última es la más empinada?
4. Desde (1, 1), un paso con η = 1 cae en (−1, −3). ¿Queda f más alta o más baja que donde empezó, y por qué?
5. El mismo tazón, en (2, 1). ¿Cuál es el gradiente, qué dirección unitaria baja f más rápido, y más o menos cuánto baja f por cada unidad de distancia en esa dirección?
6. Verdadero o falso: el gradiente negativo apunta hacia el fondo del tazón.

<details><summary>Respuestas</summary>

1. Cero. Con el softmax las probabilidades siempre suman 1, así que si tapete sube, las demás tienen que bajar. La perilla es la puntuación: subir la puntuación de tapete baja su sorpresa, mientras que subir la de cualquier otra palabra la sube.
2. Altura 1 + 2 = 3. Gradiente (2 × 1, 4 × 1) = (2, 4). Longitud √(4 + 16) = √20 ≈ 4.47.
3. 2, 4 y 20 ÷ 4.47 = 4.47. La pendiente en una dirección unitaria es ∇f · a = ‖∇f‖ cos φ, máxima cuando el ángulo φ con el gradiente es cero.
4. Más alta: 1 + 2 × 9 = 19, desde 3. A lo largo de esa línea f(η) = 3 − 20η + 36η², que queda por debajo de la altura inicial de 3 solo para 0 < η < 0.556. En η = 1 gana el término de curvatura.
5. ∇f = (4, 4). La bajada más rápida: (−1, −1)/√2. f baja a razón de unos ‖∇f‖ = √32 = 4√2 ≈ 5.66 por unidad de distancia.
6. Falso. En (1, 1), −∇f = (−2, −4) y la dirección hacia el fondo es (−1, −1); el ángulo entre las dos es de unos 18.4°. La bajada más empinada es perpendicular a la curva de nivel, y estas curvas son elipses estiradas.

</details>

## Errores comunes

Los tres errores que más detecta el playground, cada uno con la idea correcta.

1. **"El gradiente apunta a lo largo de la curva de nivel."** El gradiente es perpendicular a la curva de nivel. Caminar sobre ella no cambia f, así que la pendiente ahí es 0 y el ángulo con el gradiente es exactamente 90°. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#gradient&m=4)
2. **"Menos el gradiente apunta al fondo del tazón."** Apunta a lo más empinado hacia abajo desde donde estás. En (1, 1) es (−2, −4), mientras que el fondo está en la dirección (−1, −1): unos 18.4° de diferencia, porque el tazón está estirado. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#gradient&m=5)
3. **"Un paso en contra del gradiente siempre aterriza más abajo."** Solo si el paso es lo bastante pequeño. Desde la altura 3, η = 0.1 aterriza en 1.36; η = 1 aterriza en 19. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=3)

<details class="deeper"><summary>Para profundizar: cuándo −∇f sí apunta al fondo</summary>

**¿Cuándo apunta −∇f al fondo?** En este tazón, −∇f en (z₁, z₂) es (−2z₁, −4z₂), mientras que el fondo queda en la dirección (−z₁, −z₂). Solo coinciden en puntos especiales (prueba la [misión 6, *Apunta al fondo*](https://kinvecta.github.io/how-llms-work/es/06/playground.html#gradient&m=6)). En un tazón redondo, z₁² + z₂², −∇f = (−2z₁, −2z₂) siempre apunta al fondo. Así que la falla viene de la curvatura desigual, 2 a lo largo de z₁ y 4 a lo largo de z₂: −∇f es perpendicular a la curva de nivel, y en casi todos los lugares de un óvalo la curva de nivel no es perpendicular a la línea hacia su centro. El [episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) muestra qué le hace a los pasos repetidos un tazón muy estirado, y el [episodio 12](../Episodio%2012%20-%20El%20momentum%2C%20a%20mano/) agrega el momentum, o impulso, para ayudar.

</details>

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, ["Gradient descent, how neural networks learn"](https://www.3blue1brown.com/lessons/gradient-descent) (video y lección).

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), [capítulo 4](https://www.deeplearningbook.org/contents/numerical.html), §4.3 (optimización basada en el gradiente) y §4.3.1 (la curvatura, y por qué un paso de gradiente puede subir).
- OpenStax, [*Calculus Volume 3*](https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient), §4.6 (derivadas direccionales y el gradiente).

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 6".

## Correcciones

- Numeración: el video dice que la retropropagación es el "episodio 14". Ahora es el episodio 17, Redes profundas y retropropagación. La [transcripción](transcripcion/Episodio%2006%20-%20transcripcion.txt) lleva una nota.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 6: El gradiente y el paso, a mano. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/SQzDj2jtptc

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep06,
  author = {Espinoza, Mark D.},
  title  = {Episodio 6: El gradiente y el paso, a mano},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/SQzDj2jtptc}
}
```

</details>

---

**Anterior:** [Episodio 5, Derivadas y la regla de la cadena, a mano](https://youtu.be/_1gPsO11-Ek) · [página del episodio](../Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/)

**Siguiente:** [Episodio 7, La pérdida, a mano](https://youtu.be/ia7aFhn_20k) (video en inglés) · [página del episodio](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/). La sorpresa de tapete es un solo término; el entrenamiento promedia miles de ellos en un solo número, la pérdida.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
