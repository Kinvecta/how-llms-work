# Episodio 3 en una página: Matrices como máquinas

[Página del episodio](README.md) · [Video](https://youtu.be/xzxNgb1iA9s) · [Hoja de ejercicios](worksheet.md)

## La gran idea

Una matriz es una regla que mueve todos los vectores a la vez, y cada capa de un transformer es una. Cada entrada de un producto de matrices es solo un producto punto. Y una pila de capas lineales sin nada en medio sigue siendo una sola capa lineal.

## Las reglas

- Producto: (AB)ᵢⱼ = fila i de A · columna j de B. Regla de las formas: (m×k)(k×r) = m×r; los tamaños de adentro deben coincidir.
- Orden: ABu significa aplicar primero B y luego A. En general, AB ≠ BA.
- Capa lineal: h = Wu + β. Toda la oración de una vez: U Wᵀ + β, una fila por token.

## El ejemplo resuelto

A = [[1, 0, 1], [0, 2, 0]] (2×3) y B = [[1, 0], [0, 1], [1, 1]] (3×2), así que AB es de 2×2.

- Entrada (1, 1): 1·1 + 0·0 + 1·1 = 2. Entrada (1, 2): 1·0 + 0·1 + 1·1 = 1.
- Entrada (2, 1): 0·1 + 2·0 + 0·1 = 0. Entrada (2, 2): 0·0 + 2·1 + 0·1 = 2.
- Entonces AB = [[2, 1], [0, 2]].
- La capa de juguete: W = [[1, 0, 0], [0, 2, 1]], β = (0, 1). Para gato = (1, 1, 0): Wu = (1, 2) y luego Wu + β = (1, 3).
- Dos capas se colapsan: W′ = [1, 1] convierte W gato = (1, 2) en 3, y la matriz única W′W = [1, 2, 1] también da 3 con gato.

## El error que debes evitar

Creer que más capas lineales dan más poder. Dos seguidas son una: W′(Wu + β) = (W′W)u + W′β. El poder viene de una no linealidad (episodio 16).

## Términos clave

Matriz · formas · composición · capa lineal · sesgo (β) · transpuesta. Definiciones: [glosario, episodio 3](../glosario.md#episodio-3).

## A dónde ir después

[Episodio 4: Probabilidad, entropía y perplejidad, resueltas a mano](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/). La capa da puntuaciones; el softmax las vuelve probabilidades.
