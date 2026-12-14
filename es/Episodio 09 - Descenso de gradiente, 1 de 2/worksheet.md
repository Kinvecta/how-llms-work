# Episodio 9, práctica: Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano

**Necesitas:** lápiz y papel. Una calculadora ayuda con el problema 7. **Tiempo:** los problemas básicos (1 a 5) toman unos 20 minutos, y los de reto (6 y 7), unos 10 más. Los problemas 8 y 9 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video (en inglés)](https://youtu.be/9H0EDfR4wFo) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

- En el valle f(z) = κz², la pendiente es 2κz, así que un paso multiplica z por el factor **1 − 2ηκ**.
- La caminata converge exactamente cuando 0 < η < 1/κ, y llega al fondo en un paso con η = 1/(2κ).
- En un tazón con dos perillas, cada perilla tiene su propio factor. El tazón de esta hoja es f = z₁² + 3z₂²: el gradiente es (2z₁, 6z₂), así que los factores son 1 − 2η y 1 − 6η.

## Problema 0: resuelto para ti

**La pregunta.** El valle es f(z) = z² (así que κ = 1). Empieza en z = 1 con η = 0.1. Encuentra el factor y z después de los pasos 1, 2 y 3. ¿La caminata converge? (Números del episodio.)

**Paso 1: el factor.** 1 − 2ηκ = 1 − 2 × 0.1 × 1 = 1 − 0.2 = **0.8**.

**Paso 2: los pasos.** Cada paso multiplica z por 0.8. Paso 1: 1 × 0.8 = **0.8**. Paso 2: 0.8 × 0.8 = **0.64**. Paso 3: 0.64 × 0.8 = **0.512**.

**Paso 3: ¿converge?** La regla es 0 < η < 1/κ. Aquí 1/κ = 1, y 0.1 está entre 0 y 1. Sí: se desliza hacia el fondo desde un lado, despacio, conservando el 80% de la distancia en cada paso.

## Problemas

### Básicos: problemas 1 a 5 (unos 20 minutos)

**1. Deslizarse hacia el fondo.** Resuelto a la mitad: el factor y el paso 1 ya están hechos. Toma el valle f(z) = z² (así que κ = 1) con η = 0.2, empezando en z = 2. ¿Cuál es el factor? ¿Cuánto vale z después de los pasos 1, 2 y 3?

*Ya resuelto:* el factor es 1 − 2ηκ = 1 − 2 × 0.2 × 1 = 1 − 0.4 = 0.6, y el paso 1 da 2 × 0.6 = 1.2.

*Tu turno:* encuentra z después de los pasos 2 y 3 multiplicando otra vez por el factor. Luego di cómo avanza la caminata: ¿desde un lado, o saltando de un lado a otro?

> **Pista.** Cada paso multiplica z por el factor 1 − 2ηκ. Haz la multiplicación tres veces.

Compruébalo en vivo: [Misión 1, "Tres pasos, a mano"](https://kinvecta.github.io/how-llms-work/es/09/playground.html#valley&m=1). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb).

**2. Salta y se achica.** Toma el valle f(z) = 5z² (κ = 5) con η = 0.15, empezando en z = 4. ¿Cuál es el factor? ¿Cuánto vale z después de los pasos 1, 2 y 3? ¿Converge? Comprueba tu respuesta con la regla 0 < η < 1/κ.

> **Pista.** Encuentra primero el factor. Un factor negativo significa que el caminante salta al otro lado en cada paso. Luego revisa la regla 0 < η < 1/κ.

En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb).

**3. Las zonas.** Toma el valle f(z) = 2z² (κ = 2).

- a) ¿Cuál es el rango de η en el que converge, y qué η llega al fondo en un paso?
- b) Para cada η = 0.1, 0.25, 0.4, 0.5 y 0.6, encuentra el factor y di qué pasa: se desliza hacia el fondo, llega en un paso, salta y se achica, rebota para siempre o se dispara.

> **Pista.** Para (a), usa 0 < η < 1/κ y η = 1/(2κ). Para (b), encuentra 1 − 4η con cada η y fíjate en su tamaño y en su signo.

Compruébalo en vivo: [Misión 3, "Que rebote para siempre"](https://kinvecta.github.io/how-llms-work/es/09/playground.html#valley&m=3). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb), [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb).

**4. Predice primero.** En el valle f(z) = z² (κ = 1), empieza en z = 1 y cuenta los pasos hasta quedar a menos de 0.01 del fondo. Antes de calcular, adivina: ¿cuál es más rápida, η = 0.4 o η = 0.6? Anota tu apuesta. Luego encuentra el factor de cada una y cuenta los pasos de las dos.

> **Pista.** Encuentra el factor de cada η. Luego cuenta los pasos hasta que el tamaño de z baje de 0.01. ¿Qué importa del factor: su signo o su tamaño?

Compruébalo en vivo: [Misión 3, "El menor número de pasos"](https://kinvecta.github.io/how-llms-work/es/09/playground.html#four-walkers&m=3). En código: [notebook, paso 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb).

**5. Dos perillas.** Toma el tazón f = z₁² + 3z₂², con inicio (1, 1), así que la altura es 1 + 3 = 4. Con η = 0.1, encuentra los dos factores. Luego encuentra (z₁, z₂) y la altura después del paso 1 y después del paso 2.

> **Pista.** Cada perilla tiene su propio factor: 1 − 2η para z₁ y 1 − 6η para z₂. Aplica cada uno a su propia perilla y luego mete las dos en la altura.

Compruébalo en vivo: [Misión 1, "El límite de velocidad"](https://kinvecta.github.io/how-llms-work/es/09/playground.html#bowl&m=1). En código: [notebook, paso 9](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb).

### Reto: problemas 6 y 7 (unos 10 minutos más)

**6. El mejor paso para repetir.** En el mismo tazón f = z₁² + 3z₂², el mejor paso para repetir hace que los dos factores tengan el mismo tamaño, uno con el signo contrario del otro. Iguala 1 − 2η = −(1 − 6η) y despeja η. Luego, desde (1, 1), encuentra la altura después de los pasos 1, 2 y 3. ¿Qué hace la altura en cada paso?

> **Pista.** Iguala 1 − 2η = −(1 − 6η) y despeja η. Luego usa los dos factores en las dos perillas.

Compruébalo en vivo: [Misión 3, "El mejor paso para repetir"](https://kinvecta.github.io/how-llms-work/es/09/playground.html#bowl&m=3). En código: [notebook, paso 12](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb).

**7. Encuentra el error.** Sam trabaja en el tazón f = z₁² + 3z₂², empezando en (1, 0.5), con η = 0.4. Sam escribe:

> Paso 1: z₁ = 1 − 0.4 × 2 = 0.2, z₂ = 0.5 − 0.4 × 3 = −0.7. La altura bajó de 1.75 a 1.51. Bajó, así que η = 0.4 es una buena tasa de aprendizaje y la voy a usar.

Revisa el paso 1 de Sam. Luego da los pasos 2 y 3. ¿Qué falló en el razonamiento de Sam?

> **Pista.** Revisa el paso 1 de Sam y luego da dos pasos más. Fíjate en el tamaño del factor de cada perilla.

Compruébalo en vivo: [Misión 2, "Rompe solo una perilla"](https://kinvecta.github.io/how-llms-work/es/09/playground.html#bowl&m=2). En código: [notebook, paso 11](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb).

### De episodios anteriores

**8. Un paso de gradiente (del episodio 6).** En el tazón f = z₁² + 2z₂², párate en (2, 1) y da un paso de gradiente con η = 0.1.
- a) Encuentra el gradiente, el punto nuevo y la altura nueva.
- b) El episodio 9 dice que z₁ se multiplica por 1 − 2η y z₂ por 1 − 4η en cada paso. Comprueba que esos factores dan el mismo punto nuevo.

> **Pista.** El gradiente es (2z₁, 4z₂). El punto nuevo es el inicio menos η por el gradiente.

### Para profesionales (opcional)

**9. ¿Qué tan lento es un tazón alargado?** En el tazón alargado f = z₁² + 50z₂² los factores son 1 − 2η y 1 − 100η. El mejor paso para repetir los hace del mismo tamaño: η = 1/51.
- a) Encuentra los dos factores con η = 1/51.
- b) Empieza desde z = 1 en cada perilla. ¿Cuántos pasos hacen falta hasta que las dos queden a menos de 0.01 del fondo? (ln 0.01 = −4.605 y ln(49/51) = −0.0400.)
- c) El tazón z₁² + 2z₂² tiene como mejor paso η = 1/3, así que los dos factores tienen tamaño 1/3. ¿Cuántos pasos necesita? ¿Qué dicen las dos respuestas juntas?

> **Pista.** En cada paso, las dos perillas se multiplican por un factor del mismo tamaño. Encuentra el primer paso k con (tamaño)ᵏ por debajo de 0.01.

Compruébalo en vivo: [Misión 3, "Todavía lento"](https://kinvecta.github.io/how-llms-work/es/09/playground.html#stretched&m=3). En código: [notebook, paso 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb).

## Respuestas

**1. Deslizarse hacia el fondo.**
El factor es 1 − 2 × 0.2 × 1 = 1 − 0.4 = **0.6**. Cada paso conserva el 60% de la distancia. Desde z = 2: el paso 1 da 2 × 0.6 = **1.2**, el paso 2 da 1.2 × 0.6 = **0.72**, el paso 3 da 0.72 × 0.6 = **0.432**. Se desliza hacia el fondo desde un lado.

**2. Salta y se achica.**
El factor es 1 − 2 × 0.15 × 5 = 1 − 1.5 = **−0.5**. Desde z = 4: el paso 1 da 4 × (−0.5) = **−2**, el paso 2 da **1**, el paso 3 da **−0.5**. Salta de un lado a otro, y cada salto es la mitad del anterior. Converge. Comprobación: 1/κ = 1/5 = 0.2, y 0.15 está entre 0 y 0.2. Sí.

**3. Las zonas.**
- a) κ = 2, así que converge con 0 < η < 1/2. Llega al fondo en un paso con η = 1/(2κ) = 1/4 = 0.25.
- b) El factor es 1 − 2η × 2 = 1 − 4η.
  - η = 0.1: 1 − 0.4 = **0.6**, se desliza hacia el fondo.
  - η = 0.25: 1 − 1 = **0**, llega en un paso.
  - η = 0.4: 1 − 1.6 = **−0.6**, salta y se achica (entre 0.25 y 0.5).
  - η = 0.5: 1 − 2 = **−1**, rebota para siempre.
  - η = 0.6: 1 − 2.4 = **−1.4**, se dispara (cada salto es 1.4 veces más grande).

**4. Predice primero.**
**La intuición equivocada más común:** 0.6 es más lenta. **La creencia que hay detrás:** un paso más grande rebota de un lado a otro, así que debe tardar más en converger. Aquí está la comprobación.

- η = 0.4: factor 1 − 0.8 = **0.2**. Desde z = 1: 0.2, luego 0.04, luego 0.008. El paso 3 es el primero dentro de 0.01. **3 pasos.**
- η = 0.6: factor 1 − 1.2 = **−0.2**. Desde z = 1: −0.2, luego 0.04, luego −0.008. Otra vez el paso 3 es el primero dentro de 0.01. **3 pasos.**

Empatan. La rapidez depende del tamaño del factor, no de su signo: 0.2 y −0.2 tienen el mismo tamaño. La caminata de 0.6 salta de un lado a otro, pero se acerca igual de rápido.

**5. Dos perillas.**
Los factores son 1 − 2η = 1 − 0.2 = **0.8** para z₁, y 1 − 6η = 1 − 0.6 = **0.4** para z₂.

- Paso 1: (0.8, 0.4). Altura = 0.8² + 3 × 0.4² = 0.64 + 3 × 0.16 = 0.64 + 0.48 = **1.12**.
- Paso 2: (0.64, 0.16). Altura = 0.64² + 3 × 0.16² = 0.4096 + 3 × 0.0256 = 0.4096 + 0.0768 = **0.4864**.

La altura baja de 4 a 1.12 y a 0.4864.

**6. El mejor paso para repetir.**
1 − 2η = −1 + 6η, así que 2 = 8η, así que η = **1/4**. Entonces 1 − 2η = 1/2 y 1 − 6η = −1/2: los dos factores tienen tamaño 1/2. Desde (1, 1), altura 4:

- Paso 1: (1/2, −1/2). Altura = 1/4 + 3 × 1/4 = **1**.
- Paso 2: (1/4, 1/4). Altura = 1/16 + 3/16 = **1/4**.
- Paso 3: (1/8, −1/8). Altura = 1/64 + 3/64 = **1/16**.

La altura se divide entre 4 en cada paso (4, 1, 1/4, 1/16). El tamaño de cada perilla se reduce a la mitad, y la altura usa cuadrados, así que se reduce a la cuarta parte.

**7. Encuentra el error.**
El paso 1 de Sam está bien: la altura sí baja de 1.75 a 1.51. (Comprobación: al inicio 1 + 3 × 0.25 = 1.75. Después: 0.2² + 3 × 0.7² = 0.04 + 1.47 = 1.51.) El error es juzgar η por un solo paso. Los factores son 1 − 0.8 = 0.2 para z₁ y 1 − 2.4 = **−1.4** para z₂. La perilla empinada z₂ tiene un factor mayor que 1 en tamaño, así que se va a disparar.

- Paso 2: (0.04, 0.98). Altura = 0.04² + 3 × 0.98² = 0.0016 + 2.8812 = **2.8828**. Sube.
- Paso 3: (0.008, −1.372). Altura = 0.008² + 3 × 1.372² ≈ 0.0001 + 5.647 ≈ **5.65**. Sube otra vez.

Un paso puede bajar mientras los siguientes suben. Aquí el límite es 1/3, puesto por la perilla más empinada (κ = 3, así que 1/κ = 1/3), y 0.4 está por encima. Juzga una tasa de aprendizaje por sus factores, no por un solo paso.

**8. Un paso de gradiente (del episodio 6).**
- a) ∇f = (2 × 2, 4 × 1) = **(4, 4)**. El punto nuevo es (2 − 0.1 × 4, 1 − 0.1 × 4) = **(1.6, 0.6)**. La altura pasa de 2² + 2 × 1² = 6 a 1.6² + 2 × 0.6² = 2.56 + 0.72 = **3.28**.
- b) Los factores son 1 − 0.2 = 0.8 y 1 − 0.4 = 0.6. Así que z₁ queda en 2 × 0.8 = **1.6** y z₂ en 1 × 0.6 = **0.6**. El mismo punto. El paso del episodio 6 era el factor del episodio 9 desde el principio.

**9. ¿Qué tan lento es un tazón alargado?**
- a) 1 − 2/51 = 49/51 ≈ **0.961** para z₁, y 1 − 100/51 = −49/51 ≈ **−0.961** para z₂.
- b) Necesitamos (49/51)ᵏ < 0.01, así que k > 4.605 ÷ 0.0400 ≈ 115.1. El primer paso entero es el **116**. (El paso 115 deja 0.0100, apenas por encima de la línea.)
- c) (1/3)⁴ = 0.0123 todavía está por encima de 0.01, y (1/3)⁵ = 0.0041 está por debajo, así que necesita **5 pasos**. La misma idea, el mismo truco del mejor paso, 116 pasos contra 5: entre más alargado es el tazón, más lenta es la mejor caminata posible.
