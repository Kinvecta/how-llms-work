# Programa del curso

**Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers** es un curso gratuito en video de 35 episodios, en seis partes. Empieza con "¿qué es un LLM?" y construye cada pieza desde las matemáticas, hasta llegar a un transformer que funciona y a cómo se entrenan, se escalan y se evalúan los modelos.

[Lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug) · [tráiler de la serie](https://youtu.be/k53jY7kW7eA) · [glosario y notación](glosario.md) · [empieza donde estás](empieza-donde-estas.md) · [playgrounds](https://kinvecta.github.io/how-llms-work/es/interactivo/) · [in English](../course/README.md) · [regresar al README](README.md)

**Cómo va el curso:** los episodios 1 al 13 ya salieron, cada uno con su página, diapositivas, transcripción, informe de investigación y notebook. En español ya están las páginas, las hojas de ejercicios, los resúmenes, los informes, los notebooks y los playgrounds de los 13; hay video en español de los episodios 1 al 6, y los de los episodios 7 al 13 llegan próximamente. Los notebooks de los episodios 14 al 20 ya están listos antes que sus videos (en inglés). Los episodios 21 al 35 están planeados.

## Cómo funciona cada episodio

- **Primero, en palabras sencillas, con una imagen que ya conoces.** Después, un **Laboratorio de matemáticas** desarrolla la deducción para quien la quiera.
- **Una oración que nos acompaña**, "The cat sat on the mat because it was tired." ("El gato se sentó en el tapete porque estaba cansado."), se tokeniza, se convierte en embeddings, pasa por la atención y sirve para generar texto a lo largo de toda la serie.
- **Un notebook complementario** reproduce cada número que ves en pantalla, con un `assert` en cada uno.
- **Un informe de investigación** reúne las fuentes detrás de cada afirmación.
- **La notación se fija una vez y no cambia.** Un símbolo que aparece en un episodio significa lo mismo en todos los que siguen. El [glosario](glosario.md) reúne los símbolos y los términos clave.

## Al terminar la serie vas a poder

1. Explicar qué calcula un LLM, con palabras y como ecuación, y cómo se genera texto a partir de eso.
2. Hacer las matemáticas sobre las que se construye el transformer: vectores, matrices, probabilidad, entropía y la regla de la cadena del cálculo.
3. Entrenar una red pequeña de principio a fin y explicar cada paso: pérdida, gradientes, retropropagación y el optimizador.
4. Explicar la tokenización, los embeddings, la atención y el bloque transformer, y construir un GPT diminuto.
5. Describir cómo se preentrenan, se escalan, se postentrenan y se evalúan los modelos reales, y en qué fallan.

## Para quién es

Para personas curiosas, estudiantes y profesionales que quieren entender los LLM más allá de las palabras de moda. Con el álgebra de la preparatoria alcanza para empezar; todas las demás matemáticas se construyen en la serie. En Colab, los notebooks no necesitan instalación.

## Episodios

Toca un título para abrir la página del episodio. La duración de cada video está en su página y en la [tabla de videos](README.md#los-videos-en-español).

| # | Parte | Episodio | Notebook | Video |
|:--:|:--:|---|---|---|
| 1 | I | **[Qué es realmente un LLM](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/)**<br><sub>El modelo como una función que va del texto hasta ahora a una probabilidad para cada siguiente token; la generación como un ciclo; cómo se ajustan las perillas; tres afirmaciones, revisadas</sub> | [notebook](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb) | [video](https://youtu.be/bCpj4ApGjfk) |
| 2 | I | **[Vectores: cómo decide un modelo que dos palabras se parecen](Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/)**<br><sub>Las palabras como listas de números; producto punto, longitud, similitud coseno</sub> | [notebook](Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/notebook.ipynb) | [video](https://youtu.be/-x8oTuH07MQ) |
| 3 | I | **[Matrices como máquinas](Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/)**<br><sub>Una matriz como una máquina que transforma vectores; pesos y sesgos</sub> | [notebook](Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/notebook.ipynb) | [video](https://youtu.be/xzxNgb1iA9s) |
| 4 | I | **[Probabilidad, entropía y perplejidad, resueltas a mano](Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/)**<br><sub>Distribuciones, softmax, sorpresa, entropía cruzada y perplejidad</sub> | [notebook](Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb) | [video](https://youtu.be/eG2uJ_21SJU) |
| 5 | I | **[Cálculo para el aprendizaje, 1 de 2: derivadas y la regla de la cadena, a mano](Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/)**<br><sub>La derivada como pendiente, la regla de la potencia demostrada, la regla de la cadena del cálculo y la regla del cociente aplicadas al softmax</sub> | [notebook](Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb) | [video](https://youtu.be/_1gPsO11-Ek) |
| 6 | I | **[Cálculo para el aprendizaje, 2 de 2: el gradiente y el paso, a mano](Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/)**<br><sub>Derivadas parciales, el gradiente, la subida más empinada y el límite del tamaño de paso que pone la curvatura</sub> | [notebook](Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/notebook.ipynb) | [video](https://youtu.be/SQzDj2jtptc) |
| 7 | II | **[Qué significa aprender, 1 de 2: la pérdida, a mano](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/)**<br><sub>Parámetros, entrenamiento e inferencia; error cuadrático medio y entropía cruzada a mano; la pérdida como media, y la perplejidad</sub> | [notebook](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb) | [video (en inglés)](https://youtu.be/ia7aFhn_20k) |
| 8 | II | **[Qué significa aprender, 2 de 2: máxima verosimilitud, a mano](Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/)**<br><sub>Por qué estas dos pérdidas: la verosimilitud, su logaritmo y su media, el caso gaussiano, y cuándo no basta una pérdida de entrenamiento baja</sub> | [notebook](Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb) | [video (en inglés)](https://youtu.be/u1bSbpKfF6g) |
| 9 | II | **[Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano](Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/)**<br><sub>La regla de actualización, el factor 1 − 2ηκ, qué tasas de aprendizaje se asientan, rebotan o se disparan, y por qué la dirección más empinada pone el límite</sub> | [notebook](Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb) | [video (en inglés)](https://youtu.be/9H0EDfR4wFo) |
| 10 | II | **[Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes](Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/)**<br><sub>El gradiente punto por punto, por qué la misma η se asienta con una media y explota con una suma, y los minilotes (en inglés, mini-batches): sin sesgo, con un ruido que baja como 1/tamaño del lote</sub> | [notebook](Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb) | [video (en inglés)](https://youtu.be/775cpR2pelw) |
| 11 | II | **[Dónde se atora el descenso de gradiente](Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/)**<br><sub>Pendiente cero no siempre es el fondo: el punto silla, el tramo plano, dos valles donde el inicio decide el final, qué hace el ruido de los minilotes, y el mito de que el descenso de gradiente siempre llega a la mejor respuesta</sub> | [notebook](Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb) | [video (en inglés)](https://youtu.be/eEh0VeqEbX4) |
| 12 | II | **[El momentum, a mano](Episodio%2012%20-%20El%20momentum%2C%20a%20mano/)**<br><sub>La regla del momentum, o impulso, en dos líneas, una pelota que conserva parte de su último paso: dónde se estabiliza su velocidad en el tramo plano, por qué se pasa del fondo de un valle, cómo calma la perilla empinada del tazón alargado y acelera la suave, y lo que no puede hacer en el punto silla ni en los dos valles</sub> | [notebook](Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb) | [video (en inglés)](https://youtu.be/NdmZ15SWEsU) |
| 13 | II | **[Generalización: sobreajuste, validación, regularización](Episodio%2013%20-%20Generalizaci%C3%B3n/)**<br><sub>Por qué una pérdida de entrenamiento baja, por sí sola, prueba muy poco: la pérdida con datos reservados a mano, una curva con calificación perfecta en entrenamiento que pierde con un punto nuevo, subajuste y sobreajuste, los conjuntos de entrenamiento, validación y prueba, la parada temprana, y un cargo a las perillas grandes (decaimiento de pesos; en inglés, *weight decay*)</sub> | [notebook](Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb) | [video (en inglés)](https://youtu.be/PQ_nZeg30SM) |
| 14 | II | **Convertir texto en ejemplos de entrenamiento**<br><sub>Cómo una página de texto se vuelve muchas preguntas de siguiente token</sub> | [notebook (en inglés)](../notebooks/Episode%2014%20-%20Training%20Examples.ipynb) | video en producción |
| 15 | II | **Tokens y embeddings**<br><sub>Codificación por pares de bytes (en inglés, *byte-pair encoding*) y la tabla de embeddings</sub> | [notebook (en inglés)](../notebooks/Episode%2015%20-%20Tokens%20and%20Embeddings.ipynb) | video en producción |
| 16 | III | **La neurona artificial y las funciones de activación**<br><sub>Sumas ponderadas, sesgos y el doblez (ReLU, GELU) que hace útil la profundidad</sub> | [notebook (en inglés)](../notebooks/Episode%2016%20-%20Neuron%20and%20Activations.ipynb) | video en producción |
| 17 | III | **Redes profundas y retropropagación**<br><sub>Las capas, y cómo la culpa fluye hacia atrás a través de ellas</sub> | [notebook (en inglés)](../notebooks/Episode%2017%20-%20Backpropagation.ipynb) | video en producción |
| 18 | III | **Entrenar una red de principio a fin**<br><sub>Juntar las piezas: datos, propagación hacia adelante, pérdida, gradientes, optimizador</sub> | [notebook (en inglés)](../notebooks/Episode%2018%20-%20Training%20End%20to%20End.ipynb) | video en producción |
| 19 | III | **Qué aprenden las redes: representaciones**<br><sub>Sondear qué codifican las capas ocultas</sub> | [notebook (en inglés)](../notebooks/Episode%2019%20-%20Representations.ipynb) | video en producción |
| 20 | IV | **Antes de los transformers: contar palabras**<br><sub>Modelos de n-gramas, suavizado, y lo que contar puede y no puede hacer</sub> | [notebook (en inglés)](../notebooks/Episode%2020%20-%20Counting%20Words.ipynb) | video en producción |
| 21–27 | IV | **El transformer**<br><sub>Redes recurrentes, atención, el bloque transformer, muestreo y temperatura, y construir un GPT diminuto</sub> | con cada episodio | planeado |
| 28–31 | V | **Construir y escalar un modelo**<br><sub>Preentrenamiento, leyes de escalamiento, entrenamiento a gran escala y postentrenamiento (ajuste con instrucciones, retroalimentación humana, RL para razonamiento)</sub> | con cada episodio | planeado |
| 32–35 | VI | **Más allá de lo básico**<br><sub>Arquitecturas nuevas, sistemas con LLM, cómo fallan los LLM (incluida la memorización), y evaluación y gobernanza</sub> | con cada episodio | planeado |

Los temas y el orden de los episodios después del episodio 20 pueden cambiar durante la producción. Los notebooks de los episodios 14 al 20 se publican antes que los videos; sus números coinciden con la investigación de cada episodio, y los videos vendrán después.

**Si viste una versión anterior de este programa,** los números cambiaron. Cuatro temas crecieron para que cada paso se pudiera resolver a mano, y cada división empujó hacia adelante los episodios siguientes:

- Cálculo para el aprendizaje se volvió dos episodios (5 y 6).
- Qué significa aprender se volvió dos episodios (7 y 8).
- Descenso de gradiente se volvió tres episodios (9, 10 y 11).
- El momentum, que primero iba dentro del episodio 11, tiene ahora su propio episodio (12).

Ahora el curso tiene 35 episodios, y los números de esta página son los actuales.

## Las seis partes

| Parte | Título | Episodios |
|:--:|---|---|
| I | Fundamentos | 1–6: qué es un LLM, vectores, matrices, probabilidad, cálculo en dos episodios |
| II | Cómo aprenden las máquinas | 7–15: pérdida y máxima verosimilitud en dos episodios, descenso de gradiente en tres, momentum, generalización, ejemplos de entrenamiento, tokens y embeddings |
| III | Redes neuronales | 16–19: neuronas, retropropagación, entrenamiento, representaciones |
| IV | El transformer | 20–27: n-gramas, redes recurrentes, atención, el bloque transformer, construir un GPT diminuto |
| V | Construir y escalar un modelo | 28–31: preentrenamiento, leyes de escalamiento, entrenamiento a gran escala, postentrenamiento |
| VI | Más allá de lo básico | 32–35: arquitecturas nuevas, sistemas con LLM, cómo fallan los LLM, evaluación y gobernanza |

## Mira los episodios

Una tarjeta por cada episodio publicado: de qué trata y la idea que te llevas. Velos en orden en la [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug); los episodios nuevos se agregan conforme salen. Los episodios 7 al 13 todavía no tienen video en español, así que sus tarjetas enlazan el video en inglés.

### Episodio 1 · Qué es realmente un LLM

**Duración:** 14:01 · **Parte I:** Fundamentos · [Ver en YouTube](https://youtu.be/bCpj4ApGjfk) · [Materiales →](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/)

Le di a un modelo de lenguaje pequeño cinco palabras, "The cat sat on the" ("El gato se sentó en el"), y me devolvió una probabilidad para cada token posible que podía seguir. "Mat" ("tapete") quedó en el lugar 31. Abrimos la caja: los parámetros aprendidos, la única función que calcula un LLM, el ciclo que convierte una distribución en texto, cómo se ajustan las perillas, y qué dice la evidencia sobre la memorización, las representaciones internas y la comprensión.

**La idea que te llevas:** *Un LLM es una función que va del texto hasta ahora a una probabilidad para cada siguiente token. La predicción es el objetivo; la capacidad es lo que ese objetivo premia.*

### Episodio 2 · Vectores: cómo decide un modelo que dos palabras se parecen

**Duración:** 14:55 · **Parte I:** Fundamentos · [Ver en YouTube](https://youtu.be/-x8oTuH07MQ) · [Materiales →](Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/)

Tres palabras: gato, tapete, cansado. ¿Cuáles dos se parecen más? Un modelo no lo puede buscar; tiene una lista de números para cada palabra y un solo cálculo. Hacemos ese cálculo a mano: el producto punto, la norma, la similitud coseno y la prueba de escala que muestra por qué dividimos, y luego los dos lugares donde te engaña: el resultado de rey − hombre + mujer y el mito de que "cerca quiere decir parecido".

**La idea que te llevas:** *La similitud coseno conserva la dirección y descarta la longitud. Es una vara de medir, y unas cuantas coordenadas grandes la pueden torcer.*

### Episodio 3 · Matrices como máquinas

**Duración:** 18:21 · **Parte I:** Fundamentos · [Ver en YouTube](https://youtu.be/xzxNgb1iA9s) · [Materiales →](Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/)

Cuatro números en un cuadro mueven todos los puntos del plano a la vez; las rectas siguen siendo rectas y el origen no se mueve. Ese cuadro es una matriz, y cada capa de cada transformer es una. Multiplicamos matrices a mano, las cuatro entradas, aprendemos la regla de las formas, escribimos h = Wu + β, pasamos una oración completa por una capa con un solo producto, y vemos cómo dos capas lineales se colapsan en una.

**La idea que te llevas:** *Una matriz es una regla que mueve vectores; sus columnas dicen dónde caen las flechas de la base. Una pila de transformaciones lineales sigue siendo una sola transformación lineal.*

### Episodio 4 · Probabilidad, entropía y perplejidad, resueltas a mano

**Duración:** 21:44 · **Parte I:** Fundamentos · [Ver en YouTube](https://youtu.be/eG2uJ_21SJU) · [Materiales →](Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) · [Short de 48 s (en inglés)](https://youtu.be/0p3KPutSE9c)

Dos modelos terminan "El gato se sentó en el…": uno duda, el otro está 97% seguro. ¿Cuál está más seguro, y por cuánto? Lo convertimos en un número, a mano: la regla de la cadena con las probabilidades reales de GPT-2, el softmax con cada exponencial escrita, la entropía término por término para tres modelos, y la perplejidad para un token, para dos tokens y para una oración completa (48). Luego el mito: estar 97% seguro puede significar una perplejidad de 100.

**La idea que te llevas:** *La entropía mide qué tan repartida está una predicción; la perplejidad mide qué tanto le sorprendió al modelo lo que de verdad pasó. Estar seguro no es estar en lo correcto.*

### Episodio 5 · Cálculo para el aprendizaje, 1 de 2: derivadas y la regla de la cadena, a mano

**Duración:** 14:43 · **Parte I:** Fundamentos · [Ver en YouTube](https://youtu.be/_1gPsO11-Ek) · [Materiales →](Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/) · [Short de 41 s (en inglés)](https://youtu.be/VlrSOMDDYk0)

Una excursionista en la neblina solo siente la pendiente bajo sus botas, y así es como aprende un modelo. Encontramos una pendiente por el camino lento (7, 6.1, 6.01), demostramos en tres líneas por qué z² tiene pendiente 2z, y luego pasamos la regla de la cadena del cálculo por un softmax real, con la regla del cociente escrita término por término: p(1 − p) = 0.21, y la sorpresa de tapete cambia a razón de −0.70 por unidad de puntuación.

**La idea que te llevas:** *Una derivada es una razón de cambio en un punto; la regla de la cadena multiplica los efectos a lo largo de una cadena. La pendiente es una guía local, no una promesa para pasos grandes.*

### Episodio 6 · Cálculo para el aprendizaje, 2 de 2: el gradiente y el paso, a mano

**Duración:** 13:31 · **Parte I:** Fundamentos · [Ver en YouTube](https://youtu.be/SQzDj2jtptc) · [Materiales →](Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) · [Short de 47 s (en inglés)](https://youtu.be/QMFLrOGVr0o)

Un paso directo cuesta abajo, y caes a una altura de 19, más arriba de donde empezaste. Construimos un gradiente a mano, probamos pendientes en tres direcciones para ver por qué apunta a la subida más empinada, damos un paso pequeño (3 → 1.36) y uno codicioso (3 → 19), y deducimos 3 − 20η + 36η² para encontrar el límite (0.556) y el mejor paso (0.278). Luego el mito: el gradiente no apunta al fondo.

**La idea que te llevas:** *El gradiente te dice hacia dónde es cuesta abajo desde donde estás, no dónde está el fondo, y un paso solo baja si es pequeño comparado con la curvatura.*

### Episodio 7 · Qué significa aprender, 1 de 2: la pérdida, a mano

**Duración:** 11:21 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · [Ver en YouTube (en inglés)](https://youtu.be/ia7aFhn_20k) · [Materiales →](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) · [Short de 48 s (en inglés)](https://youtu.be/qzDae9gvggc)

Tres puntos, dos rectas: una pasa por dos puntos y falla el tercero por uno; la otra falla los tres por poquito. ¿Cuál es mejor? Calculamos a mano el error cuadrático medio de las dos (1/3 y 1/18, seis veces más chico), y luego la pérdida para palabras: la entropía cruzada contra un objetivo one-hot se reduce a un solo término, −ln 0.30 = 1.204 nats, a partir de ln 3 − ln 10, y dos palabras promedian 0.857 nats, con perplejidad ≈ 2.36. Luego el mito: un modelo que acierta también puede pagar.

**La idea que te llevas:** *Aprender quiere decir girar las perillas θ para hacer chico un solo número: la pérdida, una media de penalizaciones sobre N términos. No es un conteo de respuestas equivocadas.*

### Episodio 8 · Qué significa aprender, 2 de 2: máxima verosimilitud, a mano

**Duración:** 10:36 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · [Ver en YouTube (en inglés)](https://youtu.be/u1bSbpKfF6g) · [Materiales →](Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/) · [Short de 48 s (en inglés)](https://youtu.be/nXAHA0oHIo4)

Multiplica las dos probabilidades del episodio 7, 0.30 × 0.60 = 0.18, saca menos el logaritmo y divide entre dos: 0.857, exactamente la pérdida que sacamos al promediar sorpresas. Dos caminos, un solo número. Calculamos la verosimilitud con la regla de la cadena (el 0.20 del modelo 2 le gana a 0.18, y su pérdida es menor), vemos por qué una computadora no puede simplemente multiplicar (0.5¹⁰⁷⁵ se redondea a cero), damos los cuatro pasos de la verosimilitud a la pérdida, y encontramos el cuadrado del error al cuadrado dentro de la campana: con τ = 1, la recta A suma 3.257 y la recta B 2.840, así que la recta más verosímil es la de mínimos cuadrados.

**La idea que te llevas:** *El error al cuadrado y la entropía cruzada son una sola idea, la máxima verosimilitud, con dos disfraces. La pérdida es menos el logaritmo de la verosimilitud, dividido entre N.*

### Episodio 9 · Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano

**Duración:** 16:44 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · [Ver en YouTube (en inglés)](https://youtu.be/9H0EDfR4wFo) · [Materiales →](Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) · [Short de 49 s (en inglés)](https://youtu.be/xgkeDlXSpdU)

Tres excursionistas en la misma colina con niebla sienten la misma pendiente y caminan hacia el mismo lado; solo cambia la zancada. Repetimos a mano el paso del episodio 6: la regla de actualización leída pieza por pieza, un valle donde cada paso multiplica la distancia al fondo por 1 − 2ηκ, seis tasas de aprendizaje que se deslizan, llegan en un paso, brincan, rebotan y se disparan (228 pasos con η = 0.01, 7 con 0.25, 1 con 0.5), y el tazón del episodio 6, donde la dirección más empinada pone el límite (0.5) y el mejor paso para repetir es 1/3, no 0.278. Luego el mito: una tasa de aprendizaje más chica no siempre es más segura.

**La idea que te llevas:** *Cada paso multiplica la distancia al fondo por un factor; el descenso de gradiente se asienta solo cuando todos los factores son menores que 1 en tamaño, así que la dirección más empinada pone el límite de la tasa de aprendizaje.*

### Episodio 10 · Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes

**Duración:** 17:47 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · [Ver en YouTube (en inglés)](https://youtu.be/775cpR2pelw) · [Materiales →](Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/) · [Short de 52 s (en inglés)](https://youtu.be/ADgzE4Fm898)

Toma los tres puntos del episodio 7 y un paso de descenso de gradiente con un tamaño de paso de 0.1: la pérdida baja de 1/3 a más o menos 0.133. Suma las penalizaciones en lugar de promediarlas, y el mismo paso manda la pérdida a 1.2, luego a 5.95, luego a 31.7. Calculamos el gradiente punto por punto ((0, 0), (0, 0) y (6, 2): media (2, 2/3), suma (6, 2)), vemos por qué sumar hace el valle N veces más empinado (límite seguro de unos 0.18 para la media y unos 0.06 para la suma), y luego probamos el guiso a cucharadas: un minilote por lo general se equivoca en cualquier sorteo y acierta en promedio, y su varianza baja como 1/tamaño del lote (8, 4, 1), mientras que el error típico se encoge más despacio. Con pausas para predecir cada respuesta antes.

**La idea que te llevas:** *La pendiente de un promedio es el promedio de las pendientes. Una suma es N veces más empinada, así que su paso seguro es N veces más chico; un puñado al azar apunta hacia el lado correcto en promedio, con un ruido que puedes medir.*

### Episodio 11 · Dónde se atora el descenso de gradiente

**Duración:** 21:52 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · [Ver en YouTube (en inglés)](https://youtu.be/eEh0VeqEbX4) · [Materiales →](Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/) · [Short de 52 s (en inglés)](https://youtu.be/DWxaOB4jf2k)

Una curva de pérdida baja de 1 a casi exactamente cero y luego se queda plana durante ocho pasos. ¿Terminó? No: para el paso 18 ya se desplomó por debajo del piso. Estaba en equilibrio sobre una cresta. Resolvemos tres lugares donde el descenso de gradiente parece haber terminado y no es así. En el punto silla z₁² − z₂², cada paso parte a la mitad una perilla y multiplica la otra por 1.5, y ninguna tasa de aprendizaje es tan chica como para quedarse en la cresta. En un tramo plano con pendiente 0.001, una distancia de 1 toma 10,000 pasos. En una curva con dos valles, con pendiente cero en −2, 0 y 1, y alturas 0, 32 y 27, empezar en 0.5 termina con pérdida 27 y empezar en −0.5 termina con pérdida 0. Luego, lo que hace al respecto el ruido de los minilotes (un empujoncito, no una cura), y el mito de que el descenso de gradiente siempre llega a la mejor respuesta. Con once pausas para predecir cada respuesta antes.

**La idea que te llevas:** *El descenso de gradiente se detiene dondequiera que la pendiente sea cero, y eso no siempre es el fondo. Una curva de pérdida plana dice que los pasos dejaron de ayudar, no por qué; y con dos valles, el inicio decide el final.*

### Episodio 12 · El momentum, a mano

**Duración:** 20:04 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · [Ver en YouTube (en inglés)](https://youtu.be/NdmZ15SWEsU) · [Materiales →](Episodio%2012%20-%20El%20momentum%2C%20a%20mano/) · [Short de 52 s (en inglés)](https://youtu.be/pBH-ymomNUA)

El caminante del episodio anterior necesitó 10,000 pasos para cruzar un tramo plano. La misma pendiente, la misma tasa de aprendizaje, una línea más en la regla, y le toma 1,009. Esa línea extra es memoria: conserva parte del último paso y luego suma el de siempre. Lo construimos a mano. En el tramo plano la velocidad va 1, 1.9, 2.71 y se estabiliza en diez veces el paso del caminante. En un valle, la pelota llega primero al fondo y se sigue de largo, y con γ = 0.9 se pasa casi tan lejos como de donde salió. En el tazón alargado del episodio 9 calma la perilla empinada y acelera la suave: 51 pasos contra los 116 del mejor caminante. En el punto silla del episodio 11 necesita 11 pasos en lugar de 18, pero sobre la cresta exacta no tiene nada que conservar. Y en los dos valles rueda hacia el valle profundo desde un lado, y se sale de él desde el otro. Con ocho pausas para predecir cada respuesta antes.

**La idea que te llevas:** *El momentum conserva parte del último paso: v ← γ·v + η × pendiente, y luego z ← z − v. Un empujón constante junta velocidad y un empujón que cambia de lado se calma, pero no puede salir de una cresta exacta ni escoger el mejor valle, y la γ correcta depende del terreno.*

### Episodio 13 · Generalización: sobreajuste, validación, regularización

**Duración:** 20:33 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · [Ver en YouTube (en inglés)](https://youtu.be/PQ_nZeg30SM) · [Materiales →](Episodio%2013%20-%20Generalizaci%C3%B3n/) · [Short (en inglés)](https://youtu.be/31u9k0hCwSY)

Diez pasos de entrenamiento con una sola oración que termina en "tapete" llevan la pérdida de entrenamiento de 1.204 a 0.016. Con veinte oraciones nuevas, la pérdida sube, de 1.335 a 3.624. El modelo no aprendió el idioma; se aprendió una oración de memoria. Calculamos a mano lo que sí cuenta. La pérdida con datos reservados del aprendiz y del memorizador, un conteo a la vez. Los tres puntos del episodio 7, donde una curva pasa por todos los puntos, con pérdida de entrenamiento 0, y aun así falla un punto nuevo por 3, mientras que la recta B falla por 4/3: el sobreajuste, y su opuesto, el subajuste. Luego tres conjuntos de datos (la tarea, el examen de práctica y el examen final), por qué elegir con un conjunto hace que su calificación favorezca al ganador, la parada temprana leída en un registro de validación (quédate con el paso 3), y un cargo a las perillas grandes que mueve el fondo a 2 ÷ (1 + λ). Con cuatro pausas para predecir antes, y dos preguntas para comprobar.

**La idea que te llevas:** *Una pérdida de entrenamiento baja, por sí sola, prueba muy poco. Juzga un modelo con datos que nunca ha visto: el entrenamiento gira las perillas, la validación toma las decisiones y la prueba se lee una sola vez, al final.*

### Tráiler de la serie animada

**Duración:** 3:55 · el plan de las seis partes · [Ver en YouTube](https://youtu.be/k53jY7kW7eA)

Un recorrido de cuatro minutos por toda la serie, con una canción original: la predicción del siguiente token, los vectores, el softmax, el descenso de gradiente, la retropropagación, la atención y el transformer, con una sola oración que lo acompaña todo.
