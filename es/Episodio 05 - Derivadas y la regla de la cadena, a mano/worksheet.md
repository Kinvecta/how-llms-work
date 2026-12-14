# Episodio 5, práctica: Derivadas y la regla de la cadena, a mano

**Necesitas:** lápiz y papel. No necesitas calculadora. **Tiempo:** los problemas básicos (1 a 5) toman unos 20 minutos, y los de reto (6 a 8), unos 15 más. Los problemas 9 y 10 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video](https://youtu.be/_1gPsO11-Ek) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Aquí los logaritmos son naturales, así que la sorpresa −ln p está en nats. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

- Regla del cambio pequeño: f(z + Δ) ≈ f(z) + Δ · f′(z), buena para una Δ pequeña.
- Regla de la potencia: d/dz zⁿ = n zⁿ⁻¹, así que d/dz z² = 2z. La pendiente de un número solo, sin z, es 0.
- Pendiente de la sorpresa: d/dp (−ln p) = −1/p.
- Regla del cociente: (arriba ÷ abajo)′ = (arriba′ · abajo − arriba · abajo′) ÷ abajo². Y d/dz eᶻ = eᶻ.
- Regla de la cadena del cálculo: d/dz f(g(z)) = f′(g(z)) · g′(z).
- Valores de logaritmos que vas a necesitar:

| p | 0.50 | 0.52 | 0.90 |
|---|:--:|:--:|:--:|
| −ln p | 0.693 | 0.654 | 0.105 |

## Problema 0: resuelto para ti

**La pregunta.** Encuentra la pendiente de f(z) = z² en z = 3 por el camino lento, con pasos de 1, 0.1 y 0.01. Luego usa la regla de la potencia. ¿A qué se acercan las pendientes?

**Paso 1: el punto de partida.** f(3) = 9.

**Paso 2: un paso de 1.** El valor nuevo es 4² = 16. El cambio es 16 − 9 = 7. Pendiente: 7 ÷ 1 = **7**.

**Paso 3: un paso de 0.1.** El valor nuevo es 3.1² = 9.61. El cambio es 0.61. Pendiente: 0.61 ÷ 0.1 = **6.1**.

**Paso 4: un paso de 0.01.** El valor nuevo es 3.01² = 9.0601. El cambio es 0.0601. Pendiente: 0.0601 ÷ 0.01 = **6.01**.

**Paso 5: la regla de la potencia.** d/dz z² = 2z, y 2 × 3 = **6**. Cada pendiente por el camino lento es 6 más el paso (7, 6.1, 6.01), así que se acercan a 6.

## Problemas

### Básicos: problemas 1 a 5 (unos 20 minutos)

**1. Una pendiente por el camino lento.** Resuelto a la mitad: la primera fila ya está hecha. Sea f(z) = z². En z = 4, f(4) = 16. Encuentra la pendiente con pasos de 1, 0.1 y 0.01: para cada uno, calcula el valor nuevo, el cambio y cambio ÷ paso. Luego usa la regla de la potencia. ¿A qué se acercan las pendientes?

| Paso | Valor nuevo | Cambio | Pendiente |
|---|---|---|---|
| 1 | 5² = 25 | 25 − 16 = 9 | 9 ÷ 1 = 9 |
| 0.1 | 4.1² = ? | ? | ? |
| 0.01 | ? | ? | ? |

> **Pista.** Pendiente = cambio en f ÷ tamaño del paso. Después de las tres filas, compara tus pendientes con lo que dice la regla de la potencia para 2z.

Compruébalo en vivo: [Misión 1, "Una secante, a mano"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#slope&m=1), [Misión 3, "¿A qué se acercan?"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#slope&m=3). En código: [notebook, paso 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb).

**2. Predice una pendiente secante.** El episodio demostró que la pendiente secante de z² en z, con paso Δ, es exactamente 2z + Δ.
- a) En z = 5 y Δ = 0.5, predice la pendiente secante con esa fórmula.
- b) Compruébalo por el camino largo: calcula 5.5², réstale 5² = 25 y divide entre 0.5.

> **Pista.** Pon z = 5 y Δ = 0.5 en 2z + Δ. Luego calcula 5.5², réstale 25 y divide entre 0.5.

Compruébalo en vivo: [Misión 5, "Predice con la fórmula"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#slope&m=5). En código: [notebook, paso 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb).

**3. La pendiente de la sorpresa y un empujoncito.** En p = 0.50, la sorpresa es 0.693.
- a) Encuentra la pendiente −1/p.
- b) Usa la regla del cambio pequeño para predecir la sorpresa en p = 0.52.
- c) Compara con el valor real de la tabla.

> **Pista.** La pendiente de −ln p es −1/p. Luego, valor nuevo ≈ valor anterior + Δ × pendiente.

Compruébalo en vivo: [Misión 3, "Tu turno: 0.50 → 0.52"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#surprisal&m=3). En código: [notebook, paso 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb), [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb).

**4. Una cadena chiquita.** Sean g(z) = 4z y f(u) = u². En z = 1:
- a) Encuentra g, g′, f′(g) y luego la pendiente por la regla de la cadena.
- b) Compruébalo por el camino largo: escribe f(g(z)) como una sola expresión, encuentra su pendiente con la regla de la potencia y pon z = 1.

> **Pista.** Anota g, luego g′, luego f′ en el valor de g. La pendiente de la cadena es f′(g) por g′.

Compruébalo en vivo: [Misión 3, "Una cadena chiquita"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#chain&m=3), [Misión 1, "Predice una flecha"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#graph&m=1). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb).

**5. Una cadena con una curva.** Sean g(z) = z² + 1 y f(u) = u². En z = 2:
- a) Usa la regla de la cadena: encuentra g(2), g′(2), f′(g(2)) y multiplica.
- b) Compruébalo por el camino largo. (z² + 1)² = z⁴ + 2z² + 1. Encuentra su pendiente un término a la vez con la regla de la potencia y luego pon z = 2.

> **Pista.** Encuentra primero g(2). Luego f′ se toma en g(2), no en 2.

### Reto: problemas 6 a 8 (unos 15 minutos más)

**6. A través de un softmax.** La puntuación z de una palabra le da la probabilidad p = 0.40. Las otras palabras juntas pesan R = 0.60, que se mantiene fija. Entonces g(z) = eᶻ ÷ (eᶻ + R), y la sorpresa es f(p) = −ln p. Empieza en z = ln 0.40, así que eᶻ = 0.40.
- a) Eslabón externo: encuentra f′(p) = −1/p.
- b) Eslabón interno, con la regla del cociente: arriba = eᶻ, abajo = eᶻ + R, y las dos pendientes son eᶻ. Cancela lo que puedas y luego pon los números.
- c) Comprueba el eslabón interno con p(1 − p).
- d) Multiplica los eslabones. Comprueba con el atajo −(1 − p).

> **Pista.** El eslabón interno es la pendiente de eᶻ ÷ (eᶻ + R). En la regla del cociente, los dos términos eᶻ · eᶻ se cancelan.

Compruébalo en vivo: [Misión 1, "El eslabón interno"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#chain&m=1), [Misión 2, "Multiplica los eslabones"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#chain&m=2). En código: [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb), [notebook, paso 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb), [notebook, paso 9](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb).

**7. Predice primero: paso pequeño, paso grande.** Sube la puntuación z del problema 6 en +0.1, y luego en +1.0.
- a) **Antes de calcular**, adivina: ¿la bajada real de la sorpresa será mayor que, menor que o igual a la predicción en línea recta (paso × pendiente)?
- b) Calcula la predicción en línea recta para cada paso, con la pendiente del problema 6. Compárala con los valores reales de abajo. (Salieron de una calculadora, no de la pendiente. La sorpresa al principio es −ln 0.40 = 0.916.)

| Sube z en | p nueva | Sorpresa nueva | Bajada real desde 0.916 |
|:--:|:--:|:--:|:--:|
| +0.1 | 0.424 | 0.857 | 0.059 |
| +1.0 | 0.644 | 0.439 | 0.477 |

> **Pista.** Una predicción en línea recta es paso × pendiente. Compárala con las bajadas reales de la tabla: ¿cuál es mayor?

Compruébalo en vivo: [Misión 4, "Un empujoncito"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#chain&m=4), [Misión 5, "Rompe la predicción"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#chain&m=5). En código: [notebook, parte 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb).

**8. Encuentra el error.** Alguien que está aprendiendo dice: "En p = 0.50 la pendiente de la sorpresa es −2. Mover p de 0.50 a 0.90 es un paso de 0.40. Entonces la sorpresa baja 0.40 × 2 = 0.80, de 0.693 a −0.107". Algo está muy mal. ¿Qué? Usa la tabla para comprobarlo.

> **Pista.** Busca −ln 0.90 en la tabla. ¿Puede una sorpresa ser menor que 0? Comprueba si la respuesta de esa persona es posible.

Compruébalo en vivo: [Misión 4, "Encuentra el error"](https://kinvecta.github.io/how-llms-work/es/05/playground.html#surprisal&m=4). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb).

### De episodios anteriores

**9. Softmax y luego sorpresa (del episodio 4).** El softmax de las puntuaciones h = (0, 1, 2) da 0.090, 0.245 y 0.665 (episodio 4). El token observado es el de puntuación 0, así que p = 0.090.
- a) Encuentra su sorpresa −ln p. (ln 9 = 2.197 y ln 100 = 4.605.)
- b) Encuentra la pendiente de la sorpresa en esa p, −1/p.
- c) Compara esa pendiente con el −3.33 del episodio para tapete en p = 0.30. ¿Qué dice la diferencia?

> **Pista.** Escribe 0.09 como 9 ÷ 100, así que −ln 0.09 = ln 100 − ln 9. La pendiente de la sorpresa es −1/p.

### Para profesionales (opcional)

**10. Comprueba una pendiente con números.** Escribiste código para la pendiente de f(g(z)) = (4z)² y quieres comprobarlo con números en z = 1 (problema 4). La regla de la cadena dice que la pendiente es 32.
- a) Diferencia hacia adelante con h = 0.01: [f(1.01) − f(1)] ÷ 0.01.
- b) Diferencia central: [f(1.01) − f(0.99)] ÷ 0.02.
- c) ¿Cuál se acerca más a 32, y por qué?

> **Pista.** f(1.01) = (4.04)² y f(0.99) = (3.96)². Réstalos y luego divide.

## Respuestas

**1. Una pendiente por el camino lento.**
| Paso | Valor nuevo | Cambio | Pendiente |
|---|---|---|---|
| 1 | 5² = 25 | 25 − 16 = 9 | 9 ÷ 1 = **9** |
| 0.1 | 4.1² = 16.81 | 16.81 − 16 = 0.81 | 0.81 ÷ 0.1 = **8.1** |
| 0.01 | 4.01² = 16.0801 | 16.0801 − 16 = 0.0801 | 0.0801 ÷ 0.01 = **8.01** |

Cada pendiente es 8 más el paso: 8 + 1, 8 + 0.1, 8 + 0.01. La regla de la potencia da d/dz z² = 2z, y 2 × 4 = **8**. Las pendientes se acercan a 8 cuando el paso se encoge.

**2. Predice una pendiente secante.**
- a) 2z + Δ = 2 × 5 + 0.5 = **10.5**.
- b) 5.5² = 30.25; 30.25 − 25 = 5.25; 5.25 ÷ 0.5 = **10.5**. Coinciden.

**3. La pendiente de la sorpresa y un empujoncito.**
- a) −1 ÷ 0.50 = **−2**. El signo es negativo: si subes p, la sorpresa baja.
- b) El empujoncito es Δ = 0.02. Predicción: 0.693 + 0.02 × (−2) = 0.693 − 0.04 = **0.653**.
- c) El valor real es **0.654**. Solo difiere en 0.001, porque el paso es pequeño.

**4. Una cadena chiquita.**
- a) g(1) = 4 × 1 = **4**. g′(z) = 4, así que g′(1) = **4**. f′(u) = 2u, así que f′(4) = **8**. Multiplica: 8 × 4 = **32**.
- b) f(g(z)) = (4z)² = 16z². Su pendiente es 32z. En z = 1: **32**. La misma respuesta.

**5. Una cadena con una curva.**
- a) g(2) = 2² + 1 = **5**. g′(z) = 2z, así que g′(2) = **4**. f′(u) = 2u, así que f′(5) = **10**. Multiplica: 10 × 4 = **40**.
- b) Término por término: z⁴ tiene pendiente 4z³, 2z² tiene pendiente 4z, y el 1 tiene pendiente 0. Así que la pendiente es 4z³ + 4z. En z = 2: 4 × 8 + 4 × 2 = 32 + 8 = **40**. La misma respuesta.

**6. A través de un softmax.**
- a) −1 ÷ 0.40 = **−2.5**.
- b) Regla del cociente: [eᶻ(eᶻ + R) − eᶻ · eᶻ] ÷ (eᶻ + R)². Los términos eᶻ · eᶻ se cancelan y queda R · eᶻ ÷ (eᶻ + R)². Con eᶻ = 0.40 y R = 0.60, el denominador es 0.40 + 0.60 = 1, así que el eslabón interno es 0.60 × 0.40 ÷ 1² = **0.24**.
- c) p(1 − p) = 0.40 × 0.60 = **0.24**. Igual.
- d) Multiplica: −2.5 × 0.24 = **−0.60**. Atajo: −(1 − p) = −(1 − 0.40) = **−0.60**. Igual.

**7. Predice primero: paso pequeño, paso grande.**
- a) Tu intuición. **La intuición equivocada más común:** igual, porque la pendiente es exacta, así que la línea recta debería dar el valor real. **La creencia que hay detrás:** una pendiente te dice el cambio exacto para cualquier paso. Solo te dice el cambio para un paso diminuto.
- b) La pendiente es −0.60, así que la línea recta predice una bajada de paso × 0.60.
  - +0.1: 0.1 × 0.60 = **0.060**. La bajada real es **0.059**. Muy cerca.
  - +1.0: 1.0 × 0.60 = **0.60**. La bajada real es de solo **0.477**. La predicción es demasiado grande.

  En los dos casos la bajada real es **menor** que la que predice la línea recta. Para el paso pequeño la diferencia es mínima; para el paso grande es grande. La pendiente es una guía local, y en un paso grande la curva se aparta de la línea recta.

**8. Encuentra el error.**
Esa persona trató una pendiente como una promesa para un paso grande. La respuesta no puede ser correcta: −ln p nunca es negativa para una probabilidad, así que una sorpresa de −0.107 es imposible. La tabla da el valor real en p = 0.90: **0.105**. Entonces la bajada real es 0.693 − 0.105 = **0.588**, no 0.80. La pendiente −2 solo es una buena guía para un paso pequeño, como de 0.50 a 0.52 en el problema 3.

**9. Softmax y luego sorpresa (del episodio 4).**
- a) −ln 0.09 = ln 100 − ln 9 = 4.605 − 2.197 = **2.408 nats**.
- b) −1 ÷ 0.090 = **−11.1**.
- c) La pendiente −11.1 es unas tres veces más empinada que la de −3.33 en p = 0.30. Cuando el token observado es raro, una pequeña subida de su probabilidad recorta mucho la sorpresa. (Solo para un empujoncito, como recuerda el problema 7.)

**10. Comprueba una pendiente con números.**
- a) f(1.01) = 4.04² = 16.3216 y f(1) = 16. Entonces (16.3216 − 16) ÷ 0.01 = **32.16**.
- b) f(0.99) = 3.96² = 15.6816. Entonces (16.3216 − 15.6816) ÷ 0.02 = 0.64 ÷ 0.02 = **32.00**.
- c) La diferencia **central**. La de hacia adelante se inclina hacia un lado, así que su error se encoge solo en proporción a h. La central está equilibrada, y su error se encoge como h². Para una función al cuadrado da justo el valor. Si la pendiente de tu código difiere de esta comprobación por más que el redondeo, el código de la regla de la cadena tiene un error.
