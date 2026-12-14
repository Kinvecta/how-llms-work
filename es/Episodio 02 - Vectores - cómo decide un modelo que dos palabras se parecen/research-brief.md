# Informe de investigación del episodio 2: Vectores: cómo decide un modelo que dos palabras se parecen

Los hechos detrás del episodio 2, con sus fuentes. Los vectores de juguete del video son valores didácticos armados a mano, no aprendidos; el [notebook complementario](notebook.ipynb) reproduce cada número a partir de ellos, con un `assert` en cada uno. Para la geometría, "Dot products and duality" de 3Blue1Brown [S14] es el mejor complemento (en inglés).

**Ejemplo de toda la serie:**

> "El gato se sentó en el tapete porque estaba cansado." (En inglés: "The cat sat on the mat because it was tired.")

El episodio 1 usó esta oración para las probabilidades del siguiente token. Aquí cada palabra recibe un vector de juguete, y comparamos "gato" con "tapete" y con "cansado". El episodio 3 apila estos vectores en una tabla.

## Objetivos de aprendizaje

1. Describir el vector de una palabra como una lista de números que se puede leer como un punto o como una flecha.
2. Calcular a mano un producto punto, una norma y una similitud coseno, y decir qué mide cada uno.
3. Explicar por qué la similitud coseno ignora el largo, y por qué "cerca en el espacio de vectores" es una tendencia, no una garantía de significado parecido.
4. Describir el resultado rey − hombre + mujer ≈ reina (king − man + woman ≈ queen), y nombrar dos razones por las que es imperfecto.

## Notación nueva

| Símbolo | Significado |
|---|---|
| a, b | Vectores: listas ordenadas de números |
| d | Dimensión: cuántos números tiene un vector |
| aᵢ, bᵢ | El i-ésimo componente de a o de b |
| Σ | Suma. Σᵢ aᵢbᵢ quiere decir "multiplica los componentes que se corresponden y suma" |
| a · b | Producto punto |
| ‖a‖ | Norma: el largo de a |
| φ | Ángulo entre dos vectores. Se usa φ porque θ está reservada para los parámetros del modelo (episodio 1) |
| cos φ | Similitud coseno |

x e y ya están en uso (x para los tokens en el episodio 1; y para las etiquetas en el episodio 7), así que este episodio los evita.

## Sección 1. Apertura: tres palabras

Gato, tapete, cansado. ¿Qué par se parece más? Un modelo no tiene una entrada de diccionario para "parecerse". Tiene una lista de números para cada palabra y un cálculo que convierte dos listas en una puntuación. El artículo de word2vec describe su meta como calcular "continuous vector representations of words from very large data sets" [S16] (es decir, representaciones vectoriales continuas de palabras a partir de conjuntos de datos muy grandes). Esos vectores son el tema de este episodio.

## Sección 2: Vectores como listas y flechas

Un vector es una lista ordenada de números. Se puede leer de dos maneras: como un punto en el espacio, o como una flecha desde el origen hasta ese punto. La dimensión d cuenta los números.

Los vectores de palabras de juguete tienen tres dimensiones, con valores elegidos a mano. Los vectores reales son mucho más largos: el artículo de word2vec probó dimensiones de 20 a 1,000 [S16], y los cuatro modelos contextuales de un estudio (BERT, RoBERTa, GPT-2, XLNet) usan cada uno representaciones de 768 dimensiones [S23]. Los vectores reales se aprenden de texto, no se escriben a mano [S16]. Cada imagen en 2-D o 3-D del episodio es una ayuda didáctica; no existe una imagen de 768 dimensiones.

## Sección 3: El producto punto y la norma

El producto punto multiplica los componentes que se corresponden y suma los resultados:

> a · b = Σᵢ aᵢbᵢ

La norma es el largo de un vector:

> ‖a‖ = √(a · a)

El producto punto también tiene una forma geométrica. Si φ es el ángulo entre a y b:

> a · b = ‖a‖ ‖b‖ cos φ [S19]

Dos lecturas. Primera, el producto punto mide hasta dónde llega un vector a lo largo de otro: proyecta uno sobre el otro y multiplica por el largo [S14]. Segunda, el signo dice la relación: positivo quiere decir más o menos la misma dirección, cero quiere decir perpendiculares, negativo quiere decir opuestos [S14, S19]. La descripción general de los transformers de IBM (una fuente secundaria: la página de un proveedor) dice lo mismo en el contexto de la atención: "If they're not aligned, their dot product will be small or negative" [S24] (es decir, si no están alineados, su producto punto será pequeño o negativo). El episodio 22 vuelve a esto.

**La imagen del sol (analogía de Kinvecta, original de esta serie).** Imagina las dos flechas afuera, al mediodía. La luz del sol llega en paralelo, así que cada punto cae derecho hacia abajo. Acuesta la primera flecha en el suelo; la sombra de la segunda flecha sobre ella es la proyección, y el largo de la sombra (con su signo) por el largo de la primera flecha es el producto punto. Una lámpara es una fuente puntual y alargaría la sombra con la distancia, así que la imagen honesta es el sol, no una lámpara.

## Sección 4: Similitud coseno

Si quitas los largos al dividir, obtienes la similitud coseno:

> cos φ = a · b / (‖a‖ ‖b‖)

El valor va de −1 (direcciones opuestas) a 1 (la misma dirección), y no depende de qué tan largos sean los vectores. Turney y Pantel notan que la forma más popular de medir la similitud de dos vectores de frecuencias es tomar su coseno [S18]. El artículo de word2vec encuentra las palabras más cercanas con la distancia coseno [S16].

## Sección 5: Laboratorio de matemáticas

Rasgos armados a mano, ilustrativos y no aprendidos: eje 1 = cosa concreta; eje 2 = ser vivo; eje 3 = sentimiento o estado.

- gato = (1, 1, 0)
- tapete = (1, 0, 0)
- cansado = (0, 0, 1)

**Paso 1, productos punto.** gato · tapete = 1·1 + 1·0 + 0·0 = 1. gato · cansado = 1·0 + 1·0 + 0·1 = 0.

**Paso 2, normas.** ‖gato‖ = √2 ≈ 1.41; ‖tapete‖ = 1; ‖cansado‖ = 1.

**Paso 3, cosenos.** gato y tapete: cos φ = 1 / (√2 × 1) ≈ 0.71, así que φ = 45°. gato y cansado: cos φ = 0, así que φ = 90°.

**Paso 4, la prueba de escala.** Sea gato′ = (3, 3, 0): la misma dirección que gato, tres veces más largo. gato′ · tapete = 3, así que el producto punto cambió. cos φ entre gato′ y tapete = 3 / (3√2 × 1) ≈ 0.71: el coseno no cambió.

**Conclusión.** gato y tapete comparten el primer eje, así que apuntan más o menos hacia el mismo lado. gato y cansado no comparten ningún eje. Los modelos reales aprenden sus dimensiones de texto [S16]; nadie las nombra de antemano.

## Sección 6: De la similitud a la analogía

Mikolov, Yih y Zweig reportan que "King − Man + Woman results in a vector very close to Queen" [S17] (es decir, rey − hombre + mujer da un vector muy cercano a reina). Para "hombre es a mujer como rey es a ___", el método calcula mujer − hombre + rey y devuelve la palabra cuyo vector tiene la mayor similitud coseno con ese resultado [S17]. El método supone que "all pairs of words sharing a particular relation are related by the same constant offset" [S17] (es decir, todos los pares de palabras que comparten una relación determinada están relacionados por el mismo desplazamiento constante).

Dos límites para presentar junto con él:

1. **La métrica.** Linzen (2016) sostiene que la prueba de desplazamiento basada en el coseno "conflates offset consistency with largely irrelevant neighborhood structure" [S20] (es decir, confunde la consistencia del desplazamiento con una estructura de vecindario en gran parte irrelevante).
2. **La fuerza de la afirmación.** Rogers, Drozd y Li (2017) argumentan en contra de las "linguistic regularities" (regularidades lingüísticas) como modelo de las relaciones en los espacios de vectores, y reportan que el método del desplazamiento "suffers from dependence on vector similarity" [S21] (es decir, sufre por depender de la similitud de los vectores). Incluso el modelo basado en RNN de 2013 contestó bien "almost 40%" (casi el 40%) de 8,000 preguntas sintácticas [S17].

## Sección 7: Mito: "vectores cercanos quieren decir significados parecidos"

**A favor.** La hipótesis distribucional, en las palabras de Turney y Pantel, es que "words that occur in similar contexts tend to have similar meanings" [S18, §2.2] (es decir, las palabras que aparecen en contextos parecidos tienden a tener significados parecidos). Ellos le atribuyen la idea a Harris (1954) [S73]. La oración es de ellos, no una cita de Harris. Los vecinos más cercanos de word2vec, encontrados con el coseno, siguen el mismo patrón [S16].

**En contra.** En las representaciones de los transformers, el coseno puede quedar dominado por unas cuantas coordenadas. Ethayarajh (2019) reporta que en la última capa de GPT-2, "two random words will on average have almost perfect cosine similarity" [S22] (es decir, dos palabras al azar tendrán en promedio una similitud coseno casi perfecta). Timkey y van Schijndel (2021) encuentran que "a small number of rogue dimensions, often just 1-3, dominate these measures" [S23] (es decir, un número pequeño de dimensiones rebeldes, muchas veces solo de 1 a 3, domina estas medidas), y con "estas medidas" se refieren a la similitud coseno y a la distancia euclidiana.

La similitud coseno es una vara de medir útil, pero en algunos modelos unas cuantas coordenadas grandes pueden torcerla. "Cerca" es una tendencia, no una garantía.

## Pregunta de comprobación

Con los vectores de juguete: ¿qué par tiene el coseno más grande, gato–tapete o gato–cansado? Si cambiamos gato por gato′ = (3, 3, 0), ¿qué cantidad cambia: el producto punto con tapete, o el coseno?

<details><summary>Respuesta</summary>

gato–tapete (0.71 contra 0). El producto punto con tapete pasa de 1 a 3. El coseno se queda en 0.71.

</details>

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S14 | 3Blue1Brown, "Dot products and duality," *Essence of linear algebra*, Chapter 9 (2016). https://3blue1brown.com/lessons/dot-products | Projection and sign of the dot product |
| S16 | Mikolov, Chen, Corrado and Dean, "Efficient Estimation of Word Representations in Vector Space," arXiv:1301.3781 (2013). https://arxiv.org/abs/1301.3781 | Learned word vectors; dimensions tested (20 to 1,000); cosine distance for nearest words |
| S17 | Mikolov, Yih and Zweig, "Linguistic Regularities in Continuous Space Word Representations," NAACL-HLT 2013, pp. 746–751. https://aclanthology.org/N13-1090.pdf | Vector-offset method; the King − Man + Woman result; constant-offset assumption; "almost 40%" syntactic accuracy |
| S18 | Turney and Pantel, "From Frequency to Meaning: Vector Space Models of Semantics," *Journal of Artificial Intelligence Research* 37 (2010), 141–188. https://doi.org/10.1613/jair.2934 | The distributional hypothesis, in Turney and Pantel's own wording (§2.2: "Words that occur in similar contexts tend to have similar meanings", crediting Harris, 1954 [S73]); cosine as the most popular similarity measure (§4.4) |
| S73 | Harris, "Distributional Structure," *WORD* 10(2–3), 146–162 (1954). https://doi.org/10.1080/00437956.1954.11659520 | The primary source of the distributional hypothesis. Named and credited, not quoted; the quoted sentence is Turney and Pantel's [S18] |
| S19 | Wyss-Gallifent, "Section 11.3: Dot Product," Math 241 lecture notes, University of Maryland. https://www.math.umd.edu/~immortal/MATH241/lecturenotes/ch11-3.pdf | Dot-product formulas; norm; zero when perpendicular |
| S20 | Linzen, "Issues in evaluating semantic spaces using word analogies," RepEval 2016, arXiv:1606.07736. https://arxiv.org/abs/1606.07736 | Limits of cosine-based analogy evaluation |
| S21 | Rogers, Drozd and Li, "The (too Many) Problems of Analogical Reasoning with Word Vectors," *SEM 2017, pp. 135–148. https://aclanthology.org/S17-1017/ | Critique of "linguistic regularities" |
| S22 | Ethayarajh, "How Contextual are Contextualized Word Representations?" EMNLP-IJCNLP 2019, arXiv:1909.00512. https://arxiv.org/abs/1909.00512 | Near-perfect cosine between random words in GPT-2's last layer |
| S23 | Timkey and van Schijndel, "All Bark and No Bite: Rogue Dimensions in Transformer Language Models Obscure Representational Quality," arXiv:2109.04404 (2021). https://arxiv.org/abs/2109.04404 | Rogue dimensions dominate cosine; 768-dimensional models |
| S24 | IBM, "What is a transformer model?". https://www.ibm.com/think/topics/transformer-model | Dot product as alignment. Secondary: a vendor overview, used for one illustrative quotation; the point itself rests on S14 and S19 |
| S54 | 3Blue1Brown, "Essence of linear algebra preview," Chapter 0 (2016). https://www.3blue1brown.com/lessons/eola-preview | Series name |

**Para seguir explorando:** la serie *Essence of linear algebra* de 3Blue1Brown [S54] para la geometría; el artículo de word2vec [S16] para ver cómo se aprenden los vectores de palabras reales.
