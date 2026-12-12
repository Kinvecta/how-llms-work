# Episodio 2 · Vectores: cómo decide un modelo que dos palabras se parecen

[![Ver en YouTube](https://img.shields.io/badge/ver-YouTube%20en%20espa%C3%B1ol-red?logo=youtube&logoColor=white)](https://youtu.be/-x8oTuH07MQ) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook%20en%20ingl%C3%A9s-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle%20en%20ingl%C3%A9s-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/slides.pdf) [![Informe de investigación](https://img.shields.io/badge/informe%20de%20investigaci%C3%B3n-en%20ingl%C3%A9s-blue)](../../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/research-brief.md) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20en%20espa%C3%B1ol-lightgrey)](transcripcion/Episodio%2002%20-%20transcripcion.txt)

**Video en español:** [youtu.be/-x8oTuH07MQ](https://youtu.be/-x8oTuH07MQ) · [Versión en inglés de este episodio](https://youtu.be/onxRHQlY-TI) · [Página del episodio en inglés](../../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/)

> Esta es la versión en español (México) de la página del episodio. El video y la transcripción están en español. El notebook, las diapositivas y el informe de investigación están en inglés; los números son los mismos. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 14:55 · **Parte I:** Fundamentos · **Matemáticas:** tres fórmulas · **Código:** solo NumPy, corre en cualquier lado

Tres palabras: gato, tapete, cansado. ¿Cuáles dos se parecen más? Tú puedes contestarlo. Un modelo de lenguaje no lo puede buscar en ningún lado: tiene una lista de números para cada palabra y un cálculo que convierte dos listas en una sola puntuación. El episodio 2 hace ese cálculo a mano, dice exactamente qué mide y te muestra los dos lugares donde te engaña sin que te des cuenta.

> **Equivalencias con el notebook.** El notebook está en inglés y usa las palabras de juguete originales: *cat* = gato, *mat* = tapete, *tired* = cansado. Los números son exactamente los mismos.

## Antes de ver el video

> **Necesitas:** el [episodio 1](../Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/) (qué entrega un modelo en cada paso) y aritmética de la escuela: cuadrados y raíces cuadradas. ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Cada tiempo te lleva a ese momento del video en español. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground interactivo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html) (en inglés); el enlace abre esa misión.

- [0:00 Intro, y luego: gato, tapete, cansado](https://youtu.be/-x8oTuH07MQ?t=0)
- [0:47 Cuatro partes](https://youtu.be/-x8oTuH07MQ?t=47)
- [1:26 Un vector: una lista, un punto, una flecha](https://youtu.be/-x8oTuH07MQ?t=86)
- [2:20 Una advertencia honesta: los vectores reales son largos](https://youtu.be/-x8oTuH07MQ?t=140)
- [3:07 El producto punto, a mano](https://youtu.be/-x8oTuH07MQ?t=187) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=2)
- [3:55 Qué significa el número: largo × largo × cos φ](https://youtu.be/-x8oTuH07MQ?t=235) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=6)
- [4:38 Sombras al mediodía: la prueba del sol](https://youtu.be/-x8oTuH07MQ?t=278) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=3)
- [5:20 La norma](https://youtu.be/-x8oTuH07MQ?t=320) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=1)
- [5:55 Similitud coseno](https://youtu.be/-x8oTuH07MQ?t=355) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#words&m=1)
- [6:48 La prueba de escala](https://youtu.be/-x8oTuH07MQ?t=408) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#words&m=3)
- [7:50 Lo que dice el laboratorio](https://youtu.be/-x8oTuH07MQ?t=470)
- [8:39 Contextos parecidos, vectores parecidos (Harris, 1954)](https://youtu.be/-x8oTuH07MQ?t=519)
- [9:33 rey − hombre + mujer ≈ reina](https://youtu.be/-x8oTuH07MQ?t=573)
- [10:19 La letra chiquita](https://youtu.be/-x8oTuH07MQ?t=619)
- [11:06 Mito: palabras al azar, dimensiones rebeldes](https://youtu.be/-x8oTuH07MQ?t=666) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#bend&m=6)
- [12:08 Resumen](https://youtu.be/-x8oTuH07MQ?t=728)
- [12:53 Una pregunta, y la respuesta](https://youtu.be/-x8oTuH07MQ?t=773)
- [13:49 Prueba esta semana](https://youtu.be/-x8oTuH07MQ?t=829)
- [14:22 Siguiente: matrices como máquinas](https://youtu.be/-x8oTuH07MQ?t=862)

## Lo que vas a aprender

- Qué es un vector y qué cuenta su dimensión d: una lista, un punto, una flecha
- El producto punto, a · b = Σᵢ aᵢbᵢ, y su lectura geométrica a · b = ‖a‖ ‖b‖ cos φ
- La norma, ‖a‖ = √(a · a)
- La similitud coseno, cos φ = a · b / (‖a‖ ‖b‖), y la prueba de escala que muestra por qué dividimos
- De dónde salen los vectores aprendidos: la hipótesis distribucional (propuesta por Harris, 1954; con esta formulación en Turney y Pantel, 2010)
- rey − hombre + mujer ≈ reina (Mikolov, Yih y Zweig, 2013), y dos críticas a esa prueba
- Por qué el coseno puede leer dos palabras al azar como casi idénticas en GPT-2 (Ethayarajh, 2019; Timkey y van Schijndel, 2021)

## Ideas clave

- Un vector es una lista ordenada de números. La misma lista es un punto (dónde vive la palabra) y una flecha desde el origen (hacia dónde apunta).
- El producto punto multiplica las entradas que se corresponden y suma. Geométricamente es la sombra que una flecha proyecta sobre la otra, por el largo de esa flecha: positivo cuando se inclinan hacia el mismo lado, cero cuando son perpendiculares, negativo cuando se oponen.
- La norma es el largo de un vector, y el producto punto te la da gratis: ‖a‖ = √(a · a).
- La similitud coseno quita los largos al dividir y se queda solo con la dirección. Si triplicas un vector, sus productos punto se triplican, pero sus cosenos no se mueven. Por eso el coseno, y no el producto punto tal cual, se volvió la puntuación estándar de "qué tanto se parecen".
- Los contextos parecidos tienden a producir vectores parecidos. De ahí sale el resultado de la analogía, y es un patrón, no una ley.
- El coseno es una aproximación con fallas conocidas. En la última capa de GPT-2, unas cuantas dimensiones rebeldes lo dominan, y dos palabras al azar salen casi idénticas. Toma una puntuación alta como una pista, no como un veredicto.

## Resuelto a mano

**Los vectores de juguete.** gato = (1, 1, 0), tapete = (1, 0, 0), cansado = (0, 0, 1). Armados a mano para el episodio (ejes nombrados por el narrador: 1 = cosa concreta, 2 = ser vivo, 3 = sentimiento o estado). Son valores didácticos, no aprendidos.

| Paso | Cuenta | Resultado |
|---|---|---|
| gato · tapete | 1·1 + 1·0 + 0·0 | **1** |
| gato · cansado | 1·0 + 1·0 + 0·1 | **0** |
| Normas | ‖gato‖ = √(gato · gato) = √2; ‖tapete‖ = √1; ‖cansado‖ = √1 | **≈ 1.41, 1, 1** |
| Coseno, gato y tapete | 1 ÷ (√2 × 1) | **≈ 0.71**, así que φ = 45° |
| Coseno, gato y cansado | 0 ÷ (√2 × 1) | **0**, así que φ = 90° |
| Prueba de escala, gato′ = (3, 3, 0) | gato′ · tapete = 3·1 + 3·0 + 0·0 = 3; cos φ = 3 ÷ (3√2 × 1) | producto punto **3**, coseno todavía **≈ 0.71** |

**Todo en una tabla.**

| Palabra | Vector | ‖·‖ | · tapete | coseno con tapete |
|---|---|---|---|---|
| gato | (1, 1, 0) | √2 ≈ 1.41 | 1 | 0.71 (45°) |
| tapete | (1, 0, 0) | 1 | 1 | 1 |
| cansado | (0, 0, 1) | 1 | 0 | 0 (90°) |
| gato′ | (3, 3, 0) | 3√2 ≈ 4.24 | 3 | 0.71 (sin cambio) |

## Términos clave

| Término | Significado |
|---|---|
| Vector, a | Una lista ordenada de números; también un punto, o una flecha desde el origen |
| Dimensión, d | Cuántos números tiene el vector (3 aquí; 768 en BERT y GPT-2) |
| Componente (entrada), aᵢ | El i-ésimo número de la lista |
| Producto punto, a · b | Σᵢ aᵢbᵢ: multiplica las entradas que se corresponden y suma. Es igual a ‖a‖ ‖b‖ cos φ |
| Norma, ‖a‖ | El largo del vector, √(a · a) |
| Ángulo, φ | El ángulo entre dos vectores (θ se reserva para los parámetros del modelo) |
| Similitud coseno, cos φ | a · b / (‖a‖ ‖b‖): entre −1 y 1, no depende del largo |
| Proyección | Hasta dónde llega un vector a lo largo de otro; la "sombra" en la imagen del sol |
| Hipótesis distribucional | Las palabras que aparecen en contextos parecidos tienden a tener significados parecidos (formulación de Turney y Pantel de la idea que Harris propuso en 1954) |
| Desplazamiento vectorial (vector offset) | El método de la analogía: mujer − hombre + rey, y luego la palabra con el coseno más alto |
| Dimensiones rebeldes | Unas cuantas coordenadas tan grandes que dominan la similitud coseno (Timkey y van Schijndel, 2021) |

## Corre el notebook

El [notebook complementario](../../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) (en inglés) arma los vectores de juguete en NumPy y reproduce cada número del episodio, con un `assert` en cada uno. No necesita descargar ningún modelo y corre en unos segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Paso | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | Productos punto | cat · mat = 1, cat · tired = 0 (gato · tapete, gato · cansado) |
| 2 | Normas | ‖cat‖ = √2 ≈ 1.41, ‖mat‖ = ‖tired‖ = 1 |
| 3 | Cosenos y ángulos | 0.71 y 45°; 0 y 90° |
| 4 | La prueba de escala | cat′ · mat = 3; cos φ se queda en 0.71 |
| 5 | Pregunta de comprobación | la respuesta, calculada |
| 6 | Pruébalo tú | escribe tres vectores cualesquiera |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 02 - Numbers as Geometry Vectors/notebook.ipynb"
# PASS  Episode 02 - Numbers as Geometry Vectors/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. Haz en papel los tres productos punto del episodio, sin calculadora, y luego compáralos con el paso 1.
2. En el notebook, cambia un eje de gato (por ejemplo, cat = (1, 0, 0.5)). ¿Qué números se mueven y cuáles no? Las líneas `assert` revisan los números del video, así que después de un cambio algunas celdas se detienen con un `AssertionError`. Es lo esperado: corre las celdas una por una, y los valores impresos arriba del error son tus números nuevos.
3. Busca dos palabras que dirías que no tienen relación y dales vectores que aun así saquen un coseno alto. Es más fácil de lo que debería, y esa es la lección del mito del episodio.

## Pon a prueba lo aprendido

1. ¿Cuáles son las dos formas de leer la lista (1, 1, 0)?
2. ¿Qué te dice el signo de un producto punto?
3. ¿Por qué la similitud coseno ignora el largo de los vectores, y cuándo importaría el largo de todos modos?
4. ¿Qué par tiene el coseno más grande, gato–tapete o gato–cansado? Si gato se vuelve gato′ = (3, 3, 0), ¿qué cambia: el producto punto con tapete, o el coseno?
5. ¿En qué supuesto se apoya el método de rey − hombre + mujer?
6. ¿Por qué dos palabras al azar pueden tener un coseno casi perfecto en la última capa de GPT-2?

<details><summary>Respuestas</summary>

1. Como un punto (un paso sobre el eje 1, uno sobre el eje 2, ninguno sobre el eje 3) y como una flecha desde el origen hasta ese punto.
2. Positivo: los vectores se inclinan hacia el mismo lado. Cero: son perpendiculares. Negativo: apuntan en sentidos contrarios.
3. La fórmula divide entre ‖a‖ ‖b‖, así que escalar cualquiera de los dos vectores se cancela. El largo importa siempre que el producto punto tal cual sea la puntuación, como en la atención (episodio 22).
4. gato–tapete (0.71 contra 0). El producto punto con tapete cambia de 1 a 3; el coseno se queda en 0.71.
5. Que cada par de palabras que comparte una relación (de masculino a femenino, por ejemplo) está separado más o menos por el mismo vector de desplazamiento.
6. Un número pequeño de dimensiones rebeldes, muchas veces de 1 a 3 de 768, son tan grandes que dominan el coseno, así que palabras sin relación se ven casi idénticas (Timkey y van Schijndel, 2021).

</details>

## Errores comunes

Los tres errores que más detecta el playground, cada uno con la idea correcta.

1. **"Gato y cansado se sienten relacionados, así que su ángulo es de 0°."** Un ángulo de 0° necesita flechas que apunten hacia el mismo lado. gato = (1, 1, 0) y cansado = (0, 0, 1) no comparten ningún eje, así que gato · cansado = 0 y el ángulo es de 90°. [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#words&m=2)
2. **"Si el gato se alarga, se parece más a tapete."** Solo cambia el producto punto: con gato′ = (3, 3, 0) pasa de 1 a 3. El coseno conserva solo la dirección y se queda en alrededor de 0.71. [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#words&m=4)
3. **"Un coseno de 0.9996 significa que dos palabras quieren decir casi lo mismo."** Un coseno se acerca a 1 siempre que una coordenada enorme aplasta a las demás: x = (100, 1, −1) y y = (100, −1, 1) dan 9,998 ÷ 10,002. Una puntuación alta es una pista por revisar, no una prueba. [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#bend&m=6)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, ["Dot products and duality"](https://www.3blue1brown.com/lessons/dot-products), *Essence of linear algebra* (2016).
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): mira el vector de un token dentro de GPT-2 small.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), [capítulo 2](https://www.deeplearningbook.org/contents/linear_algebra.html) (álgebra lineal: vectores, normas, el producto punto).
- Jurafsky y Martin, [*Speech and Language Processing*, borrador de la 3.ª edición](https://web.stanford.edu/~jurafsky/slp3/): el capítulo sobre semántica vectorial y embeddings (similitud coseno).

**Los artículos**

- Harris, "Distributional Structure", *Word* 10 (1954), [doi:10.1080/00437956.1954.11659520](https://doi.org/10.1080/00437956.1954.11659520).
- Mikolov, Yih y Zweig, ["Linguistic Regularities in Continuous Space Word Representations"](https://aclanthology.org/N13-1090/), NAACL 2013.
- Ethayarajh, ["How Contextual are Contextualized Word Representations?"](https://arxiv.org/abs/1909.00512), arXiv:1909.00512.
- Timkey y van Schijndel, ["All Bark and No Bite: Rogue Dimensions in Transformer Language Models Obscure Representational Quality"](https://arxiv.org/abs/2109.04404), arXiv:2109.04404.

Todas las fuentes de este episodio están en el [informe de investigación](../../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/research-brief.md) (en inglés).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 2".

## Correcciones

- Numeración: el video dice que la atención llega en el "episodio 17". Ahora es el episodio 22, y el entrenamiento que, según el video, ocupa "los próximos diez episodios" ahora va del episodio 7 al 19. La [transcripción](transcripcion/Episodio%2002%20-%20transcripcion.txt) lleva notas.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 2: Vectores: cómo decide un modelo que dos palabras se parecen. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/-x8oTuH07MQ

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep02,
  author = {Espinoza, Mark D.},
  title  = {Episodio 2: Vectores: cómo decide un modelo que dos palabras se parecen},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/-x8oTuH07MQ}
}
```

</details>

---

**Anterior:** [Episodio 1, Qué es realmente un LLM](https://youtu.be/bCpj4ApGjfk) · [página del episodio](../Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/)

**Siguiente:** [Episodio 3, Matrices como máquinas](https://youtu.be/xzxNgb1iA9s) · [página del episodio](../Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/). Apila los vectores de palabras en una tabla, y la tabla se vuelve una máquina.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
