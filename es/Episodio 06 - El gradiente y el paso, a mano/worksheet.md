# Episodio 6, práctica: El gradiente y el paso, a mano

**Necesitas:** lápiz, papel y una calculadora para las divisiones de los problemas 5 y 7. **Tiempo:** los problemas básicos (1 a 5) toman unos 20 minutos, y los de reto (6 a 8), unos 15 más. Los problemas 9 y 10 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video](https://youtu.be/SQzDj2jtptc) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Cuando termines el episodio 6, el [repaso de la Parte I](../../docs/review-part-1.md) (en inglés) mezcla los episodios 1 a 6. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

Esta vez el tazón es f(z₁, z₂) = z₁² + 2z₂², y estás parado en el punto (3, 2). Es el tazón del episodio, con un punto de partida nuevo.

- Derivada parcial ∂f/∂z₁: la pendiente cuando solo se mueve z₁. La regla de la potencia es todo el cálculo que necesitas: d/dz z² = 2z.
- Gradiente: ∇f = (∂f/∂z₁, ∂f/∂z₂). Su longitud es qué tan empinado es.
- Pendiente en una dirección unitaria a: ∇f · a.
- Paso de gradiente: z ← z − η∇f.

## Problema 0: resuelto para ti

**La pregunta.** El tazón del episodio es f(z₁, z₂) = z₁² + 2z₂². Párate en (1, 1). Encuentra la altura, el gradiente y su longitud, y luego da un paso con η = 0.1.

**Paso 1: la altura.** f(1, 1) = 1² + 2 × 1² = **3**.

**Paso 2: las derivadas parciales.** ∂f/∂z₁ = 2z₁ = 2 y ∂f/∂z₂ = 4z₂ = 4. Entonces ∇f = **(2, 4)**.

**Paso 3: la longitud.** √(2² + 4²) = √20 ≈ **4.47**. Eso es qué tan empinado es.

**Paso 4: el paso.** z ← z − η∇f = (1, 1) − 0.1 × (2, 4) = (1 − 0.2, 1 − 0.4) = **(0.8, 0.6)**.

**Paso 5: la nueva altura.** 0.8² + 2 × 0.6² = 0.64 + 0.72 = **1.36**. Más abajo que 3.

## Problemas

### Básicos: problemas 1 a 5 (unos 20 minutos)

**1. Tu propio gradiente.** Resuelto a la mitad: los primeros pasos ya están hechos. Para el tazón en (3, 2), encuentra:
- a) la altura f(3, 2). *Ya resuelto:* 3² = 9. *Tu turno:* calcula 2 × 2² y súmalo a 9.
- b) las dos derivadas parciales ∂f/∂z₁ y ∂f/∂z₂ en ese punto. *Ya resuelto:* ∂f/∂z₁ = 2z₁ = 2 × 3 = 6. *Tu turno:* ∂f/∂z₂ = 4z₂ con z₂ = 2.
- c) el gradiente ∇f y su longitud (qué tan empinado es). *Tu turno:* escribe las dos derivadas parciales como un par y saca la raíz cuadrada de la suma de sus cuadrados.

> **Pista.** Usa la regla de la potencia en cada variable por separado, con la otra congelada. El gradiente es el par de las dos pendientes.

Compruébalo en vivo: [Misión 3, "El punto de la hoja de ejercicios"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#gradient&m=3). En código: [notebook, paso 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb).

**2. El gradiente del softmax.** Después de un inicio de frase, un modelo les da a cuatro palabras estas probabilidades: tapete 0.50, piso 0.25, sofá 0.15, otro 0.10. La palabra observada es tapete (objetivo 1; las demás tienen objetivo 0). La pendiente de la sorpresa de tapete con respecto a la puntuación de cada palabra es la probabilidad de esa palabra menos su objetivo. Escribe las cuatro pendientes y súmalas. ¿Qué te dice la suma?

> **Pista.** Cada pendiente es la probabilidad menos el objetivo. Escribe las cuatro, súmalas y mira qué queda.

En código: [notebook, paso 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb).

**3. Pendientes en tres direcciones.** En (3, 2), usa el gradiente del problema 1 y la regla "pendiente en una dirección unitaria a = ∇f · a". Encuentra la pendiente en cada dirección:
- a) (1, 0)
- b) (0, 1)
- c) (0.6, 0.8). Tiene longitud 1 y apunta a lo largo del gradiente.
- d) ¿Cuál es la más empinada? ¿Cuál es la pendiente en la dirección contraria, (−0.6, −0.8)?

> **Pista.** La pendiente en la dirección a es ∇f · a: multiplica las entradas que se corresponden y luego suma.

Compruébalo en vivo: [Misión 1, "Dirección (1, 0)"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#directions&m=1), [Misión 3, "A lo largo del gradiente"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#directions&m=3). En código: [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb).

**4. Dos pasos.** Da el paso de gradiente z ← z − η∇f desde (3, 2).
- a) Con η = 0.05, ¿dónde caes y cuál es la altura ahí?
- b) Con η = 1, ¿dónde caes y cuál es la altura ahí?
- c) ¿Cuál de los dos pasos bajó?

> **Pista.** Punto nuevo = punto de partida − η × gradiente, un número a la vez. Luego pon el punto nuevo en f.

Compruébalo en vivo: [Misión 1, "Un paso pequeño"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=1), [Misión 2, "Un paso ambicioso"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=2). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb).

**5. La curva detrás de los pasos.** Después de un paso de tamaño η, el punto es (3 − 6η, 2 − 8η).
- a) Desarrolla (3 − 6η)² y 2(2 − 8η)², y súmalos para obtener la altura f(η).
- b) Comprueba tu f(η) con η = 0.05 y η = 1, contra el problema 4.
- c) f termina por debajo de su altura inicial, 17, cuando 164η² es menor que 100η. Encuentra el límite de η, como fracción y como decimal con tres cifras.
- d) El mejor paso es la mitad del límite. Encuéntralo, y encuentra la altura f ahí.

> **Pista.** Desarrolla un cuadrado a la vez: (3 − 6η)² = 9 − 36η + 36η². Para (c), pasa 100η al otro lado y divide entre η.

Compruébalo en vivo: [Misión 4, "Encuentra el punto de quiebre"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=4), [Misión 5, "Encuentra el mejor paso"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=5). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb), [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb).

### Reto: problemas 6 a 8 (unos 15 minutos más)

**6. Predice primero.** El límite del problema 5 es de unos 0.610.
- a) **Antes de calcular**, adivina: ¿con η = 0.5 caes por debajo de 17 o por encima? ¿Y con η = 0.7?
- b) Usa tu f(η) para calcular las dos alturas.

> **Pista.** Pon cada tamaño de paso en tu f(η) del problema 5. Compara cada resultado con 17.

Compruébalo en vivo: [Misión 6, "Predice con η = 0.6"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=6). En código: [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb).

**7. ¿El gradiente apunta al fondo?** El fondo de este tazón está en (0, 0). Desde (3, 2), la dirección hacia el fondo es (−3, −2). La bajada más empinada es −∇f.
- a) Escribe −∇f y compárala con (−3, −2). ¿Tienen la misma dirección?
- b) Usa la similitud coseno del episodio 2 para encontrar el ángulo entre las dos. (√13 ≈ 3.606.)

> **Pista.** Divide cada parte de −∇f entre la parte que le corresponde de (−3, −2). Si las dos razones son distintas, las direcciones son distintas.

Compruébalo en vivo: [Misión 5, "¿Apunta al fondo?"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#gradient&m=5). En código: [notebook, parte 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb).

**8. Encuentra el error.** Alguien que está aprendiendo dice: "Con η = 0.05, la altura bajó de 17 a 12.41. η = 0.6 es doce veces más grande y todavía está por debajo del límite de 0.610, así que me va a llevar mucho más abajo, cerca del fondo". Calcula la altura después de η = 0.6. ¿Qué está mal en ese razonamiento?

> **Pista.** Pon η = 0.6 en f(η) del problema 5. ¿El resultado queda cerca del fondo, o cerca de donde empezaste?

Compruébalo en vivo: [Misión 5, "Encuentra el mejor paso"](https://kinvecta.github.io/how-llms-work/es/06/playground.html#step&m=5). En código: [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb).

### De episodios anteriores

**9. Otra vez una cadena (del episodio 5).** Sean g(z) = 3z y f(u) = u². En z = 2:
- a) Encuentra g(2), g′, f′(g(2)) y multiplica para obtener la pendiente por la regla de la cadena.
- b) Compruébalo por el camino largo: escribe f(g(z)) como una sola expresión, encuentra su pendiente con la regla de la potencia y pon z = 2.

> **Pista.** Encuentra primero g(2), luego f′ en ese valor, y multiplica por g′.

### Para profesionales (opcional)

**10. El mejor paso en una sola fórmula.** La curva detrás de los pasos tiene la misma forma desde cualquier punto de partida. En el tazón f = z₁² + 2z₂², un paso de tamaño η desde un punto donde el gradiente es g = (g₁, g₂) da la altura

f(η) = f(inicio) − η (g₁² + g₂²) + η² (g₁² + 2g₂²).

- a) Comprueba la fórmula en (3, 2), donde g = (6, 8), contra el problema 5.
- b) El fondo de esa curva está en η = (g₁² + g₂²) ÷ (2 (g₁² + 2g₂²)), y la curva vuelve a su altura inicial al doble de eso. Encuentra los dos en (3, 2) y en el punto de partida del episodio, (1, 1), donde g = (2, 4).

> **Pista.** Calcula primero g₁² + g₂² y g₁² + 2g₂² para cada punto.

## Respuestas

**1. Tu propio gradiente.**
- a) f(3, 2) = 3² + 2 × 2² = 9 + 8 = **17**.
- b) ∂f/∂z₁ = 2z₁ = 2 × 3 = **6**. ∂f/∂z₂ = 4z₂ = 4 × 2 = **8**.
- c) ∇f = **(6, 8)**. Su longitud es √(6² + 8²) = √(36 + 64) = √100 = **10**.

**2. El gradiente del softmax.**
Probabilidad menos objetivo para cada palabra:
- tapete: 0.50 − 1 = **−0.50**
- piso: 0.25 − 0 = **+0.25**
- sofá: 0.15 − 0 = **+0.15**
- otro: 0.10 − 0 = **+0.10**

Suma: −0.50 + 0.25 + 0.15 + 0.10 = **0**. Las probabilidades siempre suman 1, así que no puedes subir una sola por sí sola: si tapete sube, las demás bajan. Los signos dicen hacia dónde mover cada puntuación. Subir la puntuación de tapete baja su sorpresa, y subir la de cualquier otra palabra la sube.

**3. Pendientes en tres direcciones.**
- a) (6, 8) · (1, 0) = 6 × 1 + 8 × 0 = **6**.
- b) (6, 8) · (0, 1) = 6 × 0 + 8 × 1 = **8**.
- c) (6, 8) · (0.6, 0.8) = 3.6 + 6.4 = **10**, la longitud completa del gradiente.
- d) La más empinada es la del inciso c), porque apunta a lo largo de ∇f. La pendiente a lo largo de (−0.6, −0.8) es **−10**: igual de empinada, pero cuesta abajo.

**4. Dos pasos.**
- a) η = 0.05: el paso es 0.05 × (6, 8) = (0.3, 0.4). El punto nuevo es (3 − 0.3, 2 − 0.4) = **(2.7, 1.6)**. La altura es 2.7² + 2 × 1.6² = 7.29 + 2 × 2.56 = 7.29 + 5.12 = **12.41**.
- b) η = 1: el paso es (6, 8). El punto nuevo es (3 − 6, 2 − 8) = **(−3, −6)**. La altura es (−3)² + 2 × (−6)² = 9 + 2 × 36 = 9 + 72 = **81**.
- c) El paso pequeño bajó, de 17 a 12.41. El paso grande subió muchísimo, de 17 a 81.

**5. La curva detrás de los pasos.**
- a) (3 − 6η)² = 9 − 36η + 36η². Y 2(2 − 8η)² = 2(4 − 32η + 64η²) = 8 − 64η + 128η². Suma los términos semejantes. Números sueltos: 9 + 8 = 17. Términos con η: −36η − 64η = −100η. Términos con η²: 36η² + 128η² = 164η². Así que **f(η) = 17 − 100η + 164η²**. El 100 es ∇f · ∇f = 6² + 8², el jalón cuesta abajo; el 164η² es el término de curvatura.
- b) η = 0.05: 17 − 100 × 0.05 + 164 × 0.0025 = 17 − 5 + 0.41 = **12.41**. η = 1: 17 − 100 + 164 = **81**. Los dos coinciden con el problema 4.
- c) 164η² < 100η cuando η < 100 ÷ 164 = **25/41 ≈ 0.610**.
- d) El mejor paso es la mitad del límite: 50 ÷ 164 = **25/82 ≈ 0.305**. En el mejor paso, el término de curvatura es exactamente la mitad del jalón: 100η ≈ 30.49 y 164η² ≈ 15.24. Así que f ≈ 17 − 30.49 + 15.24 = **1.76**.

**6. Predice primero.**
- a) Tu intuición. (0.5 está dentro del límite y 0.7 ya se pasó.) **La intuición equivocada más común:** los dos caen por debajo de 17, y 0.7 solo baja más. **La creencia que hay detrás:** un paso de gradiente siempre baja, así que un paso más grande baja más. La pendiente solo promete una bajada para un paso lo bastante pequeño.
- b) η = 0.5: 17 − 50 + 164 × 0.25 = 17 − 50 + 41 = **8**, por debajo de 17. η = 0.7: 17 − 70 + 164 × 0.49 = 17 − 70 + 80.36 = **27.36**, por encima de 17.

**7. ¿El gradiente apunta al fondo?**
- a) −∇f = **(−6, −8)**. Compárala con (−3, −2): −6 ÷ −3 = 2, pero −8 ÷ −2 = 4. Las razones son distintas, así que **no** tienen la misma dirección.
- b) Producto punto: (−6)(−3) + (−8)(−2) = 18 + 16 = 34. Longitudes: ‖−∇f‖ = 10 y ‖(−3, −2)‖ = √13 ≈ 3.606. cos φ = 34 ÷ (10 × 3.606) = 34 ÷ 36.06 ≈ 0.943, así que φ ≈ **19°**. La bajada más empinada no le atina al fondo. El gradiente dice hacia dónde es cuesta abajo desde aquí, no dónde está el fondo: las curvas de nivel son elipses estiradas, no círculos.

**8. Encuentra el error.**
Con η = 0.6 el punto es (3 − 3.6, 2 − 4.8) = (−0.6, −2.8), y la altura es 0.36 + 2 × 7.84 = 0.36 + 15.68 = **16.04**. Compruébalo con f(η): 17 − 60 + 164 × 0.36 = 17 − 60 + 59.04 = 16.04. Eso apenas está por debajo de 17. El error es "un paso más grande significa aprender más rápido". Un paso cerca del límite se pasa tanto que cae casi a la misma altura de donde salió; pasando el límite, sube (η = 1 dio 81). El mejor paso aquí es 0.305, la mitad del límite, y llega a unos 1.76.

**9. Otra vez una cadena (del episodio 5).**
- a) g(2) = 3 × 2 = **6**. g′(z) = 3, así que g′(2) = **3**. f′(u) = 2u, así que f′(6) = **12**. Multiplica: 12 × 3 = **36**.
- b) f(g(z)) = (3z)² = 9z². Su pendiente es 18z. En z = 2: **36**. La misma respuesta.

**10. El mejor paso en una sola fórmula.**
- a) En (3, 2): g₁² + g₂² = 36 + 64 = 100, y g₁² + 2g₂² = 36 + 128 = 164. Así que f(η) = 17 − 100η + 164η², exactamente el problema 5.
- b) En (3, 2): el fondo está en 100 ÷ (2 × 164) = 100 ÷ 328 = **25/82 ≈ 0.305**, y el límite es el doble, 100 ÷ 164 = **25/41 ≈ 0.610**. En (1, 1): g₁² + g₂² = 4 + 16 = 20 y g₁² + 2g₂² = 4 + 32 = 36, así que el fondo está en 20 ÷ 72 = **5/18 ≈ 0.278** y el límite es 20 ÷ 36 = **5/9 ≈ 0.556**. Esos son los números del episodio. Un paso más grande que el límite sube.
