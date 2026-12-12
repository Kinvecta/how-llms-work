# Episodio 3 · Matrices como máquinas

[![Ver en YouTube](https://img.shields.io/badge/ver-YouTube%20en%20espa%C3%B1ol-red?logo=youtube&logoColor=white)](https://youtu.be/xzxNgb1iA9s) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook%20en%20ingl%C3%A9s-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle%20en%20ingl%C3%A9s-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2003%20-%20Matrices%20as%20Machines/slides.pdf) [![Informe de investigación](https://img.shields.io/badge/informe%20de%20investigaci%C3%B3n-en%20ingl%C3%A9s-blue)](../../Episode%2003%20-%20Matrices%20as%20Machines/research-brief.md) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20en%20espa%C3%B1ol-lightgrey)](transcripcion/Episodio%2003%20-%20transcripcion.txt)

**Video en español:** [youtu.be/xzxNgb1iA9s](https://youtu.be/xzxNgb1iA9s) · [Versión en inglés de este episodio](https://youtu.be/RwVAxe58lqE) · [Página del episodio en inglés](../../Episode%2003%20-%20Matrices%20as%20Machines/)

> Esta es la versión en español (México) de la página del episodio. El video y la transcripción están en español. El notebook, las diapositivas y el informe de investigación están en inglés; los números son los mismos. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 18:21 · **Parte I:** Fundamentos · **Matemáticas:** una regla del producto, una fórmula de capa · **Código:** solo NumPy, corre en cualquier lado

Cuatro números, acomodados en un cuadro, mueven todos los puntos del plano a la vez. Las rectas siguen siendo rectas y el origen no se mueve. Ese cuadro es una matriz, y cada capa de cada transformer es una: entran números, salen números transformados, con una regla escrita como cuadrícula. El episodio 3 multiplica matrices a mano, entrada por entrada, presenta la regla de las formas, que dice cuándo existe siquiera un producto, escribe la línea de la que está hecha toda red neuronal y muestra por qué dos capas lineales sin nada en medio se colapsan en una sola.

> **Equivalencias con el notebook.** El notebook está en inglés y usa las palabras de juguete originales: *cat* = gato, *mat* = tapete, *tired* = cansado. Los números son exactamente los mismos.

## Antes de ver el video

> **Necesitas:** el [episodio 2](../Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/) (el producto punto: multiplicar las entradas que se corresponden y sumar). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Cada tiempo te lleva a ese momento del video en español. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground interactivo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html) (en inglés); el enlace abre esa misión.

- [0:00 Intro, y luego: cuatro números mueven cada punto](https://youtu.be/xzxNgb1iA9s?t=0)
- [0:35 Una matriz es una máquina](https://youtu.be/xzxNgb1iA9s?t=35)
- [1:02 Cuatro partes](https://youtu.be/xzxNgb1iA9s?t=62)
- [1:45 Las rectas siguen rectas: la imagen de las columnas](https://youtu.be/xzxNgb1iA9s?t=105) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=2)
- [2:23 Matriz × vector, de dos formas](https://youtu.be/xzxNgb1iA9s?t=143) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=1)
- [3:02 Lo que una matriz no puede hacer](https://youtu.be/xzxNgb1iA9s?t=182) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=3)
- [3:40 El producto de matrices y la regla de las formas](https://youtu.be/xzxNgb1iA9s?t=220)
- [4:18 A mano: las cuatro entradas de AB](https://youtu.be/xzxNgb1iA9s?t=258) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=1)
- [6:12 Tres comprobaciones de forma](https://youtu.be/xzxNgb1iA9s?t=372) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=3)
- [7:03 Composición, de derecha a izquierda](https://youtu.be/xzxNgb1iA9s?t=423) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=7)
- [7:39 La capa lineal: h = Wu + β](https://youtu.be/xzxNgb1iA9s?t=459) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=1)
- [8:19 W dobla la cuadrícula, β la mueve](https://youtu.be/xzxNgb1iA9s?t=499) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=4)
- [9:02 La consola de mezcla](https://youtu.be/xzxNgb1iA9s?t=542) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=3)
- [9:54 Laboratorio de matemáticas: aplica W, luego suma el sesgo](https://youtu.be/xzxNgb1iA9s?t=594)
- [11:16 Apila la oración en filas](https://youtu.be/xzxNgb1iA9s?t=676) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=6)
- [12:06 U Wᵀ, la fila uno a mano](https://youtu.be/xzxNgb1iA9s?t=726)
- [12:58 Toda la oración en un producto](https://youtu.be/xzxNgb1iA9s?t=778)
- [13:40 Dos capas, una matriz](https://youtu.be/xzxNgb1iA9s?t=820) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=5)
- [14:32 Mito: ¿más capas lineales, más poder?](https://youtu.be/xzxNgb1iA9s?t=872)
- [15:42 Resumen](https://youtu.be/xzxNgb1iA9s?t=942)
- [16:17 Una pregunta, y la respuesta](https://youtu.be/xzxNgb1iA9s?t=977)
- [17:12 Prueba esta semana](https://youtu.be/xzxNgb1iA9s?t=1032)
- [17:45 Siguiente: probabilidad, entropía, perplejidad](https://youtu.be/xzxNgb1iA9s?t=1065)

## Lo que vas a aprender

- Qué hace que una transformación sea lineal: las rectas siguen siendo rectas, el origen se queda fijo, y las columnas dicen dónde caen las flechas de la base
- Matriz × vector, de dos formas: escala las columnas y suma, o un producto punto por cada salida
- El producto (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ, resuelto a mano para las cuatro entradas de un resultado de 2×2
- La regla de las formas (m×k)(k×r) = m×r, y por qué AB ≠ BA
- La capa lineal h = Wu + β, por qué el sesgo (bias) la vuelve afín, y la imagen de la consola de mezcla
- Apilar tokens como filas: U Wᵀ + β, un solo producto para toda la oración
- Por qué una pila de capas lineales sigue siendo un solo mapa lineal (Goodfellow, Bengio y Courville, §6.1)

## Ideas clave

- Una matriz es una regla que mueve todos los vectores a la vez. Sus columnas son el lugar donde caen las flechas de la base, así que las columnas te lo dicen todo.
- Matriz × vector son las columnas escaladas por las coordenadas del vector y sumadas; dicho de otra forma, cada componente de la salida es un producto punto (la fila i de W · u).
- Un producto existe solo cuando los tamaños de adentro coinciden, y el resultado se queda con los tamaños de afuera. Cada entrada de AB es un producto punto: la fila i de A · la columna j de B.
- Multiplicar matrices es composición, de derecha a izquierda: ABu aplica B primero. El orden cambia el resultado.
- Un mapa lineal (o transformación lineal) puede cambiar la dimensión (entran 3 números, salen 2) pero nunca puede desplazar. El sesgo β se encarga de desplazar, y eso vuelve afín a la capa.
- Apila los vectores de los tokens como las filas de U y toda la oración pasa por la capa en un solo producto, U Wᵀ + β.
- Dos capas lineales una tras otra son una sola: W′(Wu + β) = (W′W)u + W′β. El poder de la profundidad viene de la no linealidad entre capas (episodio 16).

## Resuelto a mano

**El producto AB.** A = [[1, 0, 1], [0, 2, 0]] (2×3) y B = [[1, 0], [0, 1], [1, 1]] (3×2), así que AB es de 2×2.

| Entrada | Fila de A · columna de B | Suma |
|---|---|---|
| (1, 1) | 1·1 + 0·0 + 1·1 | **2** |
| (1, 2) | 1·0 + 0·1 + 1·1 | **1** |
| (2, 1) | 0·1 + 2·0 + 0·1 | **0** |
| (2, 2) | 0·0 + 2·1 + 0·1 | **2** |

AB = [[2, 1], [0, 2]]. Cuatro productos punto, cuatro entradas.

**La regla de las formas, tres comprobaciones.** (2×3)(3×2) da 2×2. (3×2)(2×3) da 3×3. (2×3)(2×3) no está definido, porque los tamaños de adentro son distintos.

**La capa de juguete.** W = [[1, 0, 0], [0, 2, 1]], β = (0, 1), con entradas del episodio 2 (valores didácticos armados a mano). Cada salida es una fila de W en producto punto con la entrada. Para gato: (1·1 + 0·1 + 0·0, 0·1 + 2·1 + 1·0) = (1, 2).

| Palabra | u | W u | W u + β |
|---|---|---|---|
| gato | (1, 1, 0) | (1, 2) | (1, 3) |
| tapete | (1, 0, 0) | (1, 0) | (1, 1) |
| cansado | (0, 0, 1) | (0, 1) | (0, 2) |

**En lote.** U Wᵀ, con Wᵀ = [[1, 0], [0, 2], [0, 1]], da la columna W u en un solo producto. La fila 1 a mano: gato · columna 1 = 1·1 + 1·0 + 0·0 = 1, y gato · columna 2 = 1·0 + 1·2 + 0·1 = 2, así que la fila 1 es (1, 2).

**Dos capas se colapsan.** Segunda capa W′ = [1, 1]: W′(W gato) = W′(1, 2) = 3. La matriz única W′W = [1, 2, 1] da [1, 2, 1] · (1, 1, 0) = 3, la misma respuesta.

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

El [notebook complementario](../../Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) (en inglés) arma las matrices de juguete en NumPy y reproduce cada número del episodio, con un `assert` en cada uno. No descarga ningún modelo; corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Paso | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | La imagen de las columnas: W u como columnas escaladas | igual que los productos punto fila por fila |
| 2 | Aplica W a cada palabra | cat (1, 2), mat (1, 0), tired (0, 1) |
| 3 | Suma el sesgo | (1, 3), (1, 1), (0, 2) |
| 4 | La forma en lote U Wᵀ | filas (1, 2), (1, 0), (0, 1); + β |
| 5 | La regla de las formas y una entrada a mano | AB es de 2×2; (AB)₁₂ = 1 |
| 6 | Dos capas lineales se colapsan | W′(W cat) = 3 = (W′W) · cat |
| 7 | Pregunta de comprobación | W es de 2×3; la salida en lote es de 10×2 |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 03 - Matrices as Machines/notebook.ipynb"
# PASS  Episode 03 - Matrices as Machines/notebook.ipynb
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

1. **"Una matriz puede mover el origen."** Wu con u = (0, 0) siempre es (0, 0): los dos pesos valen 0. Solo el sesgo β puede deslizar la imagen. [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=3)
2. **"Hacer D y luego S es lo mismo que hacer S y luego D."** El orden importa. Si D duplica el primer número y S intercambia los dos, con u = (3, 5) se obtiene SD u = (5, 6) pero DS u = (10, 3). [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=7)
3. **"3 números de entrada y 2 de salida, así que W es de 3×2."** La forma es filas × columnas, y las filas cuentan las salidas: W es de 2×3 (d_sal × d). [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=2)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, ["Linear transformations and matrices"](https://www.3blue1brown.com/lessons/linear-transformations) y ["Matrix multiplication as composition"](https://www.3blue1brown.com/lessons/matrix-multiplication), *Essence of linear algebra* (2016).
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): productos de matrices dentro de GPT-2 small.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), [capítulo 2](https://www.deeplearningbook.org/contents/linear_algebra.html) (álgebra lineal) y §6.1 del [capítulo 6](https://www.deeplearningbook.org/contents/mlp.html) (por qué las redes necesitan algo no lineal).
- MIT, notas de [Introduction to Machine Learning](https://introml.mit.edu/), "Transformers", §9.4 (la convención por filas).

Todas las fuentes de este episodio están en el [informe de investigación](../../Episode%2003%20-%20Matrices%20as%20Machines/research-brief.md) (en inglés).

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
