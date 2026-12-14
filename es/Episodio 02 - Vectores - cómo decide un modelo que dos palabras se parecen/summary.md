# Episodio 2 en una página: Vectores: cómo decide un modelo que dos palabras se parecen

[Página del episodio](README.md) · [Video](https://youtu.be/-x8oTuH07MQ) · [Hoja de ejercicios](worksheet.md)

## La gran idea

Una palabra se vuelve una lista de números: un punto y una flecha a la vez. Un cálculo, el producto punto, convierte dos listas en una sola puntuación. Si le quitas los largos, mide qué tanto se parecen en dirección: la similitud coseno.

## Las reglas

- Producto punto: a · b = a₁b₁ + a₂b₂ + … (multiplica entrada por entrada y suma). Geométricamente, a · b = ‖a‖ ‖b‖ cos φ.
- Norma (largo): ‖a‖ = √(a · a)
- Similitud coseno: cos φ = a · b ÷ (‖a‖ ‖b‖), siempre entre −1 y 1.

## El ejemplo resuelto

Vectores de juguete, armados a mano: gato = (1, 1, 0), tapete = (1, 0, 0), cansado = (0, 0, 1).

- gato · tapete = 1·1 + 1·0 + 0·0 = 1. gato · cansado = 1·0 + 1·0 + 0·1 = 0.
- ‖gato‖ = √2 ≈ 1.41; ‖tapete‖ = ‖cansado‖ = 1.
- cos(gato, tapete) = 1 ÷ (√2 × 1) ≈ 0.71, φ = 45°. cos(gato, cansado) = 0, φ = 90°.
- Prueba de escala, gato′ = (3, 3, 0): el producto punto con tapete pasa a 3; el coseno sigue en 0.71.

## El error que debes evitar

Tomar una puntuación como prueba de significado parecido. El producto punto tal cual crece con el largo; el coseno lo arregla, pero aún puede engañar: en la última capa de GPT-2, unas cuantas dimensiones rebeldes lo dominan y dos palabras al azar salen casi idénticas. Una puntuación alta es una pista, no un veredicto.

## Términos clave

Vector · dimensión (d) · producto punto · norma · similitud coseno · hipótesis distribucional. Definiciones: [glosario, episodio 2](../glosario.md#episodio-2).

## A dónde ir después

[Episodio 3: Matrices como máquinas](../Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/). Apila los vectores de palabras en una tabla, y la tabla se vuelve una máquina.
