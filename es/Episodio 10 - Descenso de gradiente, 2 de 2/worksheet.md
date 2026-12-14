# Episodio 10, práctica: Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes

**Necesitas:** lápiz y papel. Una calculadora ayuda con las raíces cuadradas de los problemas 5 y 6. **Tiempo:** los problemas básicos (1 a 5) toman unos 25 minutos, y los de reto (6 a 8), unos 15 más. Los problemas 9 y 10 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video (en inglés)](https://youtu.be/775cpR2pelw) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

- El modelo es ŷ = W·u + β. El error es la altura del punto menos la altura de la recta.
- Para un punto, la pendiente para W es −2 × entrada × error, y la pendiente para β es −2 × error.
- La pendiente de un promedio es el promedio de las pendientes, así que la media de las pendientes de los puntos es el gradiente de la pérdida media. El gradiente de la suma es exactamente N veces más largo.
- La pérdida se reporta como el promedio de los errores al cuadrado, sin importar con qué gradiente des el paso.
- Para un minilote (en inglés, mini-batch) sacado al azar (regresando cada punto), la varianza baja como 1/tamaño del lote. La falla típica es la raíz cuadrada de la varianza.

## Problema 0: resuelto para ti

**La pregunta.** Tres puntos (1, 2), (2, 4), (3, 5) y la recta A: W = 2, β = 0. Encuentra las pendientes de cada punto, el gradiente de la media y el gradiente de la suma. Luego da un paso con η = 0.1 sobre la media. (Números del episodio.)

**Paso 1: los errores.** La recta dice 2, 4 y 6. Los errores y − ŷ son 0, 0 y 5 − 6 = −1. La recta solo falla el punto 3.

**Paso 2: las pendientes del punto 3.** Para W: −2 × entrada × error = −2 × 3 × (−1) = **6**. Para β: −2 × error = **2**. Los otros dos puntos tienen error 0, así que sus pendientes son 0.

**Paso 3: media y suma.** El gradiente de la media es (6 ÷ 3, 2 ÷ 3) = **(2, 2/3)**. El gradiente de la suma es (6, 2), exactamente 3 veces más largo.

**Paso 4: un paso sobre la media, η = 0.1.** W = 2 − 0.1 × 2 = **1.8**. β = 0 − 0.1 × 2/3 ≈ **−0.067**.

**Paso 5: la pérdida nueva.** La recta nueva falla por 0.267, 0.467 y −0.333. Los cuadrados son 0.071, 0.218 y 0.111, y su media es **0.133**. Abajo de 1/3.

## Problemas

### Básicos: problemas 1 a 5 (unos 25 minutos)

**1. Un punto.** Resuelto a la mitad: el primer paso ya está hecho. Un punto está en (2, 5). La recta es W = 1, β = 1.
- a) ¿Cuál es la altura de la recta en la entrada 2? *Ya resuelto:* W × 2 + β = 1 × 2 + 1 = 3.
- b) ¿Cuál es el error (la altura del punto menos la altura de la recta)?
- c) ¿Cuáles son las pendientes del punto para W y para β? *Ya resuelto:* la pendiente para W es −2 × entrada × error = −2 × 2 × error. *Tu turno:* pon tu error y luego encuentra la pendiente para β, que es −2 × error.

> **Pista.** Altura de la recta = W × entrada + β. Error = punto menos recta. Luego las pendientes: −2 × entrada × error para W, y −2 × error para β.

En código: [notebook, paso 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb).

**2. Dos puntos, media y suma.** Los dos puntos son (1, 2) y (3, 4). La recta es W = 1, β = 0.

- a) Encuentra el error de cada punto y la pérdida (el promedio de los errores al cuadrado).
- b) Encuentra la pendiente de cada punto para W y para β.
- c) Encuentra el gradiente de la media y el gradiente de la suma. ¿Cómo se comparan?

> **Pista.** Haz el punto 1 y el punto 2 por separado. El gradiente de la media es el promedio de las pendientes de los dos puntos; el gradiente de la suma es su total.

En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb).

**3. Un paso sobre la media.** Desde la recta W = 1, β = 0, da un paso con η = 0.1 usando el gradiente de la media del problema 2. Encuentra la W y la β nuevas, los dos errores nuevos y la pérdida nueva.

> **Pista.** W nueva = W vieja − η × (pendiente media para W), y lo mismo para β. Luego vuelve a calcular los dos errores con la recta nueva.

Compruébalo en vivo: [Misión 1, "Un paso tranquilo"](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=1). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb).

**4. Un paso sobre la suma.** Empieza otra vez en W = 1, β = 0. Da un paso con η = 0.1 usando el gradiente de la suma. Encuentra la W y la β nuevas, los dos errores nuevos y la pérdida nueva (que sigue siendo el promedio de los errores al cuadrado). Compara con el problema 3. Luego regresa una vez más a W = 1, β = 0 y da un paso sobre la media con η = 0.2. ¿Qué notas?

> **Pista.** La misma receta del problema 3, con el gradiente de la suma en lugar del de la media. Antes de comparar, pregúntate cuántas veces más largo es aquí el gradiente de la suma.

Compruébalo en vivo: [Misión 4, "La regla: N veces"](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=4). En código: [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb).

**5. La falla típica, lote de uno.** Cuatro puntos tienen pendientes para W de 1, 3, 5 y 7. ¿Cuál es el gradiente completo (el promedio)? Si sacas una pendiente al azar, ¿cuál es la varianza (la distancia promedio al cuadrado al promedio)? ¿Cuál es la falla típica (la raíz cuadrada de la varianza)?

> **Pista.** Primero promedia las cuatro pendientes. La varianza es la distancia promedio al cuadrado a ese promedio.

Compruébalo en vivo: [Misión 2, "El costo: la varianza"](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=2). En código: [notebook, paso 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb).

### Reto: problemas 6 a 8 (unos 15 minutos más)

**6. Predice primero.** Las mismas cuatro pendientes, 1, 3, 5, 7. Ahora cada paso usa un lote al azar de 4 extracciones (regresa cada punto después de sacarlo). Antes de calcular, adivina: comparada con un lote de uno, ¿la falla típica será más o menos igual, la mitad, una cuarta parte o una décima parte? Luego usa la regla de que la varianza baja como 1/tamaño del lote para comprobar tu intuición.

> **Pista.** Adivina primero. Luego trabaja con la varianza (el problema 5 dio 5), y solo al final vuelve a convertirla en una falla típica.

Compruébalo en vivo: [Misión 5, "100 veces el trabajo"](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=5). En código: [notebook, paso 16](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb), [notebook, paso 18](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb).

**7. Todos los pares.** Las mismas cuatro pendientes. Saca dos al azar, regresando el punto, así que hay 4 × 4 = 16 pares igual de probables. Toma el promedio de cada par.

- a) Haz una tabla: para cada promedio de par posible, ¿cuántos de los 16 pares lo dan?
- b) Comprueba que la media de los promedios de pares sigue siendo 4.
- c) Encuentra con la tabla la varianza del promedio del par. ¿Coincide con la regla del problema 6?

> **Pista.** Enumera los 16 pares (regresando cada punto), saca el promedio de cada par y cuenta cuántos pares dan cada promedio. Las cuentas suman 16.

Compruébalo en vivo: [Misión 3, "Dos por lote"](https://kinvecta.github.io/how-llms-work/es/10/playground.html#minibatch&m=3). En código: [notebook, paso 15](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb).

**8. ¿Dónde está la equivocación?** Un tutorial tiene 5 puntos, y la penalización de cada punto es la misma, 10z². El tutorial promedia las cinco penalizaciones, así que su pérdida es 10z², y dice: "Un tamaño de paso de η = 0.05 funciona de maravilla". Tess copia η = 0.05, pero su código suma las cinco penalizaciones en lugar de promediarlas. Ella escribe:

> Misma η, mismo valle, así que la caminata será la misma. La η del tutorial funciona.

Encuentra el valle por el que Tess camina de verdad. Con el factor 1 − 2ηκ del episodio 9, encuentra el factor del valle del tutorial y el del valle de Tess, y los tres primeros pasos de cada uno desde z = 1. ¿Qué salió mal?

> **Pista.** Suma cinco copias de 10z² para encontrar el valle de Tess. Luego usa el factor 1 − 2ηκ con cada valle.

Compruébalo en vivo: [Misión 3, "¿Por qué explotó?"](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=3), [Misión 5, "Más datos, límite más chico"](https://kinvecta.github.io/how-llms-work/es/10/playground.html#meansum&m=5). En código: [notebook, paso 10](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb).

### De episodios anteriores

**9. Una caminata en un valle (del episodio 9).** Toma el valle f(z) = z² (κ = 1) con η = 0.3, empezando en z = 2.
- a) ¿Cuál es el factor?
- b) ¿Cuánto vale z después de los pasos 1, 2 y 3?
- c) ¿Se asienta? Comprueba la regla 0 < η < 1/κ.

> **Pista.** El factor es 1 − 2ηκ. Cada paso multiplica z por él.

### Para profesionales (opcional)

**10. Pasar una tasa de aprendizaje de una media a una suma.** Tu código de entrenamiento promedia la pérdida sobre un lote de 32 secuencias de 1,000 tokens cada una, y η = 0.001 funciona bien. Un colega lo reescribe para sumar todos los términos.
- a) ¿Cuántos términos se suman?
- b) ¿Qué η en la suma actúa como η = 0.001 en la media?
- c) Si el colega deja η = 0.001 en la suma, ¿a qué equivale eso en la media?

> **Pista.** Un tamaño de paso η en la suma actúa como N × η en la media.

## Respuestas

**1. Un punto.**
La recta dice 1 × 2 + 1 = **3**. El punto está en 5, así que el error es 5 − 3 = **2**. La pendiente para W es −2 × 2 × 2 = **−8**. La pendiente para β es −2 × 2 = **−4**.

**2. Dos puntos, media y suma.**
- a) Punto 1: la recta dice 1 × 1 + 0 = 1, el punto está en 2, así que el error es **1**. Punto 2: la recta dice 3, el punto está en 4, así que el error es **1**. La pérdida es (1² + 1²)/2 = **1**.
- b) Punto 1: pendiente de W = −2 × 1 × 1 = **−2**, pendiente de β = −2 × 1 = **−2**. Punto 2: pendiente de W = −2 × 3 × 1 = **−6**, pendiente de β = −2 × 1 = **−2**.
- c) Media: W = (−2 − 6)/2 = **−4**, β = (−2 − 2)/2 = **−2**. Suma: W = **−8**, β = **−4**. La misma dirección, y la suma es exactamente 2 veces más larga, porque hay 2 puntos.

**3. Un paso sobre la media.**
W nueva = 1 − 0.1 × (−4) = 1 + 0.4 = **1.4**. β nueva = 0 − 0.1 × (−2) = **0.2**. Las alturas de la recta: 1.4 × 1 + 0.2 = 1.6 y 1.4 × 3 + 0.2 = 4.4. Errores: 2 − 1.6 = **0.4** y 4 − 4.4 = **−0.4**. Pérdida = (0.16 + 0.16)/2 = **0.16**, abajo de 1. Un paso tranquilo.

**4. Un paso sobre la suma.**
W nueva = 1 − 0.1 × (−8) = 1 + 0.8 = **1.8**. β nueva = 0 − 0.1 × (−4) = **0.4**. Las alturas de la recta: 1.8 + 0.4 = 2.2 y 5.4 + 0.4 = 5.8. Errores: 2 − 2.2 = **−0.2** y 4 − 5.8 = **−1.8**. Pérdida = (0.04 + 3.24)/2 = **1.64**, arriba de 1. La suma voló por encima del valle: la recta queda ahora demasiado alta en los dos puntos, y la pérdida es mayor que antes.

Un paso sobre la media con η = 0.2: W = 1 − 0.2 × (−4) = **1.8** y β = 0 − 0.2 × (−2) = **0.4**. Exactamente la misma recta que con el paso de la suma. Sumar multiplica cada pendiente por N = 2, así que η = 0.1 en la suma es el mismo paso que 2 × 0.1 = **0.2 en la media**. La misma η que dio un paso tranquilo con la media es demasiado grande con la suma.

**5. La falla típica, lote de uno.**
El gradiente completo es (1 + 3 + 5 + 7)/4 = 16/4 = **4**. Las distancias a 4 son 3, 1, 1, 3. Al cuadrado: 9, 1, 1, 9, que suman 20. La varianza es 20 ÷ 4 = **5**. La falla típica es √5 ≈ **2.24**.

**6. Predice primero.**
**La intuición equivocada más común:** una cuarta parte. **La creencia que hay detrás:** cuatro veces los puntos compran cuatro veces la precisión. La varianza sí baja a una cuarta parte, pero la falla típica es su raíz cuadrada, así que solo se reduce a la mitad. La varianza de un lote de 4 es 5 ÷ 4 = **1.25**. La falla típica es √1.25 ≈ **1.12**, exactamente la mitad de 2.24. Cuatro veces los puntos compran solo el doble de precisión, la misma historia que las 100 veces el trabajo por 10 veces la precisión del episodio.

**7. Todos los pares.**
- a) Los promedios de pares y cuántos pares dan cada uno:

| Promedio del par | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Número de pares | 1 | 2 | 3 | 4 | 3 | 2 | 1 |

Por ejemplo, un promedio de 4 sale de (1, 7), (7, 1), (3, 5), (5, 3). Las cuentas suman 16.

- b) (1×1 + 2×2 + 3×3 + 4×4 + 5×3 + 6×2 + 7×1)/16 = (1 + 4 + 9 + 16 + 15 + 12 + 7)/16 = 64/16 = **4**. Sigue siendo insesgado.
- c) Distancias al cuadrado a 4: 9, 4, 1, 0, 1, 4, 9. Ponderadas por las cuentas: 1 × 9 + 2 × 4 + 3 × 1 + 4 × 0 + 3 × 1 + 2 × 4 + 1 × 9 = 9 + 8 + 3 + 0 + 3 + 8 + 9 = 40. La varianza es 40 ÷ 16 = **2.5**. Eso es 5 ÷ 2: la mitad de la varianza de un lote de uno, como dice la regla.

**8. ¿Dónde está la equivocación?**
El valle de Tess es la suma de 5 copias de 10z², que es **50z²**, así que κ = 50. El valle del tutorial es 10z², κ = 10.

- Tutorial: factor = 1 − 2 × 0.05 × 10 = 1 − 1 = **0**. Desde z = 1: 0, 0, 0. Cae en el fondo en un solo paso.
- Tess: factor = 1 − 2 × 0.05 × 50 = 1 − 5 = **−4**. Desde z = 1: **−4, 16, −64**. Se dispara, cada paso cuatro veces más lejos.

El límite seguro de Tess es 1/50 = 0.02, y 0.05 está muy por encima. La regla: η en la suma actúa como N × η en la media, y aquí N = 5, así que 0.05 en la suma actúa como 0.25 en la media (más allá del límite de la media, 1/κ = 1/10). El error es reusar una tasa de aprendizaje sin revisar si la pérdida es una media o una suma.

**9. Una caminata en un valle (del episodio 9).**
- a) 1 − 2 × 0.3 × 1 = 1 − 0.6 = **0.4**.
- b) 2 × 0.4 = **0.8**, luego 0.8 × 0.4 = **0.32**, luego 0.32 × 0.4 = **0.128**.
- c) Sí. 1/κ = 1 y 0.3 está entre 0 y 1, así que se desliza hacia el fondo por un solo lado.

**10. Pasar una tasa de aprendizaje de una media a una suma.**
- a) 32 × 1,000 = **32,000** términos.
- b) El gradiente de la suma es N veces el de la media, así que usa η = 0.001 ÷ 32,000 = **3.125 × 10⁻⁸**.
- c) 32,000 × 0.001 = **32** en la media. Eso es miles de veces más que una tasa que funcionaba (y más allá de cualquier límite seguro como el 0.18 del episodio), así que la corrida explota. Revisa siempre si una pérdida es una media o una suma antes de reusar una tasa de aprendizaje.
