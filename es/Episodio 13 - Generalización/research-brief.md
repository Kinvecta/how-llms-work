# Episodio 13: Generalización

**Serie:** Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers
**Duración:** 20:33 (video en inglés)
**Complemento:** notebook de Colab "Episodio 13 - Generalización" (los diez pasos de la apertura; a dónde se fue la probabilidad que sobró; las dos pérdidas reservadas a mano; Pon a prueba lo aprendido 1; los tres puntos del episodio 7 con la recta plana, la recta B y la curva, las tres perillas de la curva resueltas a partir de los puntos, el punto nuevo y "¿tuvo suerte el 8?"; tres conjuntos y el ejemplo inventado de espiar; la corrida de parada temprana; el cargo y su fondo 2 ÷ (1 + λ); Pon a prueba lo aprendido 2; el mito; los tres ejercicios de "inténtalo" con respuestas ocultas; una sección "Para ir más allá" sobre perplejidad, sesgo y varianza, más sobre el cargo, y dropout; cada número comprobado con un `assert`).

> **Nota.** La generalización se prometió desde temprano: el episodio 8 advirtió que una pérdida de entrenamiento baja solo dice que el modelo se ajusta a lo que ya ha visto. El video del episodio 8 llama a este tema "episodio diez"; el descenso de gradiente pasó a ser tres episodios (9, 10 y 11) y el momentum tuvo el suyo (12), así que es el episodio 13. El curso tiene 35 episodios; este episodio no renumera nada.
>
> **Formato.** Predecir y luego revelar, como en los episodios 10 a 12: cuatro preguntas terminan cada una con unos segundos de silencio antes de la respuesta (tres apuestas y un paso de "tu turno"), y dos momentos de Pon a prueba lo aprendido, más largos, le piden a quien ve el video que haga una pausa (un conjunto reservado de dos oraciones; tres afirmaciones de verdadero o falso).

---

## Objetivos de aprendizaje

Al terminar este episodio, quien lo vea debe poder:

1. Decir por qué una pérdida de entrenamiento baja, por sí sola, prueba muy poco.
2. Calcular a mano una pérdida reservada: multiplicar cada costo por su cuenta, sumar y dividir.
3. Explicar, con tres puntos y uno nuevo, por qué un modelo con pérdida de entrenamiento de cero todavía puede perder, y distinguir el subajuste del sobreajuste.
4. Decir para qué sirve cada uno de los conjuntos de entrenamiento, de validación y de prueba, y por qué elegir con un conjunto hace que su puntuación favorezca al ganador.
5. Leer un registro de validación y elegir un paso con la parada temprana.
6. Encontrar el fondo de una pérdida con un cargo sobre la perilla, y decir por qué demasiado cargo subajusta.
7. Pesar el mito "si la pérdida de entrenamiento y la reservada están cerca, no se memorizó nada" contra la evidencia.

## Ejemplos corridos

Tres juguetes (véase "Qué es ilustrativo").

- **El modelo de cuatro palabras (modelo A, presentado en el episodio 4; usado otra vez en el episodio 9).** Después de "The cat sat on the" ("El gato se sentó en el"), el lenguaje de juguete da mat (tapete) 0.30, floor (piso) 0.20, sofa (sofá) 0.15 y other (otro) 0.35. El deslizador del episodio 9 mueve solo la puntuación de tapete; las otras tres conservan su proporción de antes. Una oración de entrenamiento, que termina en tapete. Veinte oraciones reservadas con la mezcla del lenguaje: 6 tapete, 4 piso, 3 sofá, 7 otro.
- **Los tres puntos del episodio 7.** (1, 2), (2, 4), (3, 5), con un punto nuevo (4, 8) con el que ningún modelo entrena.
- **Una perilla con un cargo.** La pérdida de los datos (z − 2)², con su fondo en 2, más el cargo λz².

La oración de toda la serie, "The cat sat on the mat because it was tired" ("El gato se sentó en el tapete porque estaba cansado"), no se usa en ningún cálculo de este episodio; regresa en el cierre, para el episodio 14.

## Notación y palabras

| Símbolo o palabra | Significado |
|---|---|
| perilla, parámetro | Un número que el modelo puede girar; parámetro es la palabra formal |
| modelo | Una función con perillas |
| pérdida | La media de una penalización por ejemplo (episodio 7). "Penalización" se usa solo en este sentido |
| sorpresa | La penalización de una palabra: −ln p(la palabra que sí vino después) |
| conjunto de entrenamiento, pérdida de entrenamiento | Los ejemplos que giran las perillas, y la pérdida con ellos |
| reservado, pérdida reservada | Ejemplos que se apartan, y la misma pérdida calculada con ellos. Nunca se da un paso con ellos |
| conjunto de validación | El examen de práctica: reservado, y usado para tomar decisiones |
| conjunto de prueba | El examen final: reservado, y leído una sola vez, al final |
| conjunto de entrenamiento (como la tarea) | El nombre, en la imagen de la estudiante, del conjunto que gira las perillas |
| hiperparámetro | Un ajuste que el entrenamiento mismo no aprende: qué modelo, la tasa de aprendizaje, cuándo parar, λ |
| el aprendiz | El modelo de antes de los diez pasos: da exactamente los números del lenguaje, nunca se entrenó y es nuestra vara de medir |
| el memorizador | El modelo de después de los diez pasos |
| la recta plana, la recta B, la curva | Los tres modelos de la segunda parte, con una, dos y tres perillas. La curva es una parábola |
| u | La entrada ("u = entrada" en pantalla) |
| el cargo, λz² | Un término extra sobre una perilla grande. A menudo se le llama penalización, pero solo mira la perilla, nunca un ejemplo |
| λ (lambda) | Qué tan fuerte es el cargo |
| decaimiento de pesos | El cargo en el entrenamiento: encoge un poco las perillas antes de cada paso de siempre |
| parada temprana | Quédate con las perillas del paso de menor pérdida de validación |
| subajuste | En palabras sencillas: el modelo ni siquiera puede ajustarse a lo que entrena |
| sobreajuste | Una brecha demasiado grande entre el error de entrenamiento y el error de prueba |
| error de prueba, error de generalización | El error con datos nuevos |
| η (eta) | La tasa de aprendizaje. En pantalla solo en la corrida de parada temprana (η = 0.5) |

Se reutilizan: la sorpresa y la entropía (episodio 4), la pendiente de un cuadrado por la regla de la potencia (episodio 5), los tres puntos, la recta B, W y β, −ln 0.30 = 1.204 y los "millones" de perillas (episodio 7), la advertencia sobre una pérdida de entrenamiento baja y "etiqueta = recta + ruido" (episodio 8), el deslizador sobre la puntuación de tapete (episodio 9), la promesa al final del episodio 12.

## Sección 1: Apertura

El episodio 12 terminó con una promesa: "una pérdida de entrenamiento baja, por sí sola, prueba muy poco". El deslizador del episodio 9, con "El gato se sentó en el"; un ejemplo de entrenamiento, que termina en tapete. Diez pasos con tasa de aprendizaje 5 [deducido; el notebook]:

- p(tapete) pasa de 0.30 a 0.984.
- La pérdida de entrenamiento baja de 1.204 a 0.016.
- La pérdida reservada con veinte oraciones nuevas era 1.335 antes de los diez pasos, y 3.624 después: más de dos veces y media donde empezó (3.624 ÷ 1.335 ≈ 2.71) [deducido].

Las apuestas que se ofrecen en pantalla: más baja, más o menos igual, más alta. "El modelo no aprendió más sobre cómo terminan las oraciones. Se aprendió una oración de memoria."

## Sección 2: Conjunto de entrenamiento y conjunto reservado (primera parte)

El conjunto de entrenamiento gira las perillas. Las oraciones reservadas solo sirven para medir: la pérdida reservada es exactamente la misma pérdida, con ellas, y nunca se da un paso con ellas. El nombre de lo que buscamos, de Goodfellow, Bengio y Courville: "The ability to perform well on previously unobserved inputs is called generalization." (es decir, la capacidad de rendir bien con entradas que no se habían observado antes se llama generalización) [S47, §5.2]

**A dónde se fue el resto** [deducido]. Lo que sobra es 1 − 0.984 = 0.016. Solo se movió la puntuación de tapete, así que piso, sofá y otro se lo reparten en su proporción de antes. Juntos tenían 0.70; piso tenía 0.20 de eso, que es 2/7. Así que piso se queda con 2/7 de 0.016 ≈ 0.0046, sofá ≈ 0.0034 y otro, que tenía la mitad, 0.008. Piso pasa de 1 en 5 (0.20) a menos de 1 en 200.

**Veinte oraciones reservadas.** La mezcla 0.30 / 0.20 / 0.15 / 0.35 da 6, 4, 3 y 7 oraciones de 20. Pérdida reservada = (6 S_tapete + 4 S_piso + 3 S_sofá + 7 S_otro) ÷ 20, donde S es la sorpresa: "multiplica cada costo por su cuenta, suma y divide entre veinte".

**El aprendiz** (p = 0.30, 0.20, 0.15, 0.35) [deducido]:

| Palabra | Cuenta | Sorpresa | Producto |
|---|---|---|---|
| tapete | 6 | 1.204 (episodio 7) | 7.224 |
| piso | 4 | 1.609 | 6.436 |
| sofá | 3 | 1.897 | 5.691 |
| otro | 7 | 1.050 | 7.350 |
| total | 20 | | 26.701 |

26.701 ÷ 20 = 1.33505 ≈ 1.335. El total es la suma exacta de los productos que se dicen en voz alta.

**El memorizador** (p = 0.984, 0.0046, 0.0034, 0.008), como se dice y se muestra [deducido]:

| Palabra | Cuenta | Sorpresa | Producto |
|---|---|---|---|
| tapete | 6 | 0.016 | 0.096 ≈ 0.1 |
| piso | 4 | 5.39 | 21.56 ≈ 21.6 |
| sofá | 3 | 5.68 | 17.04 ≈ 17.0 ("unos diecisiete") |
| otro | 7 | 4.83 | 33.81 ≈ 33.8 |
| total | 20 | | 72.5 |

72.5 ÷ 20 = 3.625. Sin redondear (total exacto 72.4715), la pérdida reservada es 3.624. Con tres decimales, las tres sorpresas grandes son 5.388, 5.675 y 4.828. Seis oraciones salieron más baratas; catorce salieron mucho más caras, y cada oración que no es de tapete cuesta "unos cinco".

**Por qué la pérdida de entrenamiento nos engañó.** Se midió con la única oración con la que entrenó el modelo. El 1.335 del aprendiz es la entropía H de esta mezcla del episodio 4: ningún modelo saca menos con estas oraciones [deducido; episodio 4].

## Pon a prueba lo aprendido 1

Un conjunto reservado de dos oraciones, "… tapete" y "… piso" [deducido]. Aprendiz: (1.204 + 1.609) ÷ 2 = 2.813 ÷ 2 ≈ 1.41. Memorizador: (0.016 + 5.388) ÷ 2 = 5.404 ÷ 2 ≈ 2.70. Gana el aprendiz, incluso con este conjunto diminuto.

## Sección 3: Tres puntos, tres modelos (segunda parte)

Los puntos del episodio 7, (1, 2), (2, 4), (3, 5) [episodio 7]. Tres modelos, cada uno con una perilla más que el anterior [deducido]:

- **La recta plana** (una perilla, su altura). La mejor altura es la etiqueta media, 11/3 ≈ 3.67. Errores −5/3, 1/3, 4/3; cuadrados 25/9, 1/9, 16/9; suma 42/9; ÷ 3 = 14/9 ≈ 1.56.
- **La recta B** (dos perillas, W y β), ŷ = 1.5u + 2/3: pérdida de entrenamiento 1/18 ≈ 0.056, errores −1/6, +1/3, −1/6 [episodio 7].
- **La curva** (tres perillas, una parábola), ŷ = −½u² + 3½u − 1. En u = 1: −½ + 3½ − 1 = 2. En u = 2: −2 + 7 − 1 = 4. En u = 3 (el turno de quien ve): −4½ + 10½ − 1 = 5. Pérdida de entrenamiento 0. "Esos tres números son sus tres perillas; el notebook muestra de dónde salen": el notebook resuelve las tres ecuaciones por resta.

"Una curva que se dobla con tres perillas siempre puede pasar por tres puntos, mientras sus entradas sean distintas": las tres ecuaciones tienen una sola solución exactamente cuando (u₂ − u₁)(u₃ − u₁)(u₃ − u₂) no es cero [deducido]. Solo por la pérdida de entrenamiento: 14/9, 1/18, 0.

**El punto nuevo** (4, 8), con el que nunca se entrenó [deducido]. Las apuestas que se ofrecen en pantalla: la recta plana, la recta B, la curva perfecta.

| Modelo | Predicción | Falla | Al cuadrado |
|---|---|---|---|
| Recta plana | 11/3 | 13/3 | 169/9 ≈ 18.8 |
| Recta B | 6 + 2/3 = 20/3 | 4/3 | 16/9 ≈ 1.78 |
| La curva | −8 + 14 − 1 = 5 | 3 | 9 (≈ 5 × la de la recta B) |

Con 1, 2, 3 perillas: pérdida de entrenamiento 1.56 → 0.056 → 0 (solo baja); pérdida del punto nuevo 18.8 → 1.78 → 9 (baja y luego sube).

**Subajuste y sobreajuste.** "Underfitting occurs when the model is not able to obtain a sufficiently low error value on the training set." (es decir, hay subajuste cuando el modelo no logra un valor de error suficientemente bajo en el conjunto de entrenamiento) "Overfitting occurs when the gap between the training error and test error is too large." (es decir, hay sobreajuste cuando la brecha entre el error de entrenamiento y el error de prueba es demasiado grande) [S47, §5.2] El episodio explica lo primero como "ni siquiera puede ajustarse a lo que entrena" (la recta plana), y el error de prueba como el error con datos nuevos (la curva: cero en los puntos que vio, nueve en el nuevo).

**¿Tuvo suerte el 8?** [deducido] Etiqueta 7: la recta B falla por 1/3, la curva por 2. Etiqueta 9: la recta B por 7/3, la curva por 4. La recta B le gana a la curva con cualquier etiqueta arriba de 35/6 ≈ 5.83, el punto medio entre 5 y 20/3; el video lo dice como "mientras el punto nuevo siga subiendo como los primeros tres". (Una etiqueta de 5 favorecería a la curva; esto no se dice en voz alta.) El episodio 8 imaginaba cada etiqueta como una recta más un poco de ruido al azar; los errores de la recta B, −1/6, +1/3, −1/6, se parecen a ese ruido. "Se ajustó al ruido, y el ruido no se repite con datos nuevos."

**El error fácil.** "Leer una pérdida de entrenamiento de cero como un modelo perfecto." Con tantas perillas como ejemplos, el cero puede salir gratis. El episodio 7 dijo que un modelo de lenguaje tiene millones de perillas; el GPT-2 más grande (GPT-2 XL) tiene 1,500 millones de parámetros [S70, §2.1]. El error y su redacción son nuestros.

## Sección 4: Tres conjuntos (tercera parte)

La imagen de la estudiante: el conjunto de entrenamiento es la tarea (gira las perillas), el conjunto de validación es el examen de práctica (toma las decisiones: qué modelo, qué tasa de aprendizaje, cuándo parar) y el conjunto de prueba es el examen final (se lee una sola vez, al final). Los ajustes como estos son hiperparámetros [S47, §5.3].

Una tarjeta solo de pantalla, con el rótulo "Con el conjunto de prueba aparte, el resto se divide:", cita a Goodfellow et al.: "Typically, one uses about 80 percent of the training data for training and 20 percent for validation." (es decir, por lo general se usa más o menos 80 por ciento de los datos de entrenamiento para entrenar y 20 por ciento para validar) [S47, §5.3]

**Elegir lo desgasta.** Tres modelos igual de buenos, con puntuación verdadera 2 cada uno; con un conjunto de validación pequeño, la suerte les da 1.9, 2.1 y 2.0. Nos quedamos con el 1.9, y su puntuación lo favorece. Estos números son inventados, y el video lo dice. El libro de texto: "the validation set error will underestimate the generalization error" (es decir, el error en el conjunto de validación subestimará el error de generalización) [S47, §5.3].

**Sin espiar.** "It is important that the test examples are not used in any way to make choices about the model, including its hyperparameters." (es decir, es importante que los ejemplos de prueba no se usen de ninguna manera para tomar decisiones sobre el modelo, incluidos sus hiperparámetros) [S47, §5.3] Espiar es como ver el examen final antes de tiempo: miras la puntuación de prueba, cambias algo, vuelves a mirar, y el conjunto de prueba se convierte sin avisar en un segundo conjunto de validación. "La validación elige. La prueba reporta, una sola vez."

## Sección 5: Parada temprana

Una corrida nueva del mismo modelo [deducido]. Tapete empieza en 0.10; los demás conservan la proporción del lenguaje (0.257, 0.193, 0.450), así que "esta vez el modelo empieza mal". Entrena con la única oración de "tapete" con tasa de aprendizaje η = 0.5; las veinte oraciones son el conjunto de validación. Un paso es z ← z + η (1 − p(tapete)), donde z es la puntuación de tapete: la pendiente de −ln p(tapete) es −(1 − p(tapete)) [deducido; el notebook]. La pérdida de entrenamiento en el paso 0 es −ln 0.1 = ln 10 = 2.303 [episodio 7].

| Paso | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| p(tapete) | 0.100 | 0.148 | 0.211 | 0.284 | 0.362 | 0.438 | 0.508 | 0.569 | 0.621 |
| entrenamiento | 2.303 | 1.908 | 1.558 | 1.260 | 1.017 | 0.826 | 0.677 | 0.564 | 0.477 |
| validación | 1.489 | 1.409 | 1.357 | 1.336 | 1.344 | 1.375 | 1.424 | 1.483 | 1.546 |

- La pérdida de entrenamiento baja en cada paso. Solo se dicen en voz alta los pasos 0 a 2 de validación antes de la pregunta "¿La pérdida de validación sigue bajando hasta el paso ocho?"
- Quédate con el paso 3 (validación 1.336). Ahí p(tapete) es 0.284, cerca de la parte de tapete en las oraciones de validación, 6 de 20 = 0.30. p(tapete) sube en cada paso, hacia la única oración de entrenamiento; hasta el paso 3 eso también la acerca a 0.30, y pasa de 0.30 entre los pasos 3 y 4. Del paso 4 en adelante, el modelo está memorizando.
- La puntuación de validación del paso 3 se usó para elegir, así que lo favorece un poco; una puntuación final justa necesita un conjunto de prueba.

**La receta.** Cada cierto tiempo, revisa la pérdida de validación; en cada nuevo mínimo, guarda una copia de las perillas; al final, entrega la mejor copia, no la última. Goodfellow et al. llaman a la parada temprana "probably the most commonly used form of regularization in deep learning" (es decir, probablemente la forma de regularización más usada en el aprendizaje profundo) [S66, §7.8], y definen la regularización como "any modification we make to a learning algorithm that is intended to reduce its generalization error but not its training error" (es decir, cualquier modificación que le hagamos a un algoritmo de aprendizaje con la intención de reducir su error de generalización pero no su error de entrenamiento) [S47, §5.2.2]. La parada temprana deja la pérdida de entrenamiento más alta a propósito.

## Sección 6: Un cargo sobre las perillas grandes

La pérdida de los datos (z − 2)², fondo en 2. Suma el cargo λz² [deducido]:

- Pendientes (la regla de la potencia del episodio 5): 2·z − 4 para los datos, 2·λ·z para el cargo.
- λ = 1: las dos pendientes suman 4·z − 4, que es cero en z = 1, "a la mitad del camino hacia cero".
- En general el fondo cae en 2 ÷ (1 + λ): λ = 0, ¼, 1, 9 dan 2, 1.6, 1, 0.2.
- λ = 9 subajusta: el cargo ahoga a los datos. λ es un hiperparámetro, que se elige con el conjunto de validación.

**Por qué ayudan las perillas chicas.** La curva se dobla porque la perilla delante de u² es −½. La recta B es la misma regla con esa perilla en 0. Ponle cargo a esa perilla, y la curva se dobla solo hasta donde los datos lo paguen [deducido; el notebook solo le pone cargo a la perilla de doblez].

**Decaimiento de pesos.** En el entrenamiento, el cargo encoge un poco las perillas antes de cada paso de siempre. Una nota al pie solo de pantalla cita a Goodfellow et al. sobre su efecto: "to multiplicatively shrink the weight vector by a constant factor on each step" (es decir, encoger el vector de pesos multiplicándolo por un factor constante en cada paso) [S66, §7.1.1]. (No se dice en voz alta: con η = 0.1 y λ = 1, cada perilla conserva 0.8 de sí misma antes del paso de siempre [deducido; el notebook].)

## Pon a prueba lo aprendido 2

Verdadero o falso, con una razón [deducido]:

1. "Un modelo con pérdida de entrenamiento de cero es el mejor modelo." Falso: la curva tuvo 0 en el entrenamiento y 9 en el punto nuevo, contra 1.78 de la recta B.
2. "Una vez que elegiste un modelo con el conjunto de validación, su pérdida de validación es una puntuación final justa." Falso: elegir favorece al ganador; la puntuación justa es la del conjunto de prueba, leído una sola vez.
3. "Una λ demasiado grande puede hacer que un modelo se subajuste." Verdadero: λ = 9 jala el fondo de 2 a 0.2.

## Sección 7: Mito

**El mito.** "Si la pérdida de entrenamiento y la pérdida reservada están cerca, el modelo no memorizó nada."

**A favor.** Una brecha pequeña quiere decir que el texto nuevo le va más o menos igual que el viejo, en promedio.

**En contra.** Carlini et al.: "GPT-2 does not overfit: the training loss is only roughly 10% smaller than the test loss across all model sizes." (es decir, GPT-2 no se sobreajusta: la pérdida de entrenamiento es solo más o menos 10% menor que la pérdida de prueba en todos los tamaños de modelo) [S70, §2.1] Y sin embargo hicieron que GPT-2 generara mucho texto (600,000 muestras), escogieron las 1,800 con más probabilidad de estar memorizadas (las 100 mejores de cada una de 3 × 6 maneras de generar y ordenar) y las revisaron: 604 eran texto de entrenamiento, palabra por palabra [S70, §§6.1–6.2]. El video nunca lo presenta como una tasa. "Un promedio puede esconder unos cuantos textos aprendidos de memoria."

## Sección 8: Lo que hoy no demuestra

- Los ejemplos son de juguete: una perilla, una oración de entrenamiento, tres puntos.
- El primer modelo de la primera parte empezó en el mejor punto posible, así que entrenar con una oración solo podía perjudicarlo. Una corrida real a menudo baja primero y luego sube, como en la sección 5.
- Un punto nuevo es una prueba diminuta.
- La forma de bajar y luego subir no es toda la historia. Belkin et al. reportan que el error reservado vuelve a bajar cuando se sigue agregando capacidad más allá del punto en que se ajusta exactamente a los datos de entrenamiento, para algunos modelos: "increasing model capacity beyond the point of interpolation results in improved performance" (es decir, aumentar la capacidad del modelo más allá del punto de interpolación da un mejor desempeño) [S67, resumen]. Si eso vale para los modelos de lenguaje, no está resuelto. El video nombra y parafrasea este trabajo, y no lo cita.
- El notebook también resuelve dos ideas que el video se salta: el sesgo y la varianza, y el dropout.

## Cierre

Siguiente: episodio 14, Convertir texto en ejemplos de entrenamiento. La oración de siempre se convierte en muchas preguntas de la siguiente palabra. "Con más ejemplos, y más variados, memorizar se vuelve mucho más difícil" es una afirmación de sentido común del propio episodio, sin fuente en pantalla. La pregunta para los comentarios: "En la apertura, ¿cuál fue tu apuesta: más baja, más o menos igual o más alta?"

## Qué es ilustrativo

- **Los tres ejemplos son de juguete.** El lenguaje de cuatro palabras, la única oración de entrenamiento, los tres puntos y el cargo de una perilla se eligieron para poder hacer cada paso a mano. Ninguno es la pérdida de un modelo real.
- **El aprendiz es el mejor caso a propósito.** Da exactamente los números del lenguaje, así que ningún modelo puede ganarle con las veinte oraciones, y cualquier entrenamiento con una sola oración solo puede empeorarlo ahí. Por eso la pérdida reservada de la apertura solo sube.
- **Los ajustes de la corrida de parada temprana están elegidos.** El inicio en 0.10 y η = 0.5 se escogieron para que la pérdida de validación baje y luego suba dentro de ocho pasos. El paso 3 pertenece a esta corrida, no al entrenamiento en general.
- **Los números de espiar son inventados.** 1.9, 2.1 y 2.0 (puntuación verdadera 2) solo muestran la idea, y el video lo dice.
- **El punto nuevo es un solo punto.** La recta B gana con etiquetas arriba de más o menos 5.83; abajo de eso, ganaría la curva. La lección es el patrón, no el número.
- **El cargo actúa sobre una perilla.** Los modelos reales le ponen cargo a muchas perillas a la vez (y por lo general no a los sesgos); el fondo 2 ÷ (1 + λ) pertenece a este juguete.
- **Los números de GPT-2 son reales**, de Carlini et al., y solo describen a GPT-2: 1,500 millones de parámetros, más o menos 10%, 1,800 y 604.
- **La perplejidad se recortó del video por el tiempo.** El notebook todavía la tiene (el aprendiz 3.80, el memorizador 37.5, unas diez veces), en "Para ir más allá".

## Números deducidos (todos comprobados con un assert en el notebook)

| Cantidad | Cálculo | Valor |
|---|---|---|
| Diez pasos, tasa de aprendizaje 5 | el deslizador del episodio 9 | p(tapete) 0.30 → 0.984; pérdida de entrenamiento 1.204 → 0.016 |
| Pérdida reservada, antes y después | las veinte oraciones | 1.335 → 3.624; razón ≈ 2.71 |
| Lo que sobra | 1 − 0.984 | 0.016 |
| Reparto de lo que sobra | 2/7, la proporción de antes, la mitad | piso 0.0046, sofá 0.0034, otro 0.008 |
| Cuentas reservadas | 20 × la mezcla | 6, 4, 3, 7 |
| El aprendiz | 7.224 + 6.436 + 5.691 + 7.350 | 26.701; ÷ 20 ≈ 1.335 |
| El memorizador | 0.1 + 21.6 + 17.0 + 33.8 | 72.5; ÷ 20 = 3.625; sin redondear 3.624 |
| Pon a prueba lo aprendido 1 | 2.813 ÷ 2; 5.404 ÷ 2 | 1.41; 2.70 |
| Recta plana | etiqueta media 11/3 | pérdida de entrenamiento 14/9 ≈ 1.56 |
| Recta B | 1.5u + 2/3 | pérdida de entrenamiento 1/18 ≈ 0.056 |
| La curva | −½u² + 3½u − 1 | 2, 4, 5; pérdida de entrenamiento 0 |
| Punto nuevo (4, 8) | predicciones 11/3, 20/3, 5 | fallas al cuadrado 169/9 ≈ 18.8, 16/9 ≈ 1.78, 9 |
| Etiquetas 7 y 9 | fallas | 1/3 y 2; 7/3 y 4 |
| La recta B le gana a la curva | arriba del punto medio entre 5 y 20/3 | 35/6 ≈ 5.83 |
| Corrida de parada temprana | η = 0.5, inicio 0.10 | validación más baja en el paso 3: 1.336, p(tapete) 0.284 |
| El cargo | 2z − 4 + 2λz = 0 | fondo 2 ÷ (1 + λ): 2, 1.6, 1, 0.2 para λ = 0, ¼, 1, 9 |
| Inténtalo esta semana, ejercicio 1 | etiqueta 6 | fallas 7/3, 2/3, 1: la recta B es la que menos |
| Inténtalo esta semana, ejercicio 3 | λ = 1/3 | fondo 1.5 |

La respuesta del segundo ejercicio de "inténtalo esta semana" (tres pasos en lugar de diez) no se dice en el video. Está en el notebook, detrás de la celda marcada Respuestas.

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S47 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 5, §5.2, §5.2.2, §5.3. https://www.deeplearningbook.org/contents/ml.html | §5.2: "The ability to perform well on previously unobserved inputs is called generalization." · "Underfitting occurs when the model is not able to obtain a sufficiently low error value on the training set." · "Overfitting occurs when the gap between the training error and test error is too large." §5.2.2: "any modification we make to a learning algorithm that is intended to reduce its generalization error but not its training error". §5.3: "Typically, one uses about 80 percent of the training data for training and 20 percent for validation." · "the validation set error will underestimate the generalization error" · "It is important that the test examples are not used in any way to make choices about the model, including its hyperparameters." |
| S66 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 7, §7.1.1, §7.8. https://www.deeplearningbook.org/contents/regularization.html | §7.1.1: weight decay's effect, "to multiplicatively shrink the weight vector by a constant factor on each step". §7.8: early stopping is "probably the most commonly used form of regularization in deep learning" |
| S70 | Carlini et al., "Extracting Training Data from Large Language Models," arXiv:2012.07805 (v2), §2.1, §§6.1–6.2. https://arxiv.org/abs/2012.07805 | §2.1: "GPT-2 does not overfit: the training loss is only roughly 10% smaller than the test loss across all model sizes."; GPT-2 XL, the largest GPT-2, has 1.5 billion parameters. §§6.1–6.2: 1,800 selected samples, 604 memorized training examples |
| S67 | Belkin, Hsu, Ma and Mandal, "Reconciling modern machine-learning practice and the classical bias–variance trade-off," *PNAS* 116 (2019), 15849–15854. https://doi.org/10.1073/pnas.1903070116 | Held-out error can fall again past the point of fitting the training data exactly, for some models. Abstract: "increasing model capacity beyond the point of interpolation results in improved performance". Named and paraphrased in the video, not quoted |

Cada frase citada es corta y se revisó palabra por palabra contra la fuente. Los números de sección se dan porque los números de página cambian entre versiones. Todo lo demás en el episodio es aritmética sobre los ejemplos de juguete, marcada [deducido] arriba y comprobada con un assert en el notebook.

Referencias a episodios: episodio 4 (el modelo A de juguete de cuatro palabras, tapete 0.30 / piso 0.20 / sofá 0.15 / otro 0.35, no las mediciones de GPT-2 del episodio 1; entropía, 1.335), episodio 5 (pendientes por la regla de la potencia), episodio 7 (los tres puntos, la recta B y su 1/18, W y β, −ln 0.30 = 1.204, los "millones" de perillas), episodio 8 (la advertencia sobre una pérdida de entrenamiento baja; etiqueta = recta + ruido), episodio 9 (el deslizador sobre la puntuación de tapete), episodio 12 (la promesa en su cierre).

**Siguiente.** Episodio 14, Convertir texto en ejemplos de entrenamiento: cómo una oración se convierte en muchas preguntas de la siguiente palabra. Su notebook para adelantarte es [Episode 14 - Training Examples](../../notebooks/Episode%2014%20-%20Training%20Examples.ipynb) (en inglés).
