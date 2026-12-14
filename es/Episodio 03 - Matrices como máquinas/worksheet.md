# Episodio 3, práctica: Matrices como máquinas

**Necesitas:** lápiz y papel. Sin calculadora: todos los números son chicos. **Tiempo:** los problemas básicos (1 a 5) toman unos 20 minutos, y los de reto (6 a 8), unos 15 más. Los problemas 9 y 10 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video](https://youtu.be/xzxNgb1iA9s) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

- Regla de las formas: (m×k)(k×r) = m×r. Los tamaños de adentro deben coincidir.
- Cada entrada de AB es un producto punto: la fila i de A · la columna j de B.
- Una capa lineal es h = Wu + β. Cada salida de Wu es una fila de W en producto punto con u.
- ABu significa "aplica primero B y luego A".
- Las matrices se escriben fila por fila: [[2, 0], [1, 1]] tiene la primera fila (2, 0) y la segunda fila (1, 1).

## Problema 0: resuelto para ti

**La pregunta.** La capa de juguete del episodio tiene W = [[1, 0, 0], [0, 2, 1]] y β = (0, 1). Dale gato = (1, 1, 0). ¿Cuánto vale h = Wu + β?

**Paso 1: la forma.** W tiene 2 filas y 3 columnas, así que es de 2×3. Recibe 3 números (gato tiene 3) y devuelve 2 números.

**Paso 2: Wu, una fila a la vez.** Fila 1 · gato = 1·1 + 0·1 + 0·0 = 1. Fila 2 · gato = 0·1 + 2·1 + 1·0 = 2. Entonces Wu = (1, 2).

**Paso 3: suma el sesgo.** (1, 2) + (0, 1) = **(1, 3)**.

## Problemas

### Básicos: problemas 1 a 5 (unos 20 minutos)

**1. Regla de las formas.** Resuelto a la mitad: el primero ya está hecho. Para cada producto, di si existe. Si existe, da su forma.
- a) (2×3)(3×4). *Ya resuelto:* los tamaños de adentro son 3 y 3, así que coinciden, y el resultado se queda con los de afuera: **2×4**.
- b) (4×2)(2×2). *Tu turno:* compara los tamaños de adentro y luego escribe los de afuera.
- c) (3×2)(3×2). *Tu turno:* compara los tamaños de adentro: 2 y ¿cuál?
- d) (1×3)(3×1). *Tu turno:* los mismos dos pasos.

> **Pista.** Escribe las dos formas una junto a la otra. Los dos números de en medio deben ser iguales. Los dos números de afuera son la forma del resultado.

Compruébalo en vivo: [Misión 3, "¿Cuándo existe un producto?"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#product&m=3). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb).

**2. Matriz por vector, de dos formas.** Sean W = [[2, 0], [1, 1]] y u = (3, 2).
- a) Encuentra Wu con productos punto fila por fila.
- b) Encuéntralo otra vez escalando las columnas de W por 3 y por 2, y sumándolas. ¿Coinciden las dos formas?

> **Pista.** Cada número de la salida es una fila de W en producto punto con u. Para (b), escala la columna 1 por 3 y la columna 2 por 2, y súmalas.

Compruébalo en vivo: [Misión 1, "Predice Wu"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#grid&m=1), [Misión 2, "El segundo número, por columnas"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#grid&m=2). En código: [notebook, paso 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb).

**3. Una capa lineal.** Sean W = [[1, 2, 0], [0, 1, 1]], β = (1, −1) y u = (2, 1, 3).
- a) ¿De qué forma es W? ¿Qué dice eso sobre los tamaños de u y de la salida?
- b) Encuentra Wu y luego h = Wu + β.

> **Pista.** W tiene d_out filas y d columnas, así que u necesita d números. Haz Wu una fila a la vez y luego suma β.

Compruébalo en vivo: [Misión 1, "Predice la salida de la capa"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#layer&m=1). En código: [notebook, paso 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb), [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb).

**4. Un producto, entrada por entrada.** Sean A = [[1, 2, 0], [0, 1, 3]] (2×3) y B = [[1, 0], [2, 1], [0, 1]] (3×2).
- a) ¿De qué forma será AB? Encuentra las cuatro entradas.
- b) ¿De qué forma sería BA?

> **Pista.** Cada entrada de AB es una fila de A en producto punto con una columna de B. Haz primero la entrada (1, 1) y sigue de ahí.

Compruébalo en vivo: [Misión 1, "Llena la entrada (1, 2)"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#product&m=1), [Misión 2, "La entrada (2, 2)"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#product&m=2). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb).

**5. Predice primero: ¿importa el orden?** Sean S = [[0, 1], [1, 0]] (intercambia los dos números de un vector) y D = [[2, 0], [0, 1]] (duplica el primer número).
- a) **Antes de calcular**, adivina: ¿SD es igual a DS?
- b) Calcula SD y DS. Luego aplica cada una a u = (3, 5) y di qué paso ocurre primero en cada caso.

> **Pista.** Encuentra SD y DS una entrada a la vez y luego aplica cada una a u = (3, 5). La matriz que está junto a u actúa primero.

Compruébalo en vivo: [Misión 7, "¿Importa el orden?"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#grid&m=7).

### Reto: problemas 6 a 8 (unos 15 minutos más)

**6. Toda la oración de una vez.** Sean W = [[1, 0, 1], [2, 1, 0]] y β = (0, 1). Tres vectores de tokens están apilados como las filas de U = [[1, 1, 0], [0, 2, 1], [3, 0, 1]].
- a) Escribe Wᵀ y la forma de U Wᵀ.
- b) Encuentra U Wᵀ y luego suma β a cada fila.

> **Pista.** Wᵀ vuelve las filas columnas. Cada fila de U es un token, así que haz un producto punto por cada fila y columna. Luego suma β a cada fila.

Compruébalo en vivo: [Misión 6, "Toda la oración de una vez"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#layer&m=6). En código: [notebook, paso 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb).

**7. Dos capas se vuelven una.** Usa la W del problema 6 (sin sesgo en la primera parte) y una segunda capa W′ = [1, 3] (una matriz de 1×2).
- a) Encuentra la matriz única W′W y su forma.
- b) Compruébalo con u = (1, 1, 0): calcula W′(Wu) y luego (W′W)u. ¿Coinciden?
- c) Ahora deja el sesgo β = (0, 1) en la primera capa. Comprueba que W′(Wu + β) = (W′W)u + W′β con la misma u.

> **Pista.** Multiplica W′ por W con la regla de las formas. Luego comprueba con u de dos maneras: capa por capa, y con la matriz única.

Compruébalo en vivo: [Misión 5, "Dos capas, un número"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#product&m=5), [Misión 6, "Ahora con el sesgo"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#product&m=6). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb).

**8. Encuentra el error.** Alguien que está aprendiendo arma una red con dos capas lineales y nada en medio: W₁ = [[2, 0], [0, 2]] y luego W₂ = [[1, 1], [0, 1]]. Dice: "Dos capas pueden aprender formas que una sola capa no puede, así que esta tiene más poder".
- a) Encuentra la matriz única W₂W₁.
- b) Pruébala con u = (1, 3): aplica W₁, luego W₂, y compara con W₂W₁ u.
- c) ¿Qué falla en lo que dice esa persona, y qué haría que una segunda capa aportara poder?

> **Pista.** Multiplica W₂ por W₁ (la segunda capa va a la izquierda). Luego prueba las dos formas con u = (1, 3).

Compruébalo en vivo: [Misión 5, "Dos capas, un número"](https://kinvecta.github.io/how-llms-work/es/03/playground.html#product&m=5). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb).

### De episodios anteriores

**9. ¿Qué tan parecidas son dos filas? (del episodio 2).** Toma las dos filas de W del problema 3: r₁ = (1, 2, 0) y r₂ = (0, 1, 1).
- a) Encuentra r₁ · r₂, ‖r₁‖ y ‖r₂‖.
- b) Encuentra el coseno entre las dos filas. ¿Apuntan hacia el mismo lado?

> **Pista.** Primero el producto punto de las dos filas, luego cada longitud, y luego divide.

### Para profesionales (opcional)

**10. Cuenta las perillas.** Una capa recibe 768 números y devuelve 3,072 números: h = Wu + β.
- a) ¿Cuántos números tiene W?
- b) ¿Cuántas perillas tiene la capa en total, contando β?
- c) Guardados a 2 bytes cada uno (episodio 1), ¿cuántos megabytes son? (1 MB = 1 millón de bytes.)

> **Pista.** W tiene d_out filas y d columnas. El sesgo suma un número por cada salida.

## Respuestas

**1. Regla de las formas.**
Compara los tamaños de adentro; la respuesta se queda con los de afuera.
- a) Los tamaños de adentro, 3 y 3, coinciden. El resultado es de **2×4**.
- b) Los tamaños de adentro, 2 y 2, coinciden. El resultado es de **4×2**.
- c) Los tamaños de adentro, 2 y 3, son distintos. **No está definido.**
- d) Los tamaños de adentro, 3 y 3, coinciden. El resultado es de **1×1**, un solo número (un producto punto).

**2. Matriz por vector, de dos formas.**
- a) Fila 1 · u = 2·3 + 0·2 = 6. Fila 2 · u = 1·3 + 1·2 = 5. Entonces Wu = **(6, 5)**.
- b) La columna 1 de W es (2, 1) y la columna 2 es (0, 1). 3 × (2, 1) = (6, 3) y 2 × (0, 1) = (0, 2). Suma: (6 + 0, 3 + 2) = **(6, 5)**. Sí, las dos formas coinciden.

**3. Una capa lineal.**
- a) W es de **2×3**: d_out = 2 filas y d = 3 columnas. Así que u debe tener 3 números (los tiene) y la salida tiene 2 números.
- b) Fila 1 · u = 1·2 + 2·1 + 0·3 = 4. Fila 2 · u = 0·2 + 1·1 + 1·3 = 4. Entonces Wu = (4, 4). Suma el sesgo: h = (4 + 1, 4 − 1) = **(5, 3)**.

**4. Un producto, entrada por entrada.**
- a) (2×3)(3×2) da **2×2**.
  - (1, 1): fila 1 de A · columna 1 de B = 1·1 + 2·2 + 0·0 = **5**.
  - (1, 2): fila 1 · columna 2 = 1·0 + 2·1 + 0·1 = **2**.
  - (2, 1): fila 2 · columna 1 = 0·1 + 1·2 + 3·0 = **2**.
  - (2, 2): fila 2 · columna 2 = 0·0 + 1·1 + 3·1 = **4**.

  Entonces AB = **[[5, 2], [2, 4]]**.
- b) (3×2)(2×3) da **3×3**. AB y BA ni siquiera tienen la misma forma.

**5. Predice primero: ¿importa el orden?**
- a) Tu intuición. **La intuición equivocada más común:** que son iguales. **La creencia que hay detrás:** con los números normales, 3 × 5 = 5 × 3, así que el orden no debería importar. Las matrices son máquinas, y hacer una cosa y luego otra no es lo mismo que hacerlas al revés.
- b) SD = S por D. La fila 1 de S con cada columna de D: (0·2 + 1·0, 0·0 + 1·1) = (0, 1). La fila 2 de S: (1·2 + 0·0, 1·0 + 0·1) = (2, 0). Entonces **SD = [[0, 1], [2, 0]]**. DS: la fila 1 de D con cada columna de S: (2·0 + 0·1, 2·1 + 0·0) = (0, 2). La fila 2 de D: (0·0 + 1·1, 0·1 + 1·0) = (1, 0). Entonces **DS = [[0, 2], [1, 0]]**. **No son iguales**.

  En SD u, D actúa primero (de derecha a izquierda): D(3, 5) = (6, 5), y luego S intercambia y da **(5, 6)**. Comprobación: SD u = [[0, 1], [2, 0]] (3, 5) = (5, 6). ✓

  En DS u, S actúa primero: S(3, 5) = (5, 3), y luego D duplica el primer número y da **(10, 3)**. Comprobación: DS u = [[0, 2], [1, 0]] (3, 5) = (10, 3). ✓

  Duplicar y luego intercambiar es otra máquina distinta de intercambiar y luego duplicar.

**6. Toda la oración de una vez.**
- a) Wᵀ vuelve las filas columnas: **Wᵀ = [[1, 2], [0, 1], [1, 0]]**, que es de 3×2. U es de 3×3, así que U Wᵀ es (3×3)(3×2) = **3×2**: una fila por token, dos números cada una.
- b) Fila 1 de U = (1, 1, 0): · columna 1 (1, 0, 1) = 1; · columna 2 (2, 1, 0) = 2 + 1 = 3. Entonces la fila 1 = (1, 3).

  Fila 2 = (0, 2, 1): · columna 1 = 0 + 0 + 1 = 1; · columna 2 = 0 + 2 + 0 = 2. Entonces la fila 2 = (1, 2).

  Fila 3 = (3, 0, 1): · columna 1 = 3 + 0 + 1 = 4; · columna 2 = 6 + 0 + 0 = 6. Entonces la fila 3 = (4, 6).

  U Wᵀ = **[[1, 3], [1, 2], [4, 6]]**. Suma β = (0, 1) a cada fila: **[[1, 4], [1, 3], [4, 7]]**.

**7. Dos capas se vuelven una.**
- a) W′W = [1, 3] por [[1, 0, 1], [2, 1, 0]]. Entrada 1: 1·1 + 3·2 = 7. Entrada 2: 1·0 + 3·1 = 3. Entrada 3: 1·1 + 3·0 = 1. Entonces **W′W = [7, 3, 1]**, de forma (1×2)(2×3) = **1×3**.
- b) Wu con u = (1, 1, 0): (1·1 + 0·1 + 1·0, 2·1 + 1·1 + 0·0) = (1, 3). Luego W′(1, 3) = 1·1 + 3·3 = **10**. Con la matriz única: [7, 3, 1] · (1, 1, 0) = 7 + 3 + 0 = **10**. Coinciden.
- c) Wu + β = (1, 3) + (0, 1) = (1, 4), y W′(1, 4) = 1·1 + 3·4 = **13**. Del otro lado: (W′W)u = 10 y W′β = 1·0 + 3·1 = 3, así que 10 + 3 = **13**. Coinciden. Las dos capas se colapsan en una sola capa con un sesgo combinado.

**8. Encuentra el error.**
- a) W₂W₁ = [[1, 1], [0, 1]] por [[2, 0], [0, 2]]. Entrada (1, 1): 1·2 + 1·0 = 2. (1, 2): 1·0 + 1·2 = 2. (2, 1): 0·2 + 1·0 = 0. (2, 2): 0·0 + 1·2 = 2. Entonces **W₂W₁ = [[2, 2], [0, 2]]**.
- b) W₁u = (2·1 + 0·3, 0·1 + 2·3) = (2, 6). Luego W₂(2, 6) = (2 + 6, 0 + 6) = **(8, 6)**. Con la matriz única: [[2, 2], [0, 2]] (1, 3) = (2 + 6, 0 + 6) = **(8, 6)**. Idénticos.
- c) Aquí la premisa está mal. Dos capas lineales sin nada en medio son una sola capa lineal, así que la segunda no aporta poder: una pila de mapas lineales sigue siendo un solo mapa lineal. El poder extra viene de una **no linealidad entre las capas** (episodio 16).

**9. ¿Qué tan parecidas son dos filas? (del episodio 2).**
- a) r₁ · r₂ = 1·0 + 2·1 + 0·1 = **2**. ‖r₁‖ = √(1 + 4 + 0) = √5 ≈ **2.24**. ‖r₂‖ = √(0 + 1 + 1) = √2 ≈ **1.41**.
- b) cos φ = 2 ÷ (√5 × √2) = 2 ÷ √10 ≈ **0.63**, que es un ángulo de unos 51°. El coseno es positivo, así que las filas apuntan hacia el mismo lado, pero están lejos de ser paralelas.

**10. Cuenta las perillas.**
- a) W es de 3,072 × 768, así que tiene 3,072 × 768 = **2,359,296** números.
- b) β tiene un número por cada salida, 3,072. En total: 2,359,296 + 3,072 = **2,362,368** perillas.
- c) 2,362,368 × 2 bytes = 4,724,736 bytes, unos **4.7 MB**. Una sola capa ya tiene más de dos millones de perillas; la matriz de pesos es casi todas ellas.
