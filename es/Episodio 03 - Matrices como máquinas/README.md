# Episodio 3 · Matrices como máquinas

[![Ver en YouTube](https://img.shields.io/badge/ver-YouTube%20en%20espa%C3%B1ol-red?logo=youtube&logoColor=white)](https://youtu.be/xzxNgb1iA9s) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/03/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2003%20-%20Matrices%20as%20Machines/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20en%20espa%C3%B1ol-lightgrey)](transcripcion/Episodio%2003%20-%20transcripcion.txt)

**Video en español:** [youtu.be/xzxNgb1iA9s](https://youtu.be/xzxNgb1iA9s) · [Versión en inglés de este episodio](https://youtu.be/RwVAxe58lqE) · [Página del episodio en inglés](../../Episode%2003%20-%20Matrices%20as%20Machines/)

> **Un aviso sobre el inglés.** Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground están en español, igual que el video y la transcripción. Solo las diapositivas siguen en inglés (PDF). Las palabras de juguete se tradujeron (*cat* = gato, *mat* = tapete, *tired* = cansado), y los números son exactamente los mismos. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 18:21 · **Parte I:** Fundamentos · **Matemáticas:** una regla del producto, una fórmula de capa · **Código:** solo NumPy, corre en cualquier lado

Cuatro números, acomodados en un cuadro, mueven todos los puntos del plano a la vez. Las rectas siguen siendo rectas y el origen no se mueve. Ese cuadro es una matriz, y cada capa de cada transformer es una: entran números, salen números transformados, con una regla escrita como cuadrícula. El episodio 3 multiplica matrices a mano, entrada por entrada, presenta la regla de las formas, que dice cuándo existe siquiera un producto, escribe la línea de la que está hecha toda red neuronal y muestra por qué dos capas lineales sin nada en medio se colapsan en una sola.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, con respuestas) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 3](https://kinvecta.github.io/how-llms-work/es/03/playground.html): tres escenas, *La máquina de la cuadrícula*, *La capa* y *Productos y pilas*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/03/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 3: La máquina de la cuadrícula · La capa · Productos y pilas"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 2](../Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/) (el producto punto: multiplicar las entradas que se corresponden y sumar). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Cada tiempo te lleva a ese momento del video en español. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground interactivo](https://kinvecta.github.io/how-llms-work/es/03/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video (23 capítulos)</summary>

- [0:00 Intro, y luego: cuatro números mueven cada punto](https://youtu.be/xzxNgb1iA9s?t=0)
- [0:35 Una matriz es una máquina](https://youtu.be/xzxNgb1iA9s?t=35)
- [1:02 Cuatro partes](https://youtu.be/xzxNgb1iA9s?t=62)
- [1:45 Las rectas siguen rectas: la imagen de las columnas](https://youtu.be/xzxNgb1iA9s?t=105) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#grid&m=2)
- [2:23 Matriz × vector, de dos formas](https://youtu.be/xzxNgb1iA9s?t=143) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#grid&m=1)
- [3:02 Lo que una matriz no puede hacer](https://youtu.be/xzxNgb1iA9s?t=182) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#grid&m=3)
- [3:40 El producto de matrices y la regla de las formas](https://youtu.be/xzxNgb1iA9s?t=220)
- [4:18 A mano: las cuatro entradas de AB](https://youtu.be/xzxNgb1iA9s?t=258) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#product&m=1)
- [6:12 Tres comprobaciones de forma](https://youtu.be/xzxNgb1iA9s?t=372) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#product&m=3)
- [7:03 Composición, de derecha a izquierda](https://youtu.be/xzxNgb1iA9s?t=423) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#grid&m=7)
- [7:39 La capa lineal: h = Wu + β](https://youtu.be/xzxNgb1iA9s?t=459) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#layer&m=1)
- [8:19 W dobla la cuadrícula, β la mueve](https://youtu.be/xzxNgb1iA9s?t=499) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#layer&m=4)
- [9:02 La consola de mezcla](https://youtu.be/xzxNgb1iA9s?t=542) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#layer&m=3)
- [9:54 Laboratorio de matemáticas: aplica W, luego suma el sesgo](https://youtu.be/xzxNgb1iA9s?t=594)
- [11:16 Apila la oración en filas](https://youtu.be/xzxNgb1iA9s?t=676) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#layer&m=6)
- [12:06 U Wᵀ, la fila uno a mano](https://youtu.be/xzxNgb1iA9s?t=726)
- [12:58 Toda la oración en un producto](https://youtu.be/xzxNgb1iA9s?t=778)
- [13:40 Dos capas, una matriz](https://youtu.be/xzxNgb1iA9s?t=820) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#product&m=5)
- [14:32 Mito: ¿más capas lineales, más poder?](https://youtu.be/xzxNgb1iA9s?t=872)
- [15:42 Resumen](https://youtu.be/xzxNgb1iA9s?t=942)
- [16:17 Una pregunta, y la respuesta](https://youtu.be/xzxNgb1iA9s?t=977)
- [17:12 Prueba esta semana](https://youtu.be/xzxNgb1iA9s?t=1032)
- [17:45 Siguiente: probabilidad, entropía, perplejidad](https://youtu.be/xzxNgb1iA9s?t=1065)

</details>

<sub>Los tiempos siguen la lista de capítulos del video en español.</sub>

## Lo que vas a aprender

- Qué hace que una transformación sea lineal: las rectas siguen siendo rectas, el origen se queda fijo, y las columnas dicen dónde caen las flechas de la base
- Matriz × vector, de dos formas: escala las columnas y suma, o un producto punto por cada salida
- El producto (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ, resuelto a mano para las cuatro entradas de un resultado de 2×2
- La regla de las formas (m×k)(k×r) = m×r, y por qué AB ≠ BA
- La capa lineal h = Wu + β, por qué el sesgo (bias) la vuelve afín, y la imagen de la consola de mezcla
- Apilar tokens como filas: U Wᵀ + β, un solo producto para toda la oración
- Por qué una pila de capas lineales sigue siendo un solo mapa lineal (Goodfellow, Bengio y Courville, §6.1)

## Ideas clave

> **En palabras sencillas.** Piensa en una matriz como una consola de mezcla: los números entran por los canales de entrada, cada salida es una mezcla ponderada de ellos, y las perillas son la matriz. Dale una cuadrícula entera de puntos y la dobla de una sola vez. Una capa también tiene una perilla de ajuste en cada salida, el sesgo, que desliza el resultado una cantidad fija.

<!--fig new:ep03-column-picture | Las tres columnas de la W = [[1, 0, 0], [0, 2, 1]] de la capa de juguete, dibujadas en el plano de salida: c₁ = (1, 0), c₂ = (0, 2), c₃ = (0, 1); c₃ queda sobre c₂, así que las dos flechas se dibujan apenas separadas. Para gato = (1, 1, 0), W gato es una c₁ más una c₂ y nada de c₃: (1, 0) + (0, 2) = (1, 2).-->

- Una matriz es una regla que mueve todos los vectores a la vez. Sus columnas son el lugar donde caen las flechas de la base, así que las columnas te lo dicen todo.
- Matriz × vector son las columnas escaladas por las coordenadas del vector y sumadas; dicho de otra forma, cada componente de la salida es un producto punto (la fila i de W · u).
- Un producto existe solo cuando los tamaños de adentro coinciden, y el resultado se queda con los tamaños de afuera. Cada entrada de AB es un producto punto: la fila i de A · la columna j de B.
- Multiplicar matrices es composición, de derecha a izquierda: ABu aplica B primero. El orden cambia el resultado.
- Un mapa lineal (o transformación lineal) puede cambiar la dimensión (entran 3 números, salen 2) pero nunca puede desplazar. El sesgo β se encarga de desplazar, y eso vuelve afín a la capa.
- Apila los vectores de los tokens como las filas de U y toda la oración pasa por la capa en un solo producto, U Wᵀ + β.
- Dos capas lineales una tras otra son una sola: W′(Wu + β) = (W′W)u + W′β. El poder de la profundidad viene de la no linealidad entre capas (episodio 16).

## Resuelto a mano

**El producto AB.** A = [[1, 0, 1], [0, 2, 0]] (2×3) y B = [[1, 0], [0, 1], [1, 1]] (3×2), así que AB es de 2×2.

Mira esta parte: [4:18 A mano: las cuatro entradas de AB](https://youtu.be/xzxNgb1iA9s?t=258)

> **En palabras sencillas.** Para llenar una casilla de la respuesta, toma una fila de A y una columna de B, multiplícalas par por par y suma. La respuesta tiene una casilla por cada fila de A y cada columna de B, así que aquí 2 × 2 = 4 casillas, y cada una es su propio producto punto, el mismo movimiento del episodio 2.

| Entrada | Fila de A · columna de B | Suma |
|---|---|---|
| (1, 1) | 1·1 + 0·0 + 1·1 | **2** |
| (1, 2) | 1·0 + 0·1 + 1·1 | **1** |
| (2, 1) | 0·1 + 2·0 + 0·1 | **0** |
| (2, 2) | 0·0 + 2·1 + 0·1 | **2** |

AB = [[2, 1], [0, 2]]. Cuatro productos punto, cuatro entradas.

**Qué observar:** los ceros de A apagan filas de B. La fila 1 de A, (1, 0, 1), se salta la fila de en medio de B y suma las otras dos, (1, 0) + (1, 1) = (2, 1). La fila 2, (0, 2, 0), usa solo la fila de en medio, duplicada: 2 × (0, 1) = (0, 2).

<details class="deeper"><summary>Para profundizar: un producto, tres lecturas</summary>

**Un producto, tres lecturas.** Entrada por entrada es la definición, (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ (Goodfellow, Bengio y Courville, §2.2). También se lee por columnas: la columna j de AB es A aplicada a la columna j de B, así que la columna 1 es A(1, 0, 1) = (2, 0) y la columna 2 es A(0, 1, 1) = (1, 2). Y por filas: la fila i de AB es una mezcla de las filas de B, como en la nota de arriba. A diferencia de multiplicar números, no es conmutativa: AB y BA pueden diferir, y uno de los dos puede no existir (§2.2). El [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) vuelve a multiplicar una matriz por un vector en su recuadro del "límite exacto del paso", donde una matriz de curvatura actúa sobre el gradiente.

</details>

**La regla de las formas, tres comprobaciones.** (2×3)(3×2) da 2×2. (3×2)(2×3) da 3×3. (2×3)(2×3) no está definido, porque los tamaños de adentro son distintos.

Mira esta parte: [6:12 Tres comprobaciones de forma](https://youtu.be/xzxNgb1iA9s?t=372)

> **En palabras sencillas.** Piensa en enchufes y contactos. En un producto, la matriz de la derecha actúa primero y entrega tantos números como filas tiene; la matriz de la izquierda recibe tantos números como columnas tiene. Las dos máquinas solo se pueden encadenar cuando esas cantidades son iguales, y la máquina encadenada recibe lo que recibe la de la derecha y entrega lo que entrega la de la izquierda.

**La capa de juguete.** W = [[1, 0, 0], [0, 2, 1]], β = (0, 1), con entradas del episodio 2 (valores didácticos armados a mano). Cada salida es una fila de W en producto punto con la entrada. Para gato: (1·1 + 0·1 + 0·0, 0·1 + 2·1 + 1·0) = (1, 2).

Mira esta parte: [9:54 Laboratorio de matemáticas: aplica W, luego suma el sesgo](https://youtu.be/xzxNgb1iA9s?t=594)

> **En palabras sencillas.** Esta es la consola de mezcla: tres canales de entrada y dos buses de salida. Cada bus mezcla los canales con sus propios ajustes de perillas, que son una fila de W, y luego una perilla de ajuste le suma el sesgo. El video rotula los canales gato, tapete y cansado; en rigor, cada canal lleva uno de los tres números del vector de una palabra, y las palabras pasan una por una.

| Palabra | u | W u | W u + β |
|---|---|---|---|
| gato | (1, 1, 0) | (1, 2) | (1, 3) |
| tapete | (1, 0, 0) | (1, 0) | (1, 1) |
| cansado | (0, 0, 1) | (0, 1) | (0, 2) |

**Qué observar:** W decide dónde caen las tres palabras unas respecto a otras, y luego el sesgo sube a todas la misma cantidad, (0, 1).

<!--fig new:ep03-toy-shift | Dónde pone la capa de juguete las tres palabras. Los círculos huecos son W u: gato (1, 2), tapete (1, 0), cansado (0, 1). Los puntos sólidos son W u + β, cada uno subido por β = (0, 1): gato (1, 3), tapete (1, 1), cansado (0, 2).-->

<details class="deeper"><summary>Para profundizar: lineal contra afín</summary>

**Lineal contra afín.** Un mapa lineal tiene que mandar el origen al origen: es la prueba de que "el origen se queda fijo" (3Blue1Brown, "Linear transformations and matrices"). La capa manda la entrada cero a β = (0, 1), así que en rigor es afín, la palabra que usan Goodfellow, Bengio y Courville (§6.3). Un truco mete el desplazamiento en una sola matriz: pon β junto a W como una columna extra y agrega un 1 a la entrada, y el producto es Wu + β. Para gato, [[1, 0, 0, 0], [0, 2, 1, 1]] por (1, 1, 0, 1) da (1, 3), la respuesta de la tabla. La matriz más grande sigue siendo lineal: manda (0, 0, 0, 0) a (0, 0). El desplazamiento viaja en la entrada extra, que siempre vale 1.

</details>

**En lote.** U Wᵀ, con Wᵀ = [[1, 0], [0, 2], [0, 1]], da la columna W u en un solo producto. La fila 1 a mano: gato · columna 1 = 1·1 + 1·0 + 0·0 = 1, y gato · columna 2 = 1·0 + 1·2 + 0·1 = 2, así que la fila 1 es (1, 2).

Mira esta parte: [12:06 U Wᵀ, la fila uno a mano](https://youtu.be/xzxNgb1iA9s?t=726)

> **En palabras sencillas.** En lugar de pasar las palabras por la capa una por una, apílalas como las filas de una sola cuadrícula y manda toda la cuadrícula de una vez. Un producto hace juntos los productos punto de todas las filas, así que la fila i de la respuesta es W u para la palabra i, la columna W u de la tabla de arriba; suma β a cada fila para obtener la salida de la capa.

<!--fig new:ep03-batched-rows | Toda la oración en un producto. U abajo a la izquierda, Wᵀ arriba, y U Wᵀ donde las filas de U se cruzan con las columnas de Wᵀ. U tiene una palabra por fila; U Wᵀ tiene una fila de W u por palabra, (1, 2), (1, 0), (0, 1); al sumar β = (0, 1) a cada fila salen (1, 3), (1, 1), (0, 2). La fila 1, gato, está resaltada.-->

<details class="deeper"><summary>Para profundizar: ¿filas o columnas?</summary>

**¿Filas o columnas?** Esta serie escribe h = Wu + β con u como columna, así que W es de d_out × d. Al apilar las palabras como filas sale U Wᵀ + β, y la fila i de U Wᵀ es (W uᵢ)ᵀ por la definición de la transpuesta (Goodfellow, Bengio y Courville, ec. 2.3). Otras fuentes escriben distinto sin contradecirse. Goodfellow y sus coautores escriben z = Wᵀx + b (§6.3), así que su W es la W de esta serie transpuesta. Las notas de MIT 6.390 apilan los tokens como filas (§9.4.1) y usan las dos formas de llevar la cuenta: una columna por su Wᵀ (§9.3) y una fila por su W (§9.4.2). Su W, como la de Goodfellow, es la W de esta serie transpuesta; las dos dan el mismo mapa. Revisa qué convención usa un artículo antes de comparar formas.

</details>

**Dos capas se colapsan.** Segunda capa W′ = [1, 1]: W′(W gato) = W′(1, 2) = 3. La matriz única W′W = [1, 2, 1] da [1, 2, 1] · (1, 1, 0) = 3, la misma respuesta.

Mira esta parte: [13:40 Dos capas, una matriz](https://youtu.be/xzxNgb1iA9s?t=820)

> **En palabras sencillas.** Dos máquinas atornilladas juntas siguen siendo una sola máquina: multiplica primero sus perillas y una sola máquina hace todo el viaje. La pregunta 6 de "Pon a prueba lo aprendido" pregunta por qué.

<!--fig new:ep03-collapse-routes | Dos caminos de gato a 3. Arriba: W (2 × 3) lleva (1, 1, 0) a (1, 2), y luego W′ = [1, 1] (1 × 2) lleva eso a 3. Abajo: la matriz única W′W = [1, 2, 1] (1 × 3) va de gato a 3 en un solo paso.-->

<details class="deeper"><summary>Para profundizar: qué rompe el colapso</summary>

**Qué rompe el colapso.** Vale para cualquier número de capas que sean solo matrices y sesgos: la pila siempre es una matriz más un sesgo. Pon una no linealidad ψ entre dos capas, aplicada entrada por entrada, y en general ninguna matriz con un sesgo reproduce la pila: una capa oculta es un paso afín seguido de ψ (Goodfellow, Bengio y Courville, §6.3). Su argumento es que, si las capas fueran lineales, "the feedforward network as a whole would remain a linear function of its input" (es decir, la red de alimentación hacia adelante, en conjunto, seguiría siendo una función lineal de su entrada; §6.1). Las capas lineales sí hacen trabajo real, como cambiar la dimensión. Y no todo paso de un transformer es un producto de matrices: la atención aplica un softmax a cada fila de su matriz de puntuaciones (MIT 6.390, §9.4.1). El episodio 16 desarrolla ψ.

</details>

## Términos clave

| Término | Significado |
|---|---|
| Matriz | Una cuadrícula de números que se lee como una regla que mueve vectores; forma = filas × columnas |
| Transformación lineal | Las rectas siguen siendo rectas y el origen se queda fijo |
| Imagen de las columnas | La columna j de una matriz es el lugar donde cae la j-ésima flecha de la base |
| Producto de matrices, AB | (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ: la fila i de A · la columna j de B; solo está definido cuando las columnas de A = las filas de B |
| Regla de las formas | (m×k)(k×r) = m×r |
| Composición | ABu = A(Bu): la matriz de la derecha actúa primero |
| Capa lineal | h = Wu + β; u tiene d números, W es d_out × d, β y h tienen d_out números |
| Sesgo (bias), β | El vector que se suma a cada salida; desplaza, lo que un mapa lineal por sí solo no puede |
| Afín | Lineal más un desplazamiento; la palabra honesta para una capa con sesgo |
| Transpuesta, Aᵀ | Las filas se vuelven columnas: (Aᵀ)ᵢⱼ = Aⱼᵢ |
| Capa en lote | U Wᵀ + β, una fila por token; forma (n×d)(d×d_out) = n×d_out |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) arma las matrices de juguete en NumPy y reproduce cada número del episodio, con un `assert` en cada uno. No descarga ningún modelo; corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Paso | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | La imagen de las columnas: W u como columnas escaladas | igual que los productos punto fila por fila |
| 2 | Aplica W a cada palabra | gato (1, 2), tapete (1, 0), cansado (0, 1) |
| 3 | Suma el sesgo | (1, 3), (1, 1), (0, 2) |
| 4 | La forma en lote U Wᵀ | filas (1, 2), (1, 0), (0, 1); + β |
| 5 | La regla de las formas y una entrada a mano | AB es de 2×2; (AB)₁₂ = 1 |
| 6 | Dos capas lineales se colapsan | W′(W gato) = 3 = (W′W) · gato |
| 7 | Pregunta de comprobación | tu respuesta, comprobada |

En el código, las variables conservan sus nombres en inglés (por ejemplo, `cat` es el vector de gato).

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 03 - Matrices como máquinas/notebook.ipynb"
# PASS  es/Episodio 03 - Matrices como máquinas/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. Escribe una matriz de 2×3 y una de 3×2 que se te ocurran y multiplícalas en los dos órdenes. Revisa las formas antes que los números: un orden da 2×2, el otro 3×3.
2. En el notebook, cambia una perilla de W y fíjate qué salidas se mueven y cuáles no. Las líneas `assert` revisan los números del video, así que después de un cambio algunas celdas se detienen con un `AssertionError`. Es lo esperado: corre las celdas una por una, y los valores impresos arriba del error son tus números nuevos.
3. Arma tu propio colapso: escoge una W′, calcula W′W y comprueba con gato que la respuesta en dos pasos y la de un solo paso coinciden.

## Pon a prueba lo aprendido

1. ¿Qué te dicen las columnas de una matriz?
2. ¿Cuándo existe AB, y de qué forma es?
3. ¿Por qué ABu no es lo mismo que BAu?
4. Una capa recibe entradas de 3 números y devuelve salidas de 2 números. ¿De qué forma es W? Si apilas 10 vectores de tokens como filas, ¿de qué forma es la salida en lote?
5. ¿Qué hace β que W no puede hacer?
6. Dos capas lineales están una tras otra, sin ninguna no linealidad en medio. ¿Por qué una sola matriz hace el mismo trabajo?

<details><summary>Respuestas</summary>

1. Dónde caen las flechas de la base. La columna j es la imagen del j-ésimo vector de la base, así que la imagen de cada punto es una mezcla ponderada de las columnas.
2. Cuando el número de columnas de A es igual al número de filas de B (los tamaños de adentro coinciden). El resultado se queda con los tamaños de afuera: (m×k)(k×r) = m×r.
3. Un producto es composición, de derecha a izquierda: ABu aplica B primero, BAu aplica A primero. Distinto orden, distinto resultado, y uno de los dos puede ni siquiera estar definido.
4. W es de 2×3 (d_out × d). La salida en lote es de 10×2.
5. Desplazar. Un mapa lineal deja fijo el origen; β le suma el mismo vector a cada salida y mueve toda la imagen.
6. Sus matrices se multiplican en una sola: W′(Wu + β) = (W′W)u + W′β, por distributividad y asociatividad. La pila calcula el mismo mapa que una sola capa.

</details>

## Errores comunes

Los tres errores que más detecta el playground, cada uno con la idea correcta.

1. **"Una matriz puede mover el origen."** Wu con u = (0, 0) siempre es (0, 0): los dos pesos valen 0. Solo el sesgo β puede deslizar la imagen. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#grid&m=3)
2. **"Hacer D y luego S es lo mismo que hacer S y luego D."** El orden importa. Si D duplica el primer número y S intercambia los dos, con u = (3, 5) se obtiene SD u = (5, 6) pero DS u = (10, 3). [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#grid&m=7)
3. **"3 números de entrada y 2 de salida, así que W es de 3×2."** La forma es filas × columnas, y las filas cuentan las salidas: W es de 2×3 (d_out × d). [Pruébalo](https://kinvecta.github.io/how-llms-work/es/03/playground.html#layer&m=2)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, ["Linear transformations and matrices"](https://www.3blue1brown.com/lessons/linear-transformations) y ["Matrix multiplication as composition"](https://www.3blue1brown.com/lessons/matrix-multiplication), *Essence of linear algebra* (2016).
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): productos de matrices dentro de GPT-2 small.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), [capítulo 2](https://www.deeplearningbook.org/contents/linear_algebra.html) (álgebra lineal) y §6.1 del [capítulo 6](https://www.deeplearningbook.org/contents/mlp.html) (por qué las redes necesitan algo no lineal).
- MIT, notas de [Introduction to Machine Learning](https://introml.mit.edu/), "Transformers", §9.4 (la convención por filas).

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 3".

## Correcciones

- Numeración: el video dice que el doblez no lineal entre capas es el "episodio 11". Ahora es el episodio 16, La neurona artificial y las funciones de activación. La [transcripción](transcripcion/Episodio%2003%20-%20transcripcion.txt) lleva una nota.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 3: Matrices como máquinas. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/xzxNgb1iA9s

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep03,
  author = {Espinoza, Mark D.},
  title  = {Episodio 3: Matrices como máquinas},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/xzxNgb1iA9s}
}
```

</details>

---

**Anterior:** [Episodio 2, Vectores: cómo decide un modelo que dos palabras se parecen](https://youtu.be/-x8oTuH07MQ) · [página del episodio](../Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/)

**Siguiente:** [Episodio 4, Probabilidad, entropía y perplejidad, resueltas a mano](https://youtu.be/eG2uJ_21SJU) · [página del episodio](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/). La capa entrega números, el softmax los convierte en probabilidades, y medimos qué tan sorprendido está un modelo.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
