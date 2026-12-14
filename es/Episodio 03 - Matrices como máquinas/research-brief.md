# Episodio 3, informe de investigación: Matrices como máquinas

Los hechos detrás del episodio 3, con sus fuentes. Todos los pesos y los vectores de palabras son valores didácticos armados a mano, no aprendidos; el [notebook complementario](notebook.ipynb) reproduce cada número, con un `assert` en cada uno. Para la geometría, "Linear transformations and matrices" [S25] y "Matrix multiplication as composition" [S26], de 3Blue1Brown, son los mejores compañeros.

**Ejemplo que usamos en toda la serie:**

> "El gato se sentó en el tapete porque estaba cansado." (En inglés: "The cat sat on the mat because it was tired.")

El episodio 2 les dio a gato, tapete y cansado vectores de juguete: gato = (1, 1, 0), tapete = (1, 0, 0), cansado = (0, 0, 1). Este episodio los apila en una sola matriz, una palabra por fila.

## Objetivos de aprendizaje

1. Leer una matriz como una regla que mueve vectores, y decir qué significan sus columnas.
2. Multiplicar dos matrices a mano y comprobar la forma del resultado con la regla (m×k)(k×r) = m×r.
3. Escribir una capa lineal como h = Wu + β, y explicar por qué el sesgo la vuelve afín y no estrictamente lineal.
4. Explicar por qué dos capas lineales sin una no linealidad en medio no calculan más que una.

## Notación nueva en este episodio

| Símbolo | Significado |
|---|---|
| u | Vector de entrada de una capa lineal, con d componentes |
| W | Matriz de pesos de una capa lineal, de forma d_out × d |
| β | Vector de sesgo (bias), con d_out componentes (beta, porque b es el vector del episodio 2) |
| h | Vector de salida de una capa lineal, con d_out componentes |
| U | Entradas apiladas: un vector de entrada por fila, de forma n × d |
| n | Número de filas de U (la longitud de la secuencia en el ejemplo que seguimos) |
| A, B | Matrices genéricas en la definición del producto |
| m, k, r | Formas genéricas: A es de m×k, B es de k×r y AB es de m×r. k también es el índice de la suma |
| (AB)ᵢⱼ | Entrada de la fila i, columna j de AB |
| Aᵀ | Transpuesta: (Aᵀ)ᵢⱼ = Aⱼᵢ |

Se reutilizan: d (dimensión), Σ (suma), i y j (índices). Se evitan: x y y (tokens, etiquetas), p (probabilidad, episodio 4), H (entropía, episodio 4).

## 1. Apertura: cuatro números

Una cuadrícula con una flecha adentro. Multiplícala por una matriz de 2×2 y la cuadrícula se dobla y se estira, pero sigue siendo una cuadrícula: las rectas siguen siendo rectas, espaciadas de manera uniforme, y el origen nunca se mueve. Una cuadrícula de números se puede leer como una regla que mueve cada punto del espacio [S25].

## 2. Las matrices como transformaciones

La prueba informal de una transformación lineal: las rectas siguen siendo rectas y el origen se queda fijo [S25]. Una matriz describe una de esas transformaciones, y sus columnas dicen dónde caen los vectores de la base: la primera columna es adonde va el primer vector de la base, y la segunda columna, adonde va el segundo [S25].

La multiplicación de matriz por vector sale de esa imagen: multiplica cada coordenada del vector por la columna que le corresponde y suma los resultados [S25]. Cada componente de la salida también es un producto punto: la componente i de Wu es la fila i de W en producto punto con u [S27, ec. 2.5], con el producto punto del episodio 2 [S19].

Dos cosas que la imagen puede esconder. Una matriz que no es cuadrada cambia la dimensión: una matriz de 2×3 recibe tres números y devuelve dos. Y un mapa lineal deja fijo el origen [S25], así que no puede desplazar un vector. Desplazar es trabajo del sesgo.

## 3. El producto de matrices y su regla de las formas

Para A con m filas y k columnas, y B con k filas y r columnas:

> (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ

El producto está definido solo cuando los tamaños de adentro coinciden, y el resultado se queda con los tamaños de afuera: (m×k)(k×r) da m×r [S27, §2.2]. Tres comprobaciones: (2×3)(3×2) da 2×2; (3×2)(2×3) da 3×3; (2×3)(2×3) no está definido. La multiplicación de matrices es distributiva y asociativa, y no es conmutativa: AB y BA pueden diferir [S27, §2.2, ecs. 2.6–2.7].

**Resuelto a mano (el episodio hace las cuatro entradas).** A = [[1, 0, 1], [0, 2, 0]] (2×3) y B = [[1, 0], [0, 1], [1, 1]] (3×2), así que AB es de 2×2.

| Entrada | Fila de A · columna de B | Productos | Suma |
|---|---|---|---|
| (1, 1) | (1, 0, 1) · (1, 0, 1) | 1·1, 0·0, 1·1 | 1 + 0 + 1 = **2** |
| (1, 2) | (1, 0, 1) · (0, 1, 1) | 1·0, 0·1, 1·1 | 0 + 0 + 1 = **1** |
| (2, 1) | (0, 2, 0) · (1, 0, 1) | 0·1, 2·0, 0·1 | 0 + 0 + 0 = **0** |
| (2, 2) | (0, 2, 0) · (0, 1, 1) | 0·0, 2·1, 0·1 | 0 + 2 + 0 = **2** |

Entonces AB = [[2, 1], [0, 2]]. Cuatro productos punto, cuatro entradas.

**Composición.** Multiplicar dos matrices aplica una transformación después de otra, y la matriz de la derecha actúa primero: ABu = A(Bu) [S26]. Una rotación y luego un estiramiento, y el estiramiento y luego la rotación, dan imágenes distintas: el orden cambia el resultado [S26].

## 4. La capa lineal y su sesgo

> h = Wu + β

u tiene d componentes, W tiene forma d_out × d, y β y h tienen d_out componentes. Goodfellow, Bengio y Courville escriben la misma forma como z = W⊤x + b y la llaman transformación afín [S28, §6.3]. Fíjate en la transpuesta: su W es la W de esta serie transpuesta, así que con la W tal como se define aquí no hace falta transponer. Los símbolos también son distintos porque x y b están reservados en esta serie.

"Capa lineal" es el nombre común, y el libro llama "linear unit" (unidad lineal) a un mapa afín sin no linealidad [S28, §6.2.2.1]. En rigor, un mapa lineal deja fijo el origen [S25]; cuando β no es cero, el origen se mueve, así que el mapa es afín. W dobla la cuadrícula; β la mueve. Una capa oculta aplica después una no linealidad fija ψ, entrada por entrada, tras el paso afín [S28, §6.3]; el episodio 16 trata ψ.

**La consola de mezcla (analogía de Kinvecta, original de esta serie).** Tres canales de entrada (gato, tapete, cansado) alimentan dos buses de salida mediante una cuadrícula de 2×3 perillas: cada salida es una suma ponderada de las entradas, y la cuadrícula de perillas es W. Una perilla de ajuste en cada bus suma una cantidad fija: ese ajuste es el sesgo. Huecos que declaramos: una consola real no tiene esa perilla, y aquí las perillas se ponen a mano, mientras que un modelo las aprende (episodio 9).

## 5. Laboratorio de matemáticas

Todos los pesos se eligieron a mano y son ilustrativos, no aprendidos.

**Preparación.** W = [[1, 0, 0], [0, 2, 1]] (2×3) y β = (0, 1).

**Paso 1, apila las palabras.** U tiene las filas gato, tapete y cansado: U = [[1, 1, 0], [1, 0, 0], [0, 0, 1]] (3×3).

**Paso 2, aplica W a cada fila.** Cada componente de la salida es una fila de W en producto punto con la entrada. gato: (1·1 + 0·1 + 0·0, 0·1 + 2·1 + 1·0) = (1, 2); tapete: (1, 0); cansado: (0, 1).

**Paso 3, suma β = (0, 1).** Las salidas son (1, 3), (1, 1) y (0, 2).

**Paso 4, la forma en lote.** Apila las entradas como las filas de U (n × d); las notas de introml de MIT usan la misma convención por filas, fila i = token i [S29, §9.4.1]. La fila i de U Wᵀ es igual a (W uᵢ)ᵀ, por la definición de la transpuesta [S27, ec. 2.3], así que la capa en lote es U Wᵀ con β sumado a cada fila, de forma (n × d)(d × d_out) = n × d_out. Aquí Wᵀ = [[1, 0], [0, 2], [0, 1]] (3×2) y U Wᵀ es (3×3)(3×2) = 3×2. La fila 1 a mano: gato · columna 1 = 1·1 + 1·0 + 0·0 = 1; gato · columna 2 = 1·0 + 1·2 + 0·1 = 2, así que la fila 1 es (1, 2). Las filas 2 y 3 son (1, 0) y (0, 1): los resultados del paso 2 en un solo producto. Algunas notas escriben la entrada como columna y la multiplican por Wᵀ; otras, como fila y la multiplican por W; las dos describen el mismo mapa [S29, §9.3, §9.4.2].

**Paso 5, adelanto: dos capas se colapsan.** Agrega una segunda capa W′ = [1, 1] (1×2) sin sesgo. W′(W gato) = W′(1, 2) = 3. La matriz única W′W = [1, 2, 1] da [1, 2, 1] · (1, 1, 0) = 3, la misma respuesta. En general, W′(Wu + β) = (W′W)u + W′β, por distributividad y asociatividad [S27, §2.2].

## 6. Mito: "más capas lineales significa más poder"

**La intuición.** Cada capa agrega parámetros, así que una pila debería ser más capaz que una sola capa.

**La evidencia en contra.** El paso 5 colapsa dos capas en una sola matriz. El argumento de Goodfellow es que, si la función de una capa fuera lineal, "the feedforward network as a whole would remain a linear function of its input" (es decir, la red de alimentación hacia adelante, en conjunto, seguiría siendo una función lineal de su entrada), y "we must use a nonlinear function to describe the features" (es decir, tenemos que usar una función no lineal para describir las características) [S28, §6.1].

**La evidencia de una afirmación más acotada.** Las capas lineales sí hacen trabajo real: la capa de 3 a 2 cambia la dimensión y mezcla los componentes de la entrada. El poder extra viene de la no linealidad entre capas (episodio 16).

**Una segunda exageración: "cada capa es una multiplicación de matrices".** Una capa oculta es un mapa afín seguido de una no linealidad [S28, §6.3], y la atención aplica un softmax a cada fila de la matriz de puntuaciones [S29, §9.4.1], lo cual no es un producto de matrices.

Una pila de mapas lineales sigue siendo un solo mapa lineal. El doblez tiene que venir de otro lado.

## Pregunta de comprobación

Una capa recibe entradas de 3 números y devuelve salidas de 2 números. (a) ¿De qué forma es W? (b) Si se apilan 10 vectores de tokens como filas, ¿de qué forma es la salida en lote? (c) Dos capas lineales están una tras otra, sin ninguna no linealidad en medio. ¿Por qué una sola matriz hace el mismo trabajo?

<details><summary>Respuesta</summary>

(a) 2×3, que es d_out × d. (b) 10×2. (c) Las dos matrices se multiplican en una sola, así que la pila calcula el mismo mapa que una sola capa.

</details>

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S19 | Wyss-Gallifent, "Section 11.3: Dot Product," Math 241 lecture notes, University of Maryland. https://www.math.umd.edu/~immortal/MATH241/lecturenotes/ch11-3.pdf | Dot product (from Episode 2) |
| S25 | 3Blue1Brown, "Linear transformations and matrices," *Essence of linear algebra*, Chapter 3 (2016). https://www.3blue1brown.com/lessons/linear-transformations | Linearity test (informal); columns as landing points; matrix-vector as column combination |
| S26 | 3Blue1Brown, "Matrix multiplication as composition," *Essence of linear algebra*, Chapter 4 (2016). https://3blue1brown.com/lessons/matrix-multiplication | Product as composition; right-to-left order |
| S27 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 2, §§2.1–2.2, Eqs. 2.3–2.7. https://www.deeplearningbook.org/contents/linear_algebra.html | Product formula and shape rule; transpose; algebraic properties |
| S28 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 6, §§6.1, 6.2.2.1, 6.3. https://www.deeplearningbook.org/contents/mlp.html | Affine layer; "linear units"; collapse argument; need for nonlinearity. §6.3 writes the affine step as z = W⊤x + b, with a transpose (the book's W is this series' W transposed) |
| S29 | MIT 6.390 *Intro to Machine Learning*, ch. 9, "Transformers" notes, §§9.3–9.4. https://introml.mit.edu/notes/transformers.html | Row convention and n × d shapes; row-wise softmax |
| S54 | 3Blue1Brown, "Essence of linear algebra preview," Chapter 0 (2016). https://www.3blue1brown.com/lessons/eola-preview | Series name |

**Para seguir explorando:** la serie *Essence of linear algebra* de 3Blue1Brown [S54] para la geometría; Goodfellow et al., capítulo 2, para el álgebra completa.
