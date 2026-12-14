# Episodio 10 en una página: Descenso de gradiente, 2 de 2

[Página del episodio](README.md) · [Video (en inglés)](https://youtu.be/775cpR2pelw) · [Hoja de ejercicios](worksheet.md)

## La gran idea

Sumar las penalizaciones en lugar de promediarlas multiplica cada pendiente por N, y el mismo tamaño de paso puede explotar. El entrenamiento da pasos con un puñado de datos al azar, un minilote (en inglés, mini-batch): casi siempre se equivoca, acierta en promedio y su ruido se puede medir.

## Las reglas

- La pendiente de un promedio es el promedio de las pendientes. Para un punto, la pendiente para W es −2 × entrada × error, y para β es −2 × error.
- Un tamaño de paso η en la suma actúa como N × η en la media.
- La varianza de un minilote baja como 1/tamaño del lote.

## El ejemplo resuelto

Los puntos (1, 2), (2, 4), (3, 5) y la recta A (W = 2, β = 0), así que N = 3.

1. La recta dice 2, 4, 6, así que los errores son 0, 0 y −1. La recta solo falla el punto 3.
2. Pendientes del punto 3: para W, −2 × 3 × (−1) = **6**; para β, −2 × (−1) = **2**.
3. Gradiente de la media: (6 ÷ 3, 2 ÷ 3) = **(2, 2/3)**. De la suma: **(6, 2)**, justo 3 veces más largo.
4. Un paso sobre la media, η = 0.1: W = 2 − 0.2 = **1.8**, β = 0 − 0.067 = **−0.067**. La pérdida baja de 1/3 a más o menos **0.133**.

**Números del episodio.** El mismo paso en la suma lleva la pérdida a 1.2. Límites seguros: más o menos 0.18 para la media y más o menos 0.06 para la suma, así que 0.1 en la suma actúa como 0.3 en la media, más allá del límite. Minilotes con pendientes de W 0, 0, 6 (completo 2): varianza 8 con uno por lote, 4 con dos, 1 con ocho; falla típica de más o menos 2.8, 2 y 1.

## El error que debes evitar

Reusar una tasa de aprendizaje sin revisar si la pérdida es media o suma. Copiada de una media de 3 términos a su suma, es en realidad 3 veces más grande.

## Términos clave

Minilote · insesgado · varianza. Definiciones: [glosario, episodio 10 (en inglés)](../../docs/glossary.md#episode-10).

## A dónde ir después

[Episodio 11](../Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/): donde la pendiente es cero pero la caminata no ha terminado.
