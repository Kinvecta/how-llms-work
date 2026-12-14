# Episodio 12, práctica: El momentum, a mano

**Necesitas:** lápiz y papel. No necesitas calculadora si dejas las fracciones como fracciones. **Tiempo:** los problemas básicos (1 a 5) toman unos 25 minutos, y los de reto (6 y 7), unos 15 más. Los problemas 8 y 9 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video (en inglés)](https://youtu.be/NdmZ15SWEsU) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

- El caminante (el descenso de gradiente simple) avanza el empujón, η × pendiente, y se olvida.
- La pelota conserva una parte γ de su último paso. Su regla son dos líneas, con v empezando en 0: **v ← γ·v + η × pendiente**, y luego **z ← z − v**.
- Con un empujón constante, v se estabiliza en la velocidad máxima: **empujón ÷ (1 − γ)**.
- Con γ = 0 la pelota es el caminante.

## Problema 0: resuelto para ti

**La pregunta.** Un tramo plano tiene pendiente 0.001 en todos lados. Toma η = 0.1 y γ = 0.9. Encuentra el empujón, v después de los pasos 1, 2 y 3, y dónde se estabiliza v. (Números del episodio. Cuenta en diezmilésimas.)

**Paso 1: el empujón.** η × pendiente = 0.1 × 0.001 = 0.0001, que es **1** diezmilésima.

**Paso 2: la regla.** v ← γ·v + empujón, empezando con v = 0.

**Paso 3: tres pasos.** Paso 1: 0.9 × 0 + 1 = **1**. Paso 2: 0.9 × 1 + 1 = **1.9**. Paso 3: 0.9 × 1.9 + 1 = 1.71 + 1 = **2.71**.

**Paso 4: la velocidad máxima.** v se estabiliza donde la parte conservada, γv, más el empujón le devuelve v: empujón ÷ (1 − γ) = 1 ÷ 0.1 = **10**, diez veces el paso del caminante. Comprobación: 0.9 × 10 + 1 = 10.

## Problemas

### Básicos: problemas 1 a 5 (unos 25 minutos)

**1. La pelota en un tramo plano.** Resuelto a la mitad: el empujón y los dos primeros pasos ya están hechos. La pendiente es 0.003 en todos lados, η = 0.1 y γ = 0.5. ¿Cuál es el empujón? Cuenta en diezmilésimas. Encuentra v después de los pasos 1, 2 y 3, primero en diezmilésimas y luego en decimales. ¿Dónde se estabiliza v?

*Ya resuelto:* el empujón es 0.1 × 0.003 = 0.0003, que son 3 diezmilésimas. Paso 1: 0.5 × 0 + 3 = 3. Paso 2: 0.5 × 3 + 3 = 4.5.

*Tu turno:* el paso 3, luego los decimales, luego dónde se estabiliza v.

> **Pista.** Empujón = η × pendiente. En cada paso: conserva γ de la v anterior y luego suma el empujón. Cuenta en diezmilésimas para evitar decimales largos.

Compruébalo en vivo: [Misión 1, "Las primeras tres velocidades"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=1), [Misión 4, "Pon a prueba lo aprendido 1: un camino más empinado"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=4). En código: [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb).

**2. Predice primero.** El mismo tipo de tramo plano, pero ahora la pendiente es 0.005, η = 0.02 y γ = 0.8, así que el empujón es 0.0001 (una diezmilésima). Antes de calcular, adivina: a velocidad máxima, ¿la pelota avanzará 2 veces, 5 veces u 8 veces el paso del caminante? Anota tu adivinanza. Luego encuentra v para los pasos 1 a 4 (en diezmilésimas) y la velocidad máxima, y comprueba tu adivinanza.

> **Pista.** Adivina primero. A velocidad máxima, la parte conservada más el empujón le devuelve v. Luego calcula v para los pasos 1 a 4 y compárala con empujón ÷ (1 − γ).

Compruébalo en vivo: [Misión 2, "Velocidad máxima"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=2). En código: [notebook, paso 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb), [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb).

**3. ¿Cuántos pasos?** En el tramo plano del problema 2, el caminante necesita 10,000 pasos para cubrir una distancia de 1. ¿Más o menos cuántos pasos necesita la pelota? (Ignora los pasos que gasta en agarrar velocidad.) La cuenta exacta, con esos pasos incluidos, es 2,004. ¿Por qué es un poco más grande que tu respuesta?

> **Pista.** La velocidad máxima te dice cuánto avanza la pelota por paso. Distancia ÷ distancia por paso = pasos.

Compruébalo en vivo: [Misión 3, "La carrera"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=3). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb).

**4. El valle.** La pérdida es z², así que la pendiente es 2z. Toma η = 1/4, γ = 1/4 y empieza en z = 1, así que el empujón es ½ z. Encuentra v y z para los pasos 1 a 4 con fracciones exactas. Compara con el caminante (γ = 0), cuya z va 1/2, 1/4, 1/8, 1/16. ¿La pelota cruza el fondo, y cuándo?

> **Pista.** Deja las fracciones como fracciones. v ← γ·v + empujón, con empujón = ½ z. Luego z ← z − v. Un paso a la vez.

Compruébalo en vivo: [Misión 1, "Pasar del fondo"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#valley&m=1), [Misión 2, "Seguir de largo"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#valley&m=2). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb), [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb).

**5. El punto silla y la cresta.** La pérdida es z₁² − z₂². La pendiente para z₂ es −2z₂. Toma η = 0.1, γ = 0.5 y empieza en (1, 0.01). Cuenta z₂ en centésimas, así que empieza en 1.

- a) ¿Cuál es el empujón para z₂? Encuentra v y z₂ para tres pasos. Compara con el caminante, cuya z₂ se multiplica por 1.2 en cada paso.
- b) Ahora empieza justo en la cresta, z₂ = 0. Encuentra v y z₂ para los primeros pasos.

> **Pista.** Para z₂ el empujón es −0.2 z₂ (la pendiente lleva un signo menos). En la cresta, pregúntate cuál es el empujón.

Compruébalo en vivo: [Misión 3, "Justo en la cresta"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#saddle&m=3). En código: [notebook, paso 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb), [notebook, paso 15](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb).

### Reto: problemas 6 y 7 (unos 15 minutos más)

**6. El tazón alargado.** La pérdida es z₁² + 25z₂², y el inicio es (1, 1). Toma η = 0.04 y γ = 1/4.

- a) La perilla empinada z₂: la pendiente es 50z₂, así que ¿cuál es el empujón? ¿Qué hace el caminante (γ = 0) con esta η? Luego encuentra v y z₂ para cuatro pasos de la pelota con fracciones exactas.
- b) La perilla suave z₁: la pendiente es 2z₁, así que ¿cuál es el empujón? Encuentra v y z₁ para dos pasos.

> **Pista.** Para la perilla empinada el empujón es 2 z₂. Conserva γ de la v anterior, suma el empujón nuevo y luego muévete. Usa fracciones.

Compruébalo en vivo: [Misión 1, "El paso tres, tu turno"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#stretched-bowl&m=1). En código: [notebook, paso 10](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb), [notebook, paso 12](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb).

**7. Encuentra el error.** Dana usa el valle del problema 4 (pérdida z², η = 1/4, inicio en z = 1). Escribe:

> γ = 1/4 conserva una cuarta parte de la velocidad. Una γ más grande conserva más, así que γ = 3/4 será más rápida y se quedará en el fondo. Voy a subir γ.

Resuelve cuatro pasos con γ = 3/4. Compara z después de cuatro pasos con la de γ = 1/4 del problema 4. ¿Qué falló en el razonamiento de Dana?

> **Pista.** Repite los cuatro pasos del problema 4 con γ = 3/4 en lugar de 1/4. Compara dónde termina z.

Compruébalo en vivo: [Misión 4, "El error fácil"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#valley&m=4). En código: [notebook, paso 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb).

### De episodios anteriores

**8. Un tramo plano (del episodio 11).** La pendiente es 0.002 en todos lados y η = 0.05. Un caminante (sin momentum, o impulso) da pasos de η × pendiente.
- a) ¿Qué tan largo es un paso?
- b) ¿Cuántos pasos toma una distancia de 1?
- c) ¿Qué pasa si reduces η a la mitad?

> **Pista.** Un paso es η × pendiente. Distancia ÷ paso = número de pasos.

### Para profesionales (opcional)

**9. ¿Qué tan largo es el arranque?** Con γ = 0.99 la velocidad máxima es de 100 empujones. Pero la pelota tiene que acumularla: con un empujón constante, v después de n pasos es empujón × (1 − 0.99ⁿ) ÷ 0.01.
- a) ¿Qué fracción de la velocidad máxima alcanza v después de 100 pasos? (0.99¹⁰⁰ = 0.366.)
- b) ¿Cuántos pasos pasan hasta que v llega al 90% de la velocidad máxima? (ln 0.1 = −2.303 y ln 0.99 = −0.01005.)
- c) ¿Qué dice esto de subir γ a 0.99?

> **Pista.** La fracción de la velocidad máxima después de n pasos es 1 − 0.99ⁿ.

Compruébalo en vivo: [Misión 6, "¿La velocidad se estabiliza?"](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=6). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb).

## Respuestas

**1. La pelota en un tramo plano.**
El empujón es 0.1 × 0.003 = 0.0003, que son **3** diezmilésimas. v empieza en 0.

- Paso 1: la mitad de 0 es 0; suma 3. v = **3** (0.0003).
- Paso 2: la mitad de 3 es 1.5; suma 3. v = **4.5** (0.00045).
- Paso 3: la mitad de 4.5 es 2.25; suma 3. v = **5.25** (0.000525).

Se estabiliza donde la mitad de v es igual al empujón: v ÷ 2 = 3, así que v = **6** (0.0006), el doble del paso del caminante. Comprobación: empujón ÷ (1 − γ) = 3 ÷ 0.5 = 6.

**2. Predice primero.**
El empujón es 1 diezmilésima, γ = 0.8.

- Paso 1: 0.8 × 0 + 1 = **1**.
- Paso 2: 0.8 × 1 + 1 = **1.8**.
- Paso 3: 0.8 × 1.8 + 1 = 1.44 + 1 = **2.44**.
- Paso 4: 0.8 × 2.44 + 1 = 1.952 + 1 = **2.952**.

Sigue creciendo, pero cada vez menos. La velocidad máxima es empujón ÷ (1 − γ) = 1 ÷ 0.2 = **5**, así que la respuesta a la adivinanza es 5 veces el paso del caminante. **Adivinanza equivocada común:** 2 veces. **La creencia detrás:** una pelota que recuerda el 80% de su último paso solo le suma un poco al paso del caminante. Pero la memoria se acumula en cada paso, no una sola vez, así que la velocidad sigue creciendo hasta que el 80% conservado y el empujón se equilibran. Comprobación: 0.8 × 5 + 1 = 5. Con v = 5, se pierde una quinta parte de v (1) y el empujón (1) la repone.

**3. ¿Cuántos pasos?**
A velocidad máxima la pelota avanza 5 diezmilésimas = 0.0005 por paso. Una distancia de 1 toma 1 ÷ 0.0005 = **2,000** pasos, más o menos una quinta parte de los 10,000 del caminante. La cuenta exacta, 2,004, es un poco más grande porque la pelota empieza con v = 0 y gasta los primeros pasos por debajo de la velocidad máxima, así que se atrasa un poco. (Con γ = 0.9, el número del video es 1,009 contra 1,000 por la misma razón.)

**4. El valle.**
El empujón es ¼ × 2z = ½ z.

- Paso 1: conserva ¼ × 0 = 0; empujón ½ × 1 = ½. v = **1/2**, z = 1 − 1/2 = **1/2**.
- Paso 2: conserva ¼ × ½ = 1/8; empujón ½ × ½ = 1/4. v = 1/8 + 1/4 = **3/8**, z = 1/2 − 3/8 = **1/8**.
- Paso 3: conserva ¼ × 3/8 = 3/32; empujón ½ × 1/8 = 1/16 = 2/32. v = **5/32**, z = 1/8 − 5/32 = 4/32 − 5/32 = **−1/32**.
- Paso 4: conserva ¼ × 5/32 = 5/128; empujón ½ × (−1/32) = −1/64 = −2/128. v = **3/128**, z = −1/32 − 3/128 = −4/128 − 3/128 = **−7/128**.

El caminante va en 1/2, 1/4, 1/8, 1/16. Después del paso 2 la pelota va adelante (1/8 contra 1/4). En el paso 3 la pelota cruza el fondo, hasta −1/32: la pendiente es chica ahí, pero v no es cero. Sigue de largo un poquito.

**5. El punto silla y la cresta.**
- a) El empujón es 0.1 × (−2z₂) = −0.2 z₂.
  - Paso 1: v = 0.5 × 0 + (−0.2 × 1) = **−0.2**, z₂ = 1 − (−0.2) = **1.2**.
  - Paso 2: conserva 0.5 × (−0.2) = −0.1; empujón −0.2 × 1.2 = −0.24. v = **−0.34**, z₂ = 1.2 + 0.34 = **1.54**.
  - Paso 3: conserva −0.17; empujón −0.2 × 1.54 = −0.308. v = **−0.478**, z₂ = 1.54 + 0.478 = **2.018**.

El caminante, multiplicando por 1.2: 1.2, 1.44, 1.728. Después de tres pasos la pelota está en 2.018, adelante del 1.728 del caminante. En una cuesta el empujón crece en cada paso, y la pelota conserva parte de cada uno.

- b) En la cresta z₂ = 0: la pendiente es 0, así que el empujón es 0, y v = 0.5 × 0 + 0 = **0**. z₂ = 0 − 0 = **0**. Se queda en 0 para siempre. Pendiente cero, velocidad cero, nada que conservar. El momentum no puede sacar un punto de una cresta exacta. Todavía hace falta un empujoncito, como el ruido del episodio 10.

**6. El tazón alargado.**
- a) El empujón es 0.04 × 50 z₂ = **2 z₂**. El caminante tiene aquí un factor de 1 − 2 = −1, así que rebota +1, −1, +1, −1 para siempre. La pelota:
  - Paso 1: v = 2 × 1 = **2**, z₂ = 1 − 2 = **−1**.
  - Paso 2: conserva ¼ × 2 = 1/2; empujón 2 × (−1) = −2. v = **−3/2**, z₂ = −1 + 3/2 = **1/2**.
  - Paso 3: conserva ¼ × (−3/2) = −3/8; empujón 2 × ½ = 1. v = **5/8**, z₂ = 1/2 − 5/8 = **−1/8**.
  - Paso 4: conserva ¼ × 5/8 = 5/32; empujón 2 × (−1/8) = −1/4 = −8/32. v = **−3/32**, z₂ = −1/8 + 3/32 = **−1/32**.

Los vaivenes se achican: 1, 1/2, 1/8, 1/32. Cada vez que el empujón cambia de dirección, la parte conservada trabaja en su contra.

- b) El empujón es 0.04 × 2 z₁ = **0.08 z₁**.
  - Paso 1: v = 0.08 × 1 = **0.08**, z₁ = 1 − 0.08 = **0.92**.
  - Paso 2: conserva ¼ × 0.08 = 0.02; empujón 0.08 × 0.92 = 0.0736. v = **0.0936**, z₁ = 0.92 − 0.0936 = **0.8264**.

En la perilla suave el empujón sigue apuntando hacia el mismo lado, así que v crece, como en el tramo plano (0.08, luego 0.0936).

**7. Encuentra el error.**
Para γ = 3/4 (empujón ½ z):

- Paso 1: v = **1/2**, z = **1/2**.
- Paso 2: conserva ¾ × ½ = 3/8; empujón 1/4. v = 5/8, z = 1/2 − 5/8 = **−1/8**.
- Paso 3: conserva ¾ × 5/8 = 15/32; empujón ½ × (−1/8) = −1/16 = −2/32. v = 13/32, z = −1/8 − 13/32 = **−17/32**.
- Paso 4: conserva ¾ × 13/32 = 39/128; empujón ½ × (−17/32) = −17/64 = −34/128. v = 5/128, z = −17/32 − 5/128 = **−73/128**.

Después de cuatro pasos, γ = 3/4 está en −73/128 ≈ −0.57. γ = 1/4 estaba en −7/128 ≈ −0.055. La γ más grande queda unas diez veces más lejos del fondo, y del otro lado. Más memoria significa pasarse más. El error es subir γ porque más suena a más rápido. La γ correcta depende del terreno.

**8. Un tramo plano (del episodio 11).**
- a) 0.05 × 0.002 = **0.0001**.
- b) 1 ÷ 0.0001 = **10,000** pasos.
- c) Con η = 0.025 un paso es 0.00005, así que toma **20,000** pasos. Reducir η a la mitad duplica la espera.

**9. ¿Qué tan largo es el arranque?**
- a) 1 − 0.366 = 0.634, así que más o menos el **63%** de la velocidad máxima.
- b) Necesitamos 0.99ⁿ ≤ 0.1, así que n ≥ 2.303 ÷ 0.01005 ≈ 229.1. El primer paso entero es el **230**.
- c) Una γ más grande significa una velocidad máxima más alta, pero también un arranque largo (cientos de pasos), y en una curva significa pasarse mucho del fondo, como muestra el problema 7. Más memoria no sale gratis.
