# Episodio 7, práctica: La pérdida, a mano

**Necesitas:** lápiz y papel. Sin calculadora: todos los logaritmos que vas a usar están en las tablas de abajo. **Tiempo:** los problemas básicos (1 a 5) toman unos 20 minutos, y los de reto (6 a 8), unos 15 más. Los problemas 9 y 10 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video (en inglés)](https://youtu.be/ia7aFhn_20k) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Aquí los logaritmos son naturales, así que la sorpresa −ln p está en nats. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

| Número | 2 | 3 | 5 | 10 |
|---|:--:|:--:|:--:|:--:|
| Su ln | 0.693 | 1.099 | 1.609 | 2.303 |

| p | 0.25 | 0.50 | 0.64 |
|---|:--:|:--:|:--:|
| −ln p | 1.386 | 0.693 | 0.446 |

Las probabilidades de palabras que vienen abajo son inventadas para practicar, igual que los números ilustrativos del video.

## Problema 0: resuelto para ti

**La pregunta.** Después de "El gato se sentó en el", un modelo le da a la palabra observada, "tapete", una probabilidad de 0.30. Una segunda palabra observada recibe 0.60. Encuentra la pérdida sobre estas dos palabras y la perplejidad. (Números del episodio. Usa ln 2 = 0.693, ln 3 = 1.099 y ln 10 = 2.303.)

**Paso 1: la sorpresa de tapete.** −ln 0.30 = ln 10 − ln 3 = 2.303 − 1.099 = **1.204 nats**.

**Paso 2: la sorpresa de la segunda palabra.** −ln 0.60 = ln 10 − ln 6, y ln 6 = ln 2 + ln 3 = 1.792. Entonces 2.303 − 1.792 = **0.511 nats**.

**Paso 3: la pérdida es la media.** (1.204 + 0.511) ÷ 2 = 1.715 ÷ 2 = **0.857 nats**.

**Paso 4: la perplejidad.** e<sup>0.857</sup> = **2.36**.

## Problemas

### Básicos: problemas 1 a 5 (unos 20 minutos)

**1. Inferencia.** Resuelto a la mitad: el primer paso ya está hecho. Un modelo es ŷ = Wu + β, con sus perillas en W = 2 y β = −1. Llega una entrada nueva: u = 4.
- a) ¿Qué da el modelo? *Ya resuelto:* W × u = 2 × 4 = 8. *Tu turno:* ahora suma β.
- b) ¿Esto es entrenamiento o inferencia? ¿Cambió W o β?

> **Pista.** Pon u en ŷ = Wu + β con las perillas como están. El entrenamiento cambiaría las perillas: pregúntate si algo cambió.

En código: [notebook, parte 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb).

**2. Error cuadrático medio, recta A.** Tres puntos (u, y): (1, 1), (2, 2), (3, 6), así que N = 3. La recta A es W = 2, β = −1. Haz una tabla con la predicción ŷ, el error y − ŷ y su cuadrado para cada punto. Suma los cuadrados y divide entre N. ¿Cuál es el MSE?

> **Pista.** Haz una tabla: predicción, error y − ŷ, cuadrado. El MSE es la media de los cuadrados.

Compruébalo en vivo: [Misión 2, "La recta A, a mano"](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=2). En código: [notebook, paso 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb).

**3. Recta B.** Los mismos puntos. La recta B es W = 2.5, β = −2. Haz la misma tabla. ¿Cuál es su MSE? ¿Qué recta es mejor, la A o la B? Fíjate por cuántos puntos pasa exactamente cada recta.

> **Pista.** La misma tabla, con la recta nueva. Cuenta por cuántos puntos pasa exactamente cada recta y luego compara los dos MSE.

Compruébalo en vivo: [Misión 3, "¿Qué recta es mejor?"](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=3). En código: [notebook, paso 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb), [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb).

**4. ¿Algo le gana a la recta B?** La recta B es el ajuste de mínimos cuadrados para estos puntos. Prueba la recta C, W = 2.5, β = −1.5. Encuentra su MSE. ¿Le gana a la recta B?

> **Pista.** Otra vez la misma tabla, ahora para la recta C. Compara su MSE con el de la recta B.

Compruébalo en vivo: [Misión 5, "La recta C"](https://kinvecta.github.io/how-llms-work/es/07/playground.html#squares&m=5). En código: [notebook, paso 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb).

**5. La entropía cruzada se reduce a un término.** Después de un inicio de frase, un modelo les da a cuatro palabras estas probabilidades: azul 0.50, rojo 0.20, verde 0.20, otro 0.10. La palabra observada es "rojo", así que el objetivo es one-hot: 1 para rojo y 0 para las demás.

- a) Escribe la entropía cruzada −Σ q ln p como cuatro términos y tacha los que desaparecen.
- b) Encuentra el valor en nats. Usa ln 5 de la tabla.

> **Pista.** Solo sobrevive el término cuyo objetivo es 1. ¿Qué palabra es, y qué probabilidad recibió?

Compruébalo en vivo: [Misión 1, "Un término, a mano"](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=1). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb).

### Reto: problemas 6 a 8 (unos 15 minutos más)

**6. La pérdida para palabras, y la perplejidad.** Un lote tiene dos palabras observadas. El modelo les dio una probabilidad de 0.25 y de 0.64.

- a) Encuentra la sorpresa de cada palabra con la tabla.
- b) Encuentra la pérdida, la media de las dos sorpresas.
- c) La perplejidad es e elevado a la pérdida. Te damos e<sup>0.916</sup> ≈ 2.50. Compruébalo de otra forma: la perplejidad debe ser igual a 1 ÷ √(0.25 × 0.64).

> **Pista.** Encuentra la sorpresa de cada palabra con la tabla y luego promédialas. Para (c), el otro camino es 1 ÷ √(p₁ × p₂).

Compruébalo en vivo: [Misión 2, "Un término no es la pérdida"](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=2), [Misión 3, "Perplejidad"](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=3). En código: [notebook, paso 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb).

**7. Predice primero.** Ahora el modelo cambia. La probabilidad de la primera palabra sube de 0.25 a 0.50, y la de la segunda baja de 0.64 a 0.50. Una palabra mejoró y otra empeoró. Antes de calcular, predice: ¿la pérdida sube, baja o se queda igual? Luego calcula la nueva pérdida y compárala con tu respuesta del problema 6(b).

> **Pista.** Piensa en la forma de −ln p: es empinada cuando p es chica. Predice primero y luego calcula la nueva pérdida.

Compruébalo en vivo: [Misión 4, "Sube un término"](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=4). En código: [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb).

**8. Encuentra el error.** Alguien que está aprendiendo dice:

> La primera opción del modelo fue piso, con 0.60, y piso fue la palabra observada. El modelo acertó, así que no hay nada que castigar. La pérdida para esta palabra es 0.

¿Qué está mal? Encuentra el valor real. (Puedes sacar −ln 0.60 de la tabla: es ln 10 − ln 6, y ln 6 = ln 2 + ln 3.)

> **Pista.** La pérdida de una palabra es su sorpresa, −ln p. Pregúntate qué probabilidad hace que −ln p sea exactamente cero, y si 0.60 es esa.

Compruébalo en vivo: [Misión 5, "Acierta, y aun así paga"](https://kinvecta.github.io/how-llms-work/es/07/playground.html#words&m=5). En código: [notebook, paso 10](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb).

### De episodios anteriores

**9. Otra vez la perplejidad (del episodio 4).** Un modelo les dio a dos tokens observados las probabilidades 0.20 y 0.05.
- a) Encuentra la sorpresa promedio. (ln 2 = 0.693, ln 5 = 1.609, ln 10 = 2.303, y 0.05 = 1/20.)
- b) Encuentra la perplejidad. Compruébala con 1 ÷ √(0.20 × 0.05).
- c) ¿Cómo llama el episodio 7 a esa sorpresa promedio?

> **Pista.** −ln 0.20 = ln 5. Y −ln 0.05 = ln 20 = ln 2 + ln 10.

### Para profesionales (opcional)

**10. ¿Qué significa un número de pérdida?** GPT-2 small tiene un vocabulario de 50,257 tokens (episodio 1). Un modelo que no sabe nada le da a cada token la misma probabilidad.
- a) ¿Qué probabilidad recibe cada token, y qué pérdida (sorpresa media) obtiene ese modelo? Usa ln 50,257 = 10.825.
- b) ¿Cuál es su perplejidad?
- c) Tu registro de entrenamiento muestra una pérdida de 2.10 nats por token. ¿Qué perplejidad es esa, y qué te dice al lado del inciso (b)? (e<sup>2.10</sup> = 8.17.)

> **Pista.** Un modelo que no sabe nada le da a cada uno de los 50,257 tokens la probabilidad 1/50,257. La sorpresa es −ln p, y la perplejidad es e elevado a la pérdida.

## Respuestas

**1. Inferencia.**
ŷ = 2 × 4 − 1 = 8 − 1 = **7**. Esto es **inferencia**: el modelo se corre con sus perillas fijas. Ni W ni β cambiaron. El entrenamiento es lo que cambia las perillas, para que la pérdida sea chica.

**2. Error cuadrático medio, recta A.**
Recta A: ŷ = 2u − 1.

| u | y | Predicción ŷ | Error y − ŷ | Cuadrado |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 1 | 2 × 1 − 1 = 1 | 0 | 0 |
| 2 | 2 | 2 × 2 − 1 = 3 | 2 − 3 = −1 | 1 |
| 3 | 6 | 2 × 3 − 1 = 5 | 6 − 5 = 1 | 1 |

Suma de los cuadrados: 0 + 1 + 1 = 2. Divide entre N = 3: **MSE = 2/3 ≈ 0.667**.

**3. Recta B.**
Recta B: ŷ = 2.5u − 2.

| u | y | Predicción ŷ | Error y − ŷ | Cuadrado |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 1 | 2.5 − 2 = 0.5 | 0.5 | 0.25 |
| 2 | 2 | 5 − 2 = 3 | −1 | 1 |
| 3 | 6 | 7.5 − 2 = 5.5 | 0.5 | 0.25 |

Suma de los cuadrados: 0.25 + 1 + 0.25 = 1.5. Divide entre 3: **MSE = 0.5**. La recta B es mejor. La recta A pasa exactamente por un punto y la recta B por ninguno, y aun así la recta B tiene la pérdida más chica. La recta A paga 1 + 1 = 2 por sus dos errores de 1. La recta B tiene un error de 1 y dos errores de 0.5, y un error de 0.5 cuesta solo 0.25 ya elevado al cuadrado. Lo que cuenta no es pasar exactamente por los puntos, sino el total de los cuadrados.

**4. ¿Algo le gana a la recta B?**
La recta C, ŷ = 2.5u − 1.5, predice 1, 3.5 y 6. Errores: 0, −1.5, 0. Cuadrados: 0, 2.25, 0. Suma 2.25. Divide entre 3: **MSE = 0.75**. Es peor que el 0.5 de la recta B. Ningún otro par de W y β lo hace mejor que la recta B, porque es el ajuste de mínimos cuadrados.

**5. La entropía cruzada se reduce a un término.**
- a) −(0 · ln 0.50 + 1 · ln 0.20 + 0 · ln 0.20 + 0 · ln 0.10). Tres términos se multiplican por cero y desaparecen, así que solo queda −ln 0.20.
- b) −ln 0.20 = ln 5 (porque 0.20 = 1/5) = **1.609 nats**. Es la sorpresa de la palabra observada. Solo importa la probabilidad de la palabra que de verdad llegó después.

**6. La pérdida para palabras, y la perplejidad.**
- a) −ln 0.25 = **1.386**. −ln 0.64 = **0.446**.
- b) Pérdida = (1.386 + 0.446) ÷ 2 = 1.832 ÷ 2 = **0.916 nats**.
- c) Perplejidad = e<sup>0.916</sup> ≈ **2.50**. Comprobación: 0.25 × 0.64 = 0.16, √0.16 = 0.4, y 1 ÷ 0.4 = **2.50**. Igual.

**7. Predice primero.**
**Baja**. **La intuición equivocada más común:** la pérdida se queda igual, o sube, porque una palabra mejoró y otra empeoró. **La creencia que hay detrás:** los dos cambios se cancelan, como si ganar y perder probabilidad costara lo mismo. No cuesta lo mismo: −ln p es empinada cuando p es chica, así que lo que gana la primera palabra pesa más que lo que pierde la segunda. Sorpresas nuevas: −ln 0.50 = 0.693 para las dos palabras. Pérdida = (0.693 + 0.693) ÷ 2 = **0.693 nats**, por debajo de 0.916, así que la pérdida **bajó**. La sorpresa de la primera palabra bajó 1.386 − 0.693 = 0.693; la de la segunda subió solo 0.693 − 0.446 = 0.247.

**8. Encuentra el error.**
La pérdida es un castigo que el entrenamiento empuja hacia abajo. No es un conteo de respuestas equivocadas. Aunque el modelo acierte, cualquier probabilidad menor que 1 en la palabra observada todavía paga. −ln 0.60 = ln 10 − ln 6 = 2.303 − (0.693 + 1.099) = 2.303 − 1.792 = **0.511 nats**. Solo una probabilidad de 1 en la palabra observada da una pérdida de 0.

**9. Otra vez la perplejidad (del episodio 4).**
- a) −ln 0.20 = ln 5 = 1.609. −ln 0.05 = ln 20 = 0.693 + 2.303 = 2.996. El promedio es (1.609 + 2.996) ÷ 2 = 4.605 ÷ 2 = **2.303 nats**.
- b) Perplejidad = e<sup>2.303</sup> = **10**. Comprobación: 0.20 × 0.05 = 0.01, √0.01 = 0.1, y 1 ÷ 0.1 = **10**. Igual.
- c) **La pérdida** (para palabras, en nats). La perplejidad es simplemente e elevado a la pérdida.

**10. ¿Qué significa un número de pérdida?**
- a) Cada token recibe **1/50,257**. Cada palabra paga −ln(1/50,257) = ln 50,257 = **10.825 nats**, así que la pérdida es 10.825.
- b) e<sup>10.825</sup> = **50,257**: la perplejidad de un modelo que no sabe nada es el tamaño del vocabulario.
- c) e<sup>2.10</sup> = **8.17**. El modelo entrenado tiene más o menos la misma duda que si eligiera entre 8 tokens igual de probables, en lugar de entre 50,257. Eso es lo que te dio el entrenamiento.
