# Episodio 13, práctica: Generalización

**Necesitas:** lápiz y papel. No hace falta calculadora: los pocos logaritmos que necesitas están en una tabla en el problema 1, y lo demás son fracciones. **Tiempo:** los problemas básicos (1 a 5) toman unos 25 minutos, y los de reto (6 a 8), unos 20 más. Los problemas 9 y 10 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video (en inglés)](https://youtu.be/PQ_nZeg30SM) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Cuando termines, el [repaso de la Parte II](../../docs/review-part-2.md) (en inglés) mezcla los episodios 7 al 13. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

- La pérdida es la media de una penalización por ejemplo. Para una palabra, la penalización es la sorpresa, −ln p(la palabra que sí vino después).
- La pérdida **reservada** es la misma pérdida con ejemplos con los que el modelo nunca entrenó.
- **Una pérdida de entrenamiento, por sí sola, prueba muy poco.** El cero solo dice que el modelo se ajusta a los ejemplos que vio.
- **Tres conjuntos:** entrenamiento (la tarea: gira las perillas), validación (el examen de práctica: toma las decisiones), prueba (el examen final: se lee una sola vez, al final).
- **Parada temprana:** quédate con las perillas del paso de menor pérdida de validación, no con las del último paso.
- **Un cargo sobre las perillas grandes:** suma λz² a la pérdida. Su pendiente es 2λz. Una λ más grande jala el fondo hacia cero.

## Problema 0: resuelto para ti

**La pregunta.** Los datos solos le dan a una perilla z la pérdida (z − 2)², con su fondo en 2. Suma el cargo λz² con λ = 1. ¿Dónde cae el fondo? Luego prueba con λ = 9. (Números del episodio.)

**Paso 1: la pendiente de los datos.** Por la regla de la potencia, la pendiente de (z − 2)² es 2(z − 2) = 2z − 4.

**Paso 2: la pendiente del cargo.** La pendiente de λz² es 2λz. Con λ = 1 es 2z.

**Paso 3: suma las pendientes e iguala la suma a cero.** 2z − 4 + 2z = 4z − 4 = 0, así que z = **1**. El fondo se movió de 2 a 1.

**Paso 4: cualquier λ.** 2z − 4 + 2λz = 0 da 2z(1 + λ) = 4, así que z = 2 ÷ (1 + λ). Con λ = 9 es 2 ÷ 10 = **0.2**. El cargo ahoga a los datos, y el modelo se subajusta.

## Problemas

### Básicos: problemas 1 a 5 (unos 25 minutos)

**1. Una pérdida reservada, a mano.** Resuelto a la mitad: los dos primeros productos ya están hechos. Ocho oraciones reservadas empiezan con "El gato se sentó en el". Cuatro terminan en tapete, dos en piso, una en sofá y una en otra cosa (otro). El modelo A le da a tapete, piso, sofá y otro las probabilidades 1/2, 1/4, 1/8 y 1/8. Usa esta tabla de sorpresas:

| p | 1/2 | 1/4 | 1/8 | 1/16 | 1/32 | 7/8 |
|---|---|---|---|---|---|---|
| −ln p | 0.693 | 1.386 | 2.079 | 2.773 | 3.466 | 0.134 |

Multiplica cada costo por su cuenta, suma y divide entre ocho. ¿Cuál es la pérdida reservada del modelo A? ¿Por qué ningún modelo puede sacar menos con estas ocho oraciones?

*Ya resuelto:* tapete: 4 × 0.693 = 2.772. piso: 2 × 1.386 = 2.772.

*Tu turno:* sofá (1 oración, probabilidad 1/8) y otro (1 oración, probabilidad 1/8). Luego suma los cuatro productos y divide entre 8.

> **Pista.** Multiplica cada costo por cuántas oraciones terminan así, suma todo y luego divide entre 8. Para la última pregunta, compara las probabilidades del modelo A con la mezcla de las ocho oraciones.

Compruébalo en vivo: [Misión 3, "Pon a prueba lo aprendido 1: dos oraciones"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=3). En código: [notebook, paso 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).

**2. Predice primero.** El modelo B se entrenó con una oración que termina en tapete. Ahora le da a tapete, piso, sofá y otro 7/8, 1/32, 1/32 y 1/16. Con su única oración de entrenamiento su pérdida es 0.134, contra 0.693 del modelo A. Antes de calcular, apuesta: con las ocho oraciones reservadas del problema 1, ¿la pérdida del modelo B será más baja que la del modelo A, más o menos igual o más alta? Anota tu apuesta. Luego resuélvelo con la tabla, y di cuántas de las ocho oraciones salieron más baratas y cuántas más caras.

> **Pista.** Apuesta primero. Luego repite el problema 1 con las probabilidades del modelo B. El modelo B subió a tapete; pregúntate qué tuvo que quitarles a las otras tres palabras.

Compruébalo en vivo: [Misión 1, "Diez pasos con una sola oración"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=1). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb), [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).

**3. Tres puntos, tres modelos.** Puntos nuevos: entrada 1, etiqueta 2; entrada 2, etiqueta 5; entrada 3, etiqueta 6. Encuentra la pérdida de entrenamiento (el error cuadrático medio) de cada modelo:

- a) la recta plana, con una perilla, su altura. Su mejor altura es la media de las etiquetas.
- b) la recta ŷ = 2u + 1/3, la mejor recta que pasa por estos puntos.
- c) la curva ŷ = −u² + 6u − 3. Compruébala en las tres entradas.

Ordena los tres modelos por pérdida de entrenamiento.

> **Pista.** Error cuadrático medio: errores, cuadrados, promedio. La curva tiene tres perillas y tres puntos: compruébala en cada entrada.

Compruébalo en vivo: [Misión 1, "¿Quién gana en pérdida de entrenamiento?"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#dots&m=1). En código: [notebook, paso 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb), [notebook, paso 9](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb), [notebook, paso 10](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).

**4. Un punto nuevo.** Llega un cuarto punto, uno con el que ninguno de los modelos entrenó: entrada 4, etiqueta 8.

- a) ¿Qué predice cada modelo en la entrada 4? ¿Cuál falla por menos? Eleva al cuadrado cada falla.
- b) ¿Fue el 8 una etiqueta con suerte? Encuentra la etiqueta a la mitad entre la predicción de la recta y la de la curva. ¿Con qué etiquetas la recta falla por menos que la curva? Prueba con la etiqueta 9 y con la 6.

> **Pista.** Encuentra la predicción de cada modelo en la entrada 4 y luego eleva al cuadrado su falla. Para (b), encuentra la etiqueta donde la falla de la recta y la falla de la curva son iguales.

Compruébalo en vivo: [Misión 3, "Llega un punto nuevo"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#dots&m=3), [Misión 4, "La falla al cuadrado de la curva"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#dots&m=4). En código: [notebook, paso 12](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb), [notebook, paso 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).

**5. Tres conjuntos.** Tienes 1,000 oraciones. Apartas 200 como conjunto de prueba y divides el resto más o menos 80 y 20, como en Goodfellow, Bengio y Courville, *Deep Learning*, §5.3: ¿cuántas van a entrenamiento y cuántas a validación? Luego di qué conjunto hace cada trabajo:

- a) girar las perillas;
- b) elegir entre la recta y la curva;
- c) elegir λ;
- d) decidir cuándo parar el entrenamiento;
- e) la única puntuación que reportas al final.

> **Pista.** Quita primero las 200 oraciones de prueba y luego divide lo que queda en 80 y 20. Cada trabajo le toca exactamente a un conjunto.

Compruébalo en vivo: [Misión 6, "¿Qué conjunto decide?"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=6). En código: [notebook, paso 16](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).

### Reto: problemas 6 a 8 (unos 20 minutos más)

**6. Leer una tabla de parada temprana.** La misma clase de corrida del video, con el lenguaje del problema 1: tapete empieza en 0.2 (piso 0.4, sofá 0.2, otro 0.2) y el modelo entrena con una oración que termina en tapete, con tasa de aprendizaje 0.5 (solo se mueve la puntuación de tapete, como en el deslizador del episodio 9; piso, sofá y otro conservan su proporción 2:1:1). El conjunto de validación son las ocho oraciones del problema 1. El registro:

| paso | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| p(tapete) | 0.200 | 0.272 | 0.349 | 0.426 | 0.498 | 0.560 | 0.613 | 0.658 | 0.695 |
| entrenamiento | 1.609 | 1.303 | 1.052 | 0.852 | 0.698 | 0.580 | 0.489 | 0.418 | 0.363 |
| validación | 1.436 | 1.330 | 1.261 | 1.224 | 1.213 | 1.220 | 1.239 | 1.266 | 1.296 |

- a) ¿Qué hace la pérdida de entrenamiento? ¿Y la de validación?
- b) ¿Con qué paso te quedas? Compara p(tapete) ahí con la parte de tapete en las oraciones de validación.
- c) ¿La pérdida de validación del paso elegido es una puntuación final justa?
- d) Si solo revisaras la validación cada tres pasos (0, 3 y 6), ¿qué copia entregaría la parada temprana?

> **Pista.** Lee las dos filas por separado. La de validación tiene un punto más bajo: ¿cuánto vale p(tapete) ahí, junto a los 4 de 8 de tapete?

Compruébalo en vivo: [Misión 5, "¿Con qué paso te quedas?"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=5). En código: [notebook, paso 19](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb), [notebook, paso 20](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).

**7. Un cargo sobre una perilla grande.** Los datos solos le dan a una perilla z la pérdida (z − 6)², con su fondo en 6. Suma el cargo λz².

- a) Escribe las dos pendientes: una para los datos y otra para el cargo.
- b) Con λ = 1/2, suma las pendientes, iguala la suma a cero y encuentra el fondo nuevo.
- c) En general, ¿dónde cae el fondo? Encuéntralo para λ = 0, 2, 5 y 11.
- d) ¿Cuál de esas λ te preocuparía porque hace que el modelo se subajuste, y qué conjunto debe elegir λ?

> **Pista.** La pendiente de los datos sale de la regla de la potencia en (z − 6)². La pendiente del cargo es 2λz. Súmalas e iguala la suma a cero. Para (c), deja λ como letra.

Compruébalo en vivo: [Misión 1, "λ = 1"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#charge&m=1), [Misión 2, "λ = ¼"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#charge&m=2). En código: [notebook, paso 21](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb), [notebook, paso 22](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).

**8. Encuentra el error.** Riley divide los datos como en el problema 5 y entrena cuatro modelos, con λ = 0, 0.1, 1 y 10. Estos números son inventados, para mostrar la idea:

| λ | 0 | 0.1 | 1 | 10 |
|---|---|---|---|---|
| pérdida de validación | 1.50 | 1.33 | 1.34 | 1.58 |
| pérdida de prueba | 1.52 | 1.31 | 1.29 | 1.60 |

Riley escribe:

> Miré la pérdida de prueba de los cuatro y la más baja es la de λ = 1, con 1.29. Así que me quedo con λ = 1, y la puntuación final de mi modelo es 1.29.

¿Qué salió mal? ¿Con qué λ debería quedarse Riley, elegida de la manera correcta, y qué debería hacer Riley con el conjunto de prueba?

> **Pista.** ¿Qué conjunto se puede usar para tomar una decisión? ¿Qué λ tiene la pérdida de validación más baja?

En código: [notebook, paso 18](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).

### De episodios anteriores

**9. La pérdida para palabras (del episodio 7).** Dos palabras reservadas reciben las probabilidades 0.4 y 0.1.
- a) Encuentra la pérdida: la media de las sorpresas. (−ln 0.4 = 0.916 y −ln 0.1 = 2.303.)
- b) Encuentra la perplejidad. Compruébala con 1 ÷ √(0.4 × 0.1).

> **Pista.** Promedia las dos sorpresas. La perplejidad es e elevado a eso.

### Para profesionales (opcional)

**10. El decaimiento de pesos como un encogimiento.** En el entrenamiento, el cargo encoge un poco cada perilla antes del paso de siempre: z ← (1 − 2ηλ)·z − η × (la pendiente de los datos). Toma η = 0.1 y λ = 1.
- a) ¿Qué fracción de z conserva la perilla por el cargo en cada paso?
- b) Si la pendiente de los datos fuera cero, ¿en qué se convertiría z = 1 después de 10 pasos? (0.8¹⁰ = 0.107.)
- c) La pendiente de los datos es 2z − 12, como en el problema 7. ¿Dónde se asienta z?

> **Pista.** Asentarse quiere decir que z no cambia: pon la misma z en los dos lados de la regla y resuelve.

Compruébalo en vivo: [Misión 5, "Decaimiento de pesos"](https://kinvecta.github.io/how-llms-work/es/13/playground.html#charge&m=5). En código: [notebook, paso 24](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).

## Respuestas

**1. Una pérdida reservada, a mano.**
Los productos son 4 × 0.693 = **2.772** (tapete), 2 × 1.386 = **2.772** (piso), 1 × 2.079 = **2.079** (sofá) y 1 × 2.079 = **2.079** (otro). Suman **9.702**. Divide entre 8: **más o menos 1.213**.

El modelo A da exactamente la mezcla de las ocho oraciones (4, 2, 1 y 1 de 8 son 1/2, 1/4, 1/8 y 1/8). Esos son los números del propio lenguaje, así que su pérdida reservada es la entropía de la mezcla, y ningún modelo puede sacar menos aquí: el modelo A es la vara de medir, como el aprendiz del video.

**2. Predice primero.**
Más alta. **Apuesta equivocada común:** más baja, o más o menos igual. **La creencia detrás:** el modelo B tiene una pérdida de entrenamiento mucho menor que el A (0.134 contra 0.693), así que debe ser el mejor. Los productos: 4 × 0.134 = **0.536** (tapete), 2 × 3.466 = **6.932** (piso), 1 × 3.466 = **3.466** (sofá) y 1 × 2.773 = **2.773** (otro). Suman **13.707**. Divide entre 8: **más o menos 1.713**, contra 1.213 del modelo A.

Las cuatro oraciones de tapete salieron más baratas (0.693 → 0.134 cada una); las otras cuatro salieron más caras (piso 1.386 → 3.466, sofá 2.079 → 3.466, otro 2.079 → 2.773). El modelo B ganó con su única oración de entrenamiento y perdió con las oraciones que nunca vio: una pérdida de entrenamiento baja, por sí sola, prueba muy poco.

**3. Tres puntos, tres modelos.**
- a) La altura es (2 + 5 + 6) ÷ 3 = **13/3**, más o menos 4.33. Los errores, etiqueta menos predicción: 2 − 13/3 = **−7/3**, 5 − 13/3 = **2/3**, 6 − 13/3 = **5/3**. Cuadrados: 49/9, 4/9, 25/9. Suman 78/9. Divide entre 3: **26/9, más o menos 2.89**.
- b) La recta predice 2 + 1/3 = 7/3, 4 + 1/3 = 13/3 y 6 + 1/3 = 19/3. Errores: **−1/3, 2/3, −1/3**. Cuadrados: 1/9, 4/9, 1/9, que suman 6/9. Divide entre 3: **2/9, más o menos 0.22**.
- c) Entrada 1: −1 + 6 − 3 = **2**. Entrada 2: −4 + 12 − 3 = **5**. Entrada 3: −9 + 18 − 3 = **6**. Toca cada punto exactamente, así que la pérdida de entrenamiento es **0**. Una curva que se dobla con tres perillas siempre puede pasar por tres puntos con entradas distintas.

Solo por la pérdida de entrenamiento: gana la curva (0), luego la recta (2/9) y luego la recta plana (26/9).

**4. Un punto nuevo.**
- a) La recta plana predice **13/3** (más o menos 4.33), como en todos lados, y falla por 8 − 13/3 = **11/3**. Al cuadrado: 121/9, más o menos **13.4**. La recta predice 8 + 1/3 = **25/3** (más o menos 8.33) y falla por **1/3**. Al cuadrado: **1/9**, más o menos 0.11. La curva predice −16 + 24 − 3 = **5** y falla por **3**. Al cuadrado: **9**, que es 81 veces lo de la recta.

La recta falla por menos. La curva tenía puntuación perfecta en el entrenamiento y aun así pierde con el punto nuevo: se dobló para pasar por los pequeños errores de los tres primeros puntos, y esos no se repiten. Eso es sobreajuste. La recta plana ni siquiera se ajusta a los puntos con los que entrenó: eso es subajuste.

- b) A la mitad entre el 5 de la curva y el 25/3 de la recta: (5 + 25/3) ÷ 2 = **20/3**, más o menos 6.67. Con cualquier etiqueta arriba de 20/3 la recta falla por menos. Etiqueta 9: la recta falla por **2/3**, la curva por **4**. La etiqueta 6 queda abajo de 20/3: la recta falla por **7/3** y la curva solo por **1**. La recta gana solo si el punto nuevo sigue subiendo como los primeros tres: un punto nuevo es una prueba diminuta.

**5. Tres conjuntos.**
Después del conjunto de prueba quedan 800: **640** para entrenamiento y **160** para validación. a) Girar las perillas: **entrenamiento**. b) Recta o curva, c) λ y d) cuándo parar: **validación**, porque cada una es una decisión (λ es un hiperparámetro, un ajuste que el entrenamiento mismo no aprende). e) La puntuación final: **prueba**, leída una sola vez, hasta el final.

**6. Leer una tabla de parada temprana.**
- a) La pérdida de entrenamiento baja en cada paso, de 1.609 a 0.363. La de validación baja hasta el paso 4 y luego sube, hasta 1.296 en el paso 8.
- b) Quédate con el **paso 4**, donde la pérdida de validación es la más baja, **1.213**. Ahí p(tapete) es **0.498**, casi exactamente la parte de tapete en las oraciones de validación, 4 de 8 = 0.5. Ese 1.213 coincide con la vara de medir del modelo A del problema 1. Del paso 5 en adelante, cada paso empuja tapete más allá de 0.5, hacia la única oración de entrenamiento y lejos del lenguaje: el modelo memoriza.
- c) No. El paso 4 se eligió por su pérdida de validación más baja, así que esa puntuación lo favorece un poco. Una puntuación final justa viene de un conjunto de prueba, leído una sola vez.
- d) Las revisiones en los pasos 0, 3 y 6 dan 1.436, 1.224 y 1.239. La más baja es la del paso 3: la parada temprana entrega **la copia del paso 3**. Nunca vio el paso 4. Revisar más seguido encuentra una copia mejor, a cambio de más revisiones.

**7. Un cargo sobre una perilla grande.**
- a) La pendiente de los datos es **2z − 12** (la regla de la potencia, como en el episodio 5). La pendiente del cargo es **2λz**.
- b) Con λ = 1/2 la pendiente del cargo es z, así que la suma es 2z − 12 + z = **3z − 12**. Es cero en **z = 4**. (Comprobación: el total (z − 6)² + ½z² es 13.5 en z = 3, **12** en z = 4 y 13.5 en z = 5.) El cargo jaló el fondo de 6 a 4, un tercio del camino hacia cero.
- c) Iguala 2z − 12 + 2λz = 0: 2z(1 + λ) = 12, así que el fondo está en **6 ÷ (1 + λ)**. λ = 0: **6** (sin cargo); λ = 2: **2**; λ = 5: **1**; λ = 11: **1/2**.
- d) λ = 11 jala el fondo de 6 a 1/2: el cargo ahoga a los datos y hay subajuste. λ es un hiperparámetro: lo elige el **conjunto de validación**.

**8. Encuentra el error.**
Riley decidió con el conjunto de prueba: λ = 1 ganó en parte porque su puntuación de prueba tuvo suerte, así que 1.29 lo favorece y no es una puntuación final justa.

Elegida bien, con el conjunto de validación, Riley se queda con **λ = 0.1** (validación **1.33**, la más baja). Luego el conjunto de prueba se lee una sola vez, para ese único modelo: 1.31 en esta tabla inventada. Pero Riley ya vio las cuatro puntuaciones de prueba, así que ese conjunto ya no está intacto: dilo, o aparta datos nuevos como un conjunto de prueba nuevo.

**9. La pérdida para palabras (del episodio 7).**
- a) (0.916 + 2.303) ÷ 2 = 3.219 ÷ 2 = 1.6095, más o menos **1.61 nats**.
- b) e<sup>1.609</sup> = **5.0**. Comprobación: 0.4 × 0.1 = 0.04, √0.04 = 0.2, y 1 ÷ 0.2 = **5**. Igual.

**10. El decaimiento de pesos como un encogimiento.**
- a) 1 − 2 × 0.1 × 1 = **0.8**.
- b) 0.8¹⁰ = **0.107**. Sin que los datos empujen de regreso, el cargo, por sí solo, encoge una perilla a cerca de una décima en diez pasos.
- c) z = 0.8z − 0.1(2z − 12) = 0.8z − 0.2z + 1.2 = 0.6z + 1.2. Así que 0.4z = 1.2 y z = **3**. Eso es 6 ÷ (1 + λ) con λ = 1, el fondo que encontraste en el problema 7.
