# Episodio 13 · Generalización

[![Ver en YouTube, en inglés](https://img.shields.io/badge/ver-YouTube%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/PQ_nZeg30SM) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/13/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2013%20-%20Generalization/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20traducida-lightgrey)](transcripcion/Episodio%2013%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/31u9k0hCwSY)

**Video en español:** próximamente. Mientras tanto, puedes ver la [versión en inglés](https://youtu.be/PQ_nZeg30SM) · [Página del episodio en inglés](../../Episode%2013%20-%20Generalization/)

> **Un aviso sobre el inglés.** Por ahora el video y las diapositivas de este episodio solo existen en inglés. Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground ya están en español. Las palabras de juguete se tradujeron (*mat* = tapete, *floor* = piso, *sofa* = sofá, *other* = otro), y los números son exactamente los mismos que en el video: las probabilidades 0.30, 0.20, 0.15 y 0.35, los tres puntos y las demás cifras son ejemplos de juguete, no salidas de un modelo real. Las cifras de GPT-2 que aparecen en el mito son reales y vienen del artículo de Carlini y colaboradores, que está en inglés. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 20:33 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · **Matemáticas:** una pérdida reservada a mano (multiplica cada costo por su cuenta, suma y divide), el error cuadrático medio de tres modelos en tres puntos y en un punto nuevo, leer un registro de validación, y el fondo de (z − 2)² + λz², que cae en 2 ÷ (1 + λ) · **Código:** NumPy y matplotlib, corre en cualquier lado

El episodio anterior terminó con una promesa: una pérdida de entrenamiento baja, por sí sola, prueba muy poco. Aquí está la prueba. Diez pasos de entrenamiento con una sola oración que termina en "tapete" llevan la pérdida de entrenamiento de 1.204 a 0.016. Con veinte oraciones nuevas que empiezan igual, la pérdida va para el otro lado: de 1.335 sube a 3.624, más de dos veces y media donde empezó. El modelo no aprendió más sobre cómo terminan las oraciones. Se aprendió una oración de memoria. Este episodio resuelve a mano lo que sí cuenta, en tres partes: medir con oraciones que el modelo nunca ha visto; los tres puntos del episodio 7, donde una curva con una puntuación perfecta en el entrenamiento igual pierde en un punto nuevo; y tres conjuntos de datos, cuándo detener el entrenamiento y un cargo sobre las perillas grandes.

> **Cómo enseña este episodio.** Este está hecho para un lápiz. Cuatro veces, el video hace una pregunta, muestra en pantalla todo lo que necesitas y se detiene unos segundos para que predigas la respuesta, o la resuelvas, antes de que se revele. Dos comprobaciones más largas, una después de la primera parte y otra después de la tercera, te piden pausar y resolver un problema completo. El notebook marca los mismos momentos con **Predice primero**.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, unos 25 minutos) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 13](https://kinvecta.github.io/how-llms-work/es/13/playground.html): tres escenas, *Oraciones reservadas*, *Tres puntos* y *El cargo*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/13/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 13: Oraciones reservadas · Tres puntos · El cargo"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 7](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) (la pérdida y los tres puntos), el [episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) (un paso grande sobre una perilla) y el [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) (la entropía). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Los tiempos son los del video en inglés. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/13/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video en inglés (38 capítulos)</summary>

- [0:00](https://youtu.be/PQ_nZeg30SM?t=0) Diez pasos con una sola oración: haz tu apuesta · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=1)
- [0:52](https://youtu.be/PQ_nZeg30SM?t=52) La pérdida con oraciones nuevas subió
- [1:12](https://youtu.be/PQ_nZeg30SM?t=72) Episodio 13: generalización
- [1:42](https://youtu.be/PQ_nZeg30SM?t=102) Las palabras hasta ahora
- [2:10](https://youtu.be/PQ_nZeg30SM?t=130) Primera parte: conjunto de entrenamiento y conjunto reservado
- [2:41](https://youtu.be/PQ_nZeg30SM?t=161) A dónde se fue el resto de la probabilidad · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=2)
- [3:18](https://youtu.be/PQ_nZeg30SM?t=198) Veinte oraciones reservadas
- [3:55](https://youtu.be/PQ_nZeg30SM?t=235) El aprendiz, a mano
- [4:37](https://youtu.be/PQ_nZeg30SM?t=277) El memorizador, a mano
- [5:19](https://youtu.be/PQ_nZeg30SM?t=319) Por qué la pérdida de entrenamiento nos engañó
- [5:40](https://youtu.be/PQ_nZeg30SM?t=340) Pon a prueba lo aprendido 1 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=3)
- [6:14](https://youtu.be/PQ_nZeg30SM?t=374) Pon a prueba lo aprendido 1: la respuesta
- [6:42](https://youtu.be/PQ_nZeg30SM?t=402) Segunda parte: los tres puntos del episodio 7, tres modelos
- [7:12](https://youtu.be/PQ_nZeg30SM?t=432) La recta plana, a mano
- [7:45](https://youtu.be/PQ_nZeg30SM?t=465) La recta B y la curva
- [8:21](https://youtu.be/PQ_nZeg30SM?t=501) Tu turno: el tercer punto
- [8:36](https://youtu.be/PQ_nZeg30SM?t=516) Pérdida de entrenamiento cero · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#dots&m=1)
- [9:11](https://youtu.be/PQ_nZeg30SM?t=551) Un punto nuevo: haz tu apuesta · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#dots&m=3)
- [9:32](https://youtu.be/PQ_nZeg30SM?t=572) Gana la recta B · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#dots&m=2)
- [10:08](https://youtu.be/PQ_nZeg30SM?t=608) Subajuste y sobreajuste · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#dots&m=4)
- [10:46](https://youtu.be/PQ_nZeg30SM?t=646) ¿Tuvo suerte el 8? · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#dots&m=5)
- [11:21](https://youtu.be/PQ_nZeg30SM?t=681) El error fácil: pérdida de entrenamiento cero
- [11:49](https://youtu.be/PQ_nZeg30SM?t=709) Tercera parte: tres conjuntos
- [12:20](https://youtu.be/PQ_nZeg30SM?t=740) Elegir lo desgasta
- [12:53](https://youtu.be/PQ_nZeg30SM?t=773) Sin espiar el conjunto de prueba · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=6)
- [13:21](https://youtu.be/PQ_nZeg30SM?t=801) Una corrida nueva: ¿cuándo parar? · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=4)
- [13:49](https://youtu.be/PQ_nZeg30SM?t=829) ¿Con qué paso te quedarías? Haz tu apuesta
- [14:20](https://youtu.be/PQ_nZeg30SM?t=860) Quédate con el paso 3 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=5)
- [15:00](https://youtu.be/PQ_nZeg30SM?t=900) Parada temprana
- [15:35](https://youtu.be/PQ_nZeg30SM?t=935) Un cargo sobre las perillas grandes · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#charge&m=1)
- [16:15](https://youtu.be/PQ_nZeg30SM?t=975) Por qué ayudan las perillas chicas · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#charge&m=6)
- [16:52](https://youtu.be/PQ_nZeg30SM?t=1012) Pon a prueba lo aprendido 2: ¿verdadero o falso? · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#charge&m=4)
- [17:19](https://youtu.be/PQ_nZeg30SM?t=1039) Pon a prueba lo aprendido 2: las respuestas
- [17:50](https://youtu.be/PQ_nZeg30SM?t=1070) Mito
- [18:28](https://youtu.be/PQ_nZeg30SM?t=1108) Lo que hoy no demuestra
- [19:07](https://youtu.be/PQ_nZeg30SM?t=1147) Resumen
- [19:38](https://youtu.be/PQ_nZeg30SM?t=1178) Inténtalo esta semana
- [20:05](https://youtu.be/PQ_nZeg30SM?t=1205) Siguiente: convertir texto en ejemplos de entrenamiento

</details>

<sub>Los tiempos siguen la lista de capítulos del video en inglés.</sub>

## Lo que vas a aprender

- Por qué una pérdida de entrenamiento baja, por sí sola, prueba muy poco
- Cómo calcular a mano una pérdida reservada: la misma pérdida, con oraciones con las que el modelo nunca entrenó
- Por qué una curva que toca todos los puntos de entrenamiento todavía puede perder en un punto nuevo, y qué quieren decir subajuste y sobreajuste
- Para qué sirve cada uno de los conjuntos de entrenamiento, de validación y de prueba, y por qué elegir con un conjunto lo desgasta un poco
- Cómo la parada temprana decide cuándo parar: quédate con el paso de menor pérdida de validación
- Cómo un cargo sobre las perillas grandes las jala hacia cero, y por qué demasiado cargo hace que un modelo se subajuste
- Por qué una brecha pequeña entre la pérdida de entrenamiento y la reservada no prueba que no se memorizó nada

## Ideas clave

> **En palabras sencillas.** Piensa en una estudiante que se memoriza las respuestas de su tarea: su calificación en la tarea es perfecta, y casi no te dice nada del examen. La pérdida reservada es una calificación en preguntas que se dejaron fuera de la tarea, honesta solo porque el modelo nunca las vio mientras giraba sus perillas. El resto del episodio es cómo conseguir una calificación honesta y cómo hacer que memorizar sea menos tentador.

- Un modelo es una función con perillas (parámetro es la palabra formal para una perilla). La pérdida es la media de una penalización por ejemplo; para una palabra, la penalización es la sorpresa: menos el logaritmo de la probabilidad que el modelo le dio a la palabra que sí vino después.
- Las oraciones que se usan para girar las perillas son el **conjunto de entrenamiento**. Las oraciones que se apartan están **reservadas**. La **pérdida reservada** (en inglés, *held-out loss*) es exactamente la misma pérdida, calculada con ellas. Nunca se da un paso con ellas; solo sirven para medir. Goodfellow, Bengio y Courville: "The ability to perform well on previously unobserved inputs is called generalization." (es decir, la capacidad de rendir bien con entradas que no se habían observado antes se llama generalización).
- Los diez pasos de la apertura, con tasa de aprendizaje 5, llevan p(tapete) de 0.30 a 0.984. Solo se movió la puntuación de tapete, así que piso, sofá y otro se reparten el 0.016 que sobra en su proporción de antes. Piso pasa de 1 posibilidad en 5 a menos de 1 en 200.
- Veinte oraciones reservadas con la mezcla del lenguaje de juguete: 6 terminan en tapete, 4 en piso, 3 en sofá y 7 en otra cosa. El modelo de antes de los diez pasos, **el aprendiz**, da exactamente los números del lenguaje y saca 1.335, la entropía de esta mezcla del episodio 4: ningún modelo puede sacar menos con estas oraciones. El modelo de después de los pasos, **el memorizador**, saca 3.624. Seis oraciones salieron más baratas; catorce salieron mucho más caras, unas cinco cada una.
- Los tres puntos del episodio 7, (1, 2), (2, 4) y (3, 5), con tres modelos: la recta plana (una perilla), la recta B (dos perillas) y una curva que se dobla, una parábola (tres perillas). Solo por la pérdida de entrenamiento gana la curva: 14/9, 1/18, 0. Una curva que se dobla con tres perillas siempre puede pasar por tres puntos, mientras sus entradas sean distintas.
- En un punto nuevo, (4, 8), la recta B falla por 4/3 y la curva por 3. Al cuadrado, 1.78 contra 9: unas cinco veces lo de la recta B. Al agregar perillas, la pérdida de entrenamiento solo bajó (1.56, 0.056, 0); la pérdida en el punto nuevo bajó y luego subió (18.8, 1.78, 9). La recta plana se subajusta; la curva se sobreajusta. Se ajustó al ruido, y el ruido no se repite con datos nuevos.
- El error fácil: leer una pérdida de entrenamiento de cero como un modelo perfecto. Con tantas perillas como ejemplos, el cero puede salir gratis. El GPT-2 más grande tiene 1,500 millones de perillas.
- Tres conjuntos, como el trabajo de una estudiante: el **conjunto de entrenamiento** es la tarea (gira las perillas), el **conjunto de validación** es el examen de práctica (toma las decisiones: qué modelo, qué tasa de aprendizaje, cuándo parar) y el **conjunto de prueba** es el examen final (se lee una sola vez, hasta el final). Los ajustes que el entrenamiento mismo no aprende son **hiperparámetros**.
- Elegir con un conjunto lo desgasta un poco: el ganador se eligió en parte porque tuvo suerte, así que su puntuación lo favorece. "La validación elige. La prueba reporta, una sola vez."
- **Parada temprana**: en una corrida nueva que empieza mal, la pérdida de entrenamiento baja en cada paso, de 2.303 a 0.477, pero la pérdida de validación es la más baja en el paso 3 (1.336) y después sube. Quédate con el paso 3.
- **Un cargo sobre las perillas grandes**: suma λz² a la pérdida. A menudo se le llama penalización, pero nunca mira un ejemplo, solo la perilla. Para (z − 2)² el fondo se mueve a 2 ÷ (1 + λ): 2, 1.6, 1, 0.2 para λ = 0, ¼, 1, 9. Con λ = 9 hay subajuste. En el entrenamiento, el cargo encoge un poco las perillas antes de cada paso de siempre: es el **decaimiento de pesos** (en inglés, *weight decay*).
- El mito: si la pérdida de entrenamiento y la pérdida reservada están cerca, no se memorizó nada. Carlini y colaboradores encontraron que la pérdida de entrenamiento de GPT-2 era solo más o menos 10% menor que su pérdida de prueba, y sin embargo, de las 1,800 piezas generadas con más probabilidad de estar memorizadas, 604 eran texto de entrenamiento, palabra por palabra. Un promedio puede esconder unos cuantos textos aprendidos de memoria.

## Resuelto a mano

> **En palabras sencillas.** La probabilidad es un pastel que siempre suma 1. Diez pasos con una oración de "tapete" le entregan casi todo el pastel a tapete, y piso, sofá y otro se vuelven rebanadas delgadas. La única oración que practicó se ve muy bien; la mayoría de las veinte nuevas ahora termina en una palabra con solo una rebanada delgada.

**La apertura.** El contexto es "El gato se sentó en el"; un ejemplo de entrenamiento, que termina en tapete. Diez pasos del deslizador del episodio 9 con tasa de aprendizaje 5:

| | Antes de los diez pasos | Después de los diez pasos |
|---|:--:|:--:|
| p(tapete) | 0.30 | 0.984 |
| Pérdida de entrenamiento (la única oración de "tapete") | 1.204 | 0.016 |
| Pérdida reservada (veinte oraciones nuevas) | 1.335 | **3.624** |

3.624 es más de dos veces y media 1.335.

<sub>Mira esta parte (en inglés): [0:00 Diez pasos con una sola oración: haz tu apuesta](https://youtu.be/PQ_nZeg30SM?t=0) · [0:52 La pérdida con oraciones nuevas subió](https://youtu.be/PQ_nZeg30SM?t=52)</sub>

**Qué observar:** lee cada fila por separado. Pérdida de entrenamiento: de 1.204 a 0.016. Pérdida reservada: de 1.335 a 3.624, y 3.624 ÷ 1.335 ≈ 2.71: esa razón es el "más de dos veces y media" de arriba.

**A dónde se fue el resto.** Tapete tiene 0.984, lo que deja 1 − 0.984 = 0.016 para piso, sofá y otro. Solo se movió la puntuación de tapete, así que los otros tres se reparten lo que sobra en su proporción de antes. Juntos tenían 0.70; piso tenía 0.20 de eso, dos séptimos. Dos séptimos de 0.016 son más o menos **0.0046**. Sofá se queda con unos **0.0034**. Otro tenía la mitad, así que se queda con **0.008**. Piso pasó de 1 posibilidad en 5 a menos de 1 en 200.

<sub>Mira esta parte (en inglés): [2:41 A dónde se fue el resto de la probabilidad](https://youtu.be/PQ_nZeg30SM?t=161)</sub>

> **En palabras sencillas.** Ponerle precio a veinte oraciones no necesita veinte cuentas separadas. Las oraciones que terminan igual cuestan lo mismo, así que le pones precio a cada final una vez, lo multiplicas por cuántas oraciones lo tienen, sumas los cuatro totales y divides entre veinte, como un ticket de compras con cantidades.

**Veinte oraciones reservadas.** La mezcla del lenguaje de juguete es 0.30, 0.20, 0.15 y 0.35 (episodios 1 y 4), así que 6 oraciones terminan en tapete, 4 en piso, 3 en sofá y 7 en otra cosa. Las oraciones que terminan igual cuestan lo mismo, así que la pérdida reservada es

(6 × costo de tapete + 4 × costo de piso + 3 × costo de sofá + 7 × costo de otro) ÷ 20.

<sub>Mira esta parte (en inglés): [3:18 Veinte oraciones reservadas](https://youtu.be/PQ_nZeg30SM?t=198)</sub>

**El aprendiz, a mano.** Da exactamente los números del lenguaje. La sorpresa de tapete es el 1.204 del episodio 7; una calculadora da el resto.

| Palabra | Cuenta | p | Sorpresa | Cuenta × sorpresa |
|---|:--:|:--:|:--:|:--:|
| tapete | 6 | 0.30 | 1.204 | 7.224 |
| piso | 4 | 0.20 | 1.609 | 6.436 |
| sofá | 3 | 0.15 | 1.897 | 5.691 |
| otro | 7 | 0.35 | 1.050 | 7.350 |
| **total** | 20 | | | **26.701** |

26.701 ÷ 20 ≈ **1.335**.

<sub>Mira esta parte (en inglés): [3:55 El aprendiz, a mano](https://youtu.be/PQ_nZeg30SM?t=235)</sub>

**Qué observar:** sofá tiene el costo más grande por oración, 1.897, pero el total más chico, 5.691. Un costo cuenta tantas veces como ocurre su final.

**El memorizador, a mano.** Las sorpresas están redondeadas a dos decimales y los productos a un decimal, como en el video.

| Palabra | Cuenta | p | Sorpresa | Cuenta × sorpresa |
|---|:--:|:--:|:--:|:--:|
| tapete | 6 | 0.984 | 0.016 | unos 0.1 |
| piso | 4 | 0.0046 | 5.39 | unos 21.6 |
| sofá | 3 | 0.0034 | 5.68 | unos 17.0 |
| otro | 7 | 0.008 | 4.83 | unos 33.8 |
| **total** | 20 | | | **72.5** |

72.5 ÷ 20 = **3.625**. Sin redondear, es el **3.624** de la apertura. Seis oraciones salieron más baratas; catorce salieron mucho más caras. (Con tres decimales, las tres sorpresas grandes son 5.388, 5.675 y 4.828. El notebook explica un detalle del último dígito de piso si recalculas desde el 0.0046 redondeado.)

<sub>Mira esta parte (en inglés): [4:37 El memorizador, a mano](https://youtu.be/PQ_nZeg30SM?t=277) · [5:19 Por qué la pérdida de entrenamiento nos engañó](https://youtu.be/PQ_nZeg30SM?t=319)</sub>

**Qué observar:** los mismos cuatro finales y las mismas cuentas que el aprendiz; solo cambiaron las probabilidades. El total de tapete bajó de 7.224 a unos 0.1, mientras que piso (de 6.436 a 21.6), sofá (de 5.691 a 17.0) y otro (de 7.350 a 33.8) crecieron a más o menos tres a cinco veces lo que eran.

<!--fig new:ep13-held-out-costs | Cada barra es una cuenta por una sorpresa, los productos de las dos tablas de arriba. Aprendiz: 7.224, 6.436, 5.691 y 7.350, total 26.701, ÷ 20 = 1.335. Memorizador: unos 0.1, 21.6, 17.0 y 33.8, total 72.5, ÷ 20 = 3.625 (3.624 sin redondear). Tapete salió más barato; los otros tres salieron mucho más caros.-->

<details class="deeper"><summary>Para profundizar: contar por final</summary>

**Contar por final.** Para N oraciones reservadas, la pérdida reservada es (1/N) × la suma de −ln p(la palabra que sí vino después). Agrupa las oraciones que terminan igual y queda la suma, sobre los finales, de (cuenta ÷ N) × (−ln p de ese final): el costo de cada final, ponderado por su parte del conjunto. Llama q a esa parte, como hace el [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) con lo que de verdad pasa, y esto es la entropía cruzada H(q, p); el [episodio 7](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) llega al mismo número con un objetivo one-hot por oración. El agrupamiento funciona aquí porque las veinte oraciones comparten un contexto, "El gato se sentó en el". En texto real cada palabra que se predice tiene su propio contexto y su propia p, así que la suma recorre las palabras predichas una por una.

</details>

**Pon a prueba lo aprendido 1.** Un conjunto reservado de dos oraciones: una termina en tapete y otra en piso. Aprendiz: (1.204 + 1.609) ÷ 2 = 2.813 ÷ 2 ≈ **1.41**. Memorizador: (0.016 + 5.388) ÷ 2 = 5.404 ÷ 2 ≈ **2.70**. Gana el aprendiz, incluso con este conjunto diminuto.

<sub>Mira esta parte (en inglés): [5:40 Pon a prueba lo aprendido 1](https://youtu.be/PQ_nZeg30SM?t=340) · [6:14 Pon a prueba lo aprendido 1: la respuesta](https://youtu.be/PQ_nZeg30SM?t=374)</sub>

> **En palabras sencillas.** Una regla sostenida a nivel tiene una perilla, su altura; una regla que puedes inclinar tiene dos; un alambre con un doblez tiene tres. El video pone las tres sobre los tres puntos del episodio 7, luego pone un cuarto punto al que ninguna se ajustó, y ve cuál cae más cerca.

**La recta plana.** Los tres puntos del episodio 7: entrada 1, etiqueta 2; entrada 2, etiqueta 4; entrada 3, etiqueta 5. En pantalla, u = entrada. La mejor altura de la recta plana es la media de las etiquetas: (2 + 4 + 5) ÷ 3 = 11/3 ≈ 3.67.

| Entrada | Etiqueta | Error (etiqueta − 11/3) | Al cuadrado |
|:--:|:--:|:--:|:--:|
| 1 | 2 | −5/3 | 25/9 |
| 2 | 4 | 1/3 | 1/9 |
| 3 | 5 | 4/3 | 16/9 |

Suma 42/9; divide entre 3: **14/9 ≈ 1.56**. No puede inclinarse, así que falla los tres puntos.

<sub>Mira esta parte (en inglés): [6:42 Segunda parte: los tres puntos del episodio 7, tres modelos](https://youtu.be/PQ_nZeg30SM?t=402) · [7:12 La recta plana, a mano](https://youtu.be/PQ_nZeg30SM?t=432)</sub>

**Qué observar:** los errores tienen los dos signos, y al elevar al cuadrado todos quedan positivos. La falla del primer punto, al cuadrado, 25/9, ya es más de la mitad del total de 42/9.

**La recta B y la curva.** La recta B, del episodio 7: ŷ = 1.5u + 2/3 (W = 1.5, β = 2/3), pérdida de entrenamiento **1/18 ≈ 0.056**. Sus errores en los puntos son −1/6, +1/3, −1/6. La curva: ŷ = −½u² + 3½u − 1. Esos tres números son sus tres perillas; el notebook muestra de dónde salen.

| Entrada | −½u² | + 3½u | − 1 | Curva | Etiqueta |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | −½ | + 3½ | − 1 | **2** | 2 |
| 2 | −2 | + 7 | − 1 | **4** | 4 |
| 3 (tu turno) | −4½ | + 10½ | − 1 | **5** | 5 |

Todos los errores son cero, así que la pérdida de entrenamiento de la curva es **0**. Solo por la pérdida de entrenamiento, el orden es 14/9, 1/18, 0: gana la curva.

<sub>Mira esta parte (en inglés): [7:45 La recta B y la curva](https://youtu.be/PQ_nZeg30SM?t=465) · [8:21 Tu turno: el tercer punto](https://youtu.be/PQ_nZeg30SM?t=501) · [8:36 Pérdida de entrenamiento cero](https://youtu.be/PQ_nZeg30SM?t=516)</sub>

**Un punto nuevo.** Entrada 4, etiqueta 8, con el que nunca se entrenó.

| Modelo | Perillas | Predicción en 4 | Falla | Al cuadrado | Pérdida de entrenamiento |
|---|:--:|:--:|:--:|:--:|:--:|
| Recta plana | 1 | 11/3 | 13/3 | 169/9 ≈ 18.8 | 14/9 ≈ 1.56 |
| Recta B | 2 | 6 + 2/3 = 20/3 | 4/3 | 16/9 ≈ **1.78** | 1/18 ≈ 0.056 |
| La curva | 3 | −8 + 14 − 1 = 5 | 3 | **9** | 0 |

Al agregar perillas, la pérdida de entrenamiento solo baja; la pérdida en el punto nuevo baja y luego sube. El 9 de la curva es unas cinco veces el de la recta B.

<sub>Mira esta parte (en inglés): [9:11 Un punto nuevo: haz tu apuesta](https://youtu.be/PQ_nZeg30SM?t=551) · [9:32 Gana la recta B](https://youtu.be/PQ_nZeg30SM?t=572) · [10:08 Subajuste y sobreajuste](https://youtu.be/PQ_nZeg30SM?t=608)</sub>

**Qué observar:** elevar al cuadrado hace que una falla grande cueste mucho más que una chica. Una falla de 3 cuesta 9; una falla de 4/3 cuesta solo 16/9.

<!--fig new:ep13-dots-new-dot | Los tres puntos del episodio 7 con la recta plana, la recta B y la curva, y el punto nuevo (4, 8). En la entrada 4 la recta plana predice 11/3 y falla por 13/3, la recta B predice 20/3 y falla por 4/3, y la curva predice 5 y falla por 3.-->

<details class="deeper"><summary>Para profundizar: un piso bajo el punto nuevo</summary>

**Un piso bajo el punto nuevo.** El [episodio 8](../Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/) imagina cada etiqueta como la predicción del modelo más un ruido de dispersión τ, independiente de un punto a otro. Un punto nuevo trae su propio ruido, que ninguna perilla puede predecir. Si el ruido tiene media 0, incluso un modelo que conociera la predicción exacta detrás de cada etiqueta tendría una falla al cuadrado esperada de τ² en él; la de cualquier otro modelo es τ² más el cuadrado de su propia distancia a esa predicción. Así que, promediando sobre muchos puntos nuevos, la falla al cuadrado no puede bajar de τ², por buenas que sean las perillas; un punto cualquiera todavía puede caer más cerca por suerte. Nada de esto dice que estos tres puntos salieron de una recta más ruido; la imagen muestra qué esperar, no lo que pasó.

</details>

**¿Tuvo suerte el 8?** Etiqueta 7: la recta B falla por 1/3, la curva por 2. Etiqueta 9: la recta B por 7/3 (2⅓), la curva por 4. La recta B gana en los dos casos, mientras el punto nuevo siga subiendo como los primeros tres: le gana a la curva con cualquier etiqueta arriba de 35/6 ≈ 5.83, a la mitad entre el 5 de la curva y el 20/3 de la recta B.

<sub>Mira esta parte (en inglés): [10:46 ¿Tuvo suerte el 8?](https://youtu.be/PQ_nZeg30SM?t=646) · [11:21 El error fácil: pérdida de entrenamiento cero](https://youtu.be/PQ_nZeg30SM?t=681)</sub>

**Elegir lo desgasta.** Estos números son inventados, para mostrar la idea. Tres modelos igual de buenos sacarían cada uno exactamente 2 con todo el texto del mundo. Con un conjunto de validación pequeño, la suerte mueve sus puntuaciones a 1.9, 2.1 y 2.0. Nos quedamos con el 1.9, pero no es mejor: su puntuación lo favorece.

<sub>Mira esta parte (en inglés): [11:49 Tercera parte: tres conjuntos](https://youtu.be/PQ_nZeg30SM?t=709) · [12:20 Elegir lo desgasta](https://youtu.be/PQ_nZeg30SM?t=740) · [12:53 Sin espiar el conjunto de prueba](https://youtu.be/PQ_nZeg30SM?t=773)</sub>

**Cuándo parar.** Una corrida nueva del mismo modelo: tapete empieza en 0.10, los demás conservan la proporción del lenguaje (0.257, 0.193, 0.450), así que el modelo empieza mal. Entrena con la única oración de "tapete" con tasa de aprendizaje η = 0.5, y las veinte oraciones ahora son el conjunto de validación.

| Paso | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| p(tapete) | 0.100 | 0.148 | 0.211 | **0.284** | 0.362 | 0.438 | 0.508 | 0.569 | 0.621 |
| Pérdida de entrenamiento | 2.303 | 1.908 | 1.558 | 1.260 | 1.017 | 0.826 | 0.677 | 0.564 | 0.477 |
| Pérdida de validación | 1.489 | 1.409 | 1.357 | **1.336** | 1.344 | 1.375 | 1.424 | 1.483 | 1.546 |

Quédate con el paso 3. Su p(tapete), 0.284, está cerca de la parte de tapete en las oraciones de validación, 6 de 20 = 0.30. Cada paso subió tapete, hacia la única oración de entrenamiento; hasta el paso 3 eso también acercó al modelo al lenguaje, y después, lo alejó. Del paso 4 en adelante, el modelo estaba memorizando. La puntuación de validación del paso 3 se usó para elegir, así que lo favorece un poco: una puntuación final justa necesita un conjunto de prueba.

<sub>Mira esta parte (en inglés): [13:21 Una corrida nueva: ¿cuándo parar?](https://youtu.be/PQ_nZeg30SM?t=801) · [13:49 ¿Con qué paso te quedarías? Haz tu apuesta](https://youtu.be/PQ_nZeg30SM?t=829) · [14:20 Quédate con el paso 3](https://youtu.be/PQ_nZeg30SM?t=860) · [15:00 Parada temprana](https://youtu.be/PQ_nZeg30SM?t=900)</sub>

**Qué observar:** las tres filas no se mueven juntas. La pérdida de entrenamiento baja en los ocho pasos y p(tapete) sube en los ocho, mientras que la pérdida de validación baja durante tres pasos y sube durante cinco.

<!--fig new:ep13-early-stop | La corrida nueva, pasos 0 a 8. La pérdida de entrenamiento baja en cada paso, de 2.303 a 0.477. La pérdida de validación es la más baja en el paso 3, 1.336, donde p(tapete) es 0.284, y sube hasta 1.546 en el paso 8.-->

> **En palabras sencillas.** Un cargo sobre las perillas grandes es como un resorte atado a cada perilla: la jala de regreso hacia cero, y mientras más rígido el resorte (mientras más grande λ), más cerca de cero se queda la perilla. Los datos jalan para el otro lado, hacia su propio fondo, y la perilla se detiene donde los dos jalones se equilibran.

**Un cargo sobre las perillas grandes.** Los datos solos le dan a una perilla z la pérdida (z − 2)², con su fondo en 2. Suma el cargo λz². El episodio 5 da las pendientes: 2·z − 4 para los datos y 2·λ·z para el cargo. Con λ = 1 suman 4·z − 4, que es cero en z = 1: el cargo jaló el fondo hasta la mitad del camino hacia cero. En general, el fondo cae en 2 ÷ (1 + λ):

| λ | 0 | ¼ | 1 | 9 |
|---|:--:|:--:|:--:|:--:|
| Fondo, 2 ÷ (1 + λ) | 2 | 1.6 | **1** | 0.2 (se subajusta) |

Por qué ayudan las perillas chicas: la curva se dobla porque la perilla que va delante de u² es −½. La recta B es la misma regla con esa perilla en 0. Ponle cargo a esa perilla, y la curva se dobla solo hasta donde los datos lo paguen.

<sub>Mira esta parte (en inglés): [15:35 Un cargo sobre las perillas grandes](https://youtu.be/PQ_nZeg30SM?t=935) · [16:15 Por qué ayudan las perillas chicas](https://youtu.be/PQ_nZeg30SM?t=975)</sub>

**Qué observar:** el fondo se mueve la fracción λ ÷ (1 + λ) del camino de 2 a 0: un quinto con λ = ¼, la mitad con λ = 1, nueve décimos con λ = 9. Nunca llega a 0 con ninguna λ finita.

<!--fig new:ep13-charge-bottoms | La pérdida (z − 2)² + λz² para λ = 0, ¼, 1 y 9, cada una con su fondo marcado. Los fondos caen en z = 2, 1.6, 1 y 0.2. La curva de λ = 9 sube y se sale por arriba de la gráfica.-->

<details class="deeper"><summary>Para profundizar: más de una perilla</summary>

**Más de una perilla.** Un modelo real le pone cargo a muchas perillas a la vez, λ(z₁² + z₂² + …), por lo general sin tocar los sesgos. La pendiente con cargo de cada perilla sigue siendo el 2λz del [episodio 5](../Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/), así que cada una se jala hacia cero. Por eso entrenar con el cargo se llama decaimiento de pesos: Goodfellow, Bengio y Courville (§7.1.1) lo describen como una manera de "to multiplicatively shrink the weight vector by a constant factor on each step" (es decir, encoger el vector de pesos multiplicándolo por un factor constante en cada paso). La parada temprana y el cargo son los dos regularización en el sentido de §5.2.2: cambios a un algoritmo de aprendizaje "intended to reduce its generalization error but not its training error" (es decir, pensados para reducir su error de generalización pero no su error de entrenamiento). Los fondos de la tabla pertenecen a este juguete de una perilla.

</details>

**Pon a prueba lo aprendido 2.** Verdadero o falso, con una razón. (1) "Un modelo con pérdida de entrenamiento de cero es el mejor modelo." Falso: la curva tuvo pérdida de entrenamiento 0 y sacó 9 en el punto nuevo, contra 1.78 de la recta B. (2) "Una vez que elegiste un modelo con el conjunto de validación, su pérdida de validación es una puntuación final justa." Falso: elegir favorece al ganador; la puntuación final justa viene del conjunto de prueba, leído una sola vez. (3) "Una λ demasiado grande puede hacer que un modelo se subajuste." Verdadero: λ = 9 jaló el fondo de 2 a 0.2.

<sub>Mira esta parte (en inglés): [16:52 Pon a prueba lo aprendido 2: ¿verdadero o falso?](https://youtu.be/PQ_nZeg30SM?t=1012) · [17:19 Pon a prueba lo aprendido 2: las respuestas](https://youtu.be/PQ_nZeg30SM?t=1039)</sub>

**Mito.** Carlini y colaboradores hicieron que GPT-2 escribiera mucho texto, escogieron las 1,800 piezas con más probabilidad de estar memorizadas y las revisaron: 604 eran texto de entrenamiento, palabra por palabra. Y sin embargo, su pérdida de entrenamiento era solo más o menos 10% menor que su pérdida de prueba.

<sub>Mira esta parte (en inglés): [17:50 Mito](https://youtu.be/PQ_nZeg30SM?t=1070) · [18:28 Lo que hoy no demuestra](https://youtu.be/PQ_nZeg30SM?t=1108)</sub>

<details class="deeper"><summary>Para profundizar: lo que dicen y no dicen 604 de 1,800</summary>

**Lo que dicen 604 de 1,800.** Carlini y colaboradores generaron 600,000 muestras de GPT-2, se quedaron con las 1,800 que juzgaron con más probabilidad de estar memorizadas (las 100 mejores de cada una de 3 × 6 maneras de generar y ordenar) y las compararon con el texto de entrenamiento (§§6.1–6.2). Así que 604 de 1,800 no es una tasa sobre todo el texto: cuenta cuántos de los sospechosos más probables eran copias. La brecha de más o menos 10% (§2.1) es otra clase de número, una pérdida promedio sobre todos los conjuntos de entrenamiento y de prueba. Los dos describen a GPT-2, cuya versión más grande tiene 1,500 millones de perillas, y ninguno dice nada de otro modelo.

</details>

## Términos clave

| Término | Significado |
|---|---|
| Perilla, parámetro | Un número que el modelo puede girar. Parámetro es la palabra formal |
| Pérdida | La media de una penalización por ejemplo (episodio 7) |
| Sorpresa | La penalización de una palabra: −ln de la probabilidad que el modelo le dio a la palabra que sí vino después |
| Conjunto de entrenamiento, pérdida de entrenamiento | Los ejemplos que se usan para girar las perillas, y la pérdida con ellos |
| Reservado, pérdida reservada | Ejemplos que se apartan, y la misma pérdida calculada con ellos. Nunca se da un paso con ellos |
| Generalización | Rendir bien con datos que el modelo nunca ha visto: "the ability to perform well on previously unobserved inputs" (es decir, la capacidad de rendir bien con entradas que no se habían observado antes) |
| El aprendiz, el memorizador | El modelo de antes de los diez pasos (da exactamente los números del lenguaje, y es nuestra vara de medir), y el modelo de después |
| Conjunto de validación | El examen de práctica: reservado, y usado para tomar decisiones (qué modelo, qué tasa de aprendizaje, cuándo parar) |
| Conjunto de prueba | El examen final: reservado, y leído una sola vez, hasta el final |
| Hiperparámetro | Un ajuste que el entrenamiento mismo no aprende: qué modelo, la tasa de aprendizaje, cuándo parar, λ |
| Subajuste | El modelo ni siquiera puede ajustarse a lo que entrena (la recta plana) |
| Sobreajuste | Una brecha demasiado grande entre el error de entrenamiento y el error con datos nuevos (la curva) |
| Error de prueba, error de generalización | El error con datos nuevos |
| Parada temprana | Revisa la pérdida de validación cada cierto tiempo, guarda una copia de las perillas en cada nuevo mínimo y entrega la mejor copia, no la última |
| Regularización | Cualquier cambio en cómo aprende un modelo que busca bajar su error con datos nuevos, pero no su error de entrenamiento |
| El cargo, λz² | Un término extra sobre una perilla grande. A menudo se le llama penalización, pero solo mira la perilla, nunca un ejemplo |
| λ (lambda) | Qué tan fuerte es el cargo. Un hiperparámetro, que se elige con el conjunto de validación |
| Decaimiento de pesos | El cargo durante el entrenamiento: encoge un poco las perillas antes de cada paso de siempre |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, en el mismo orden y con los mismos nombres (el aprendiz, el memorizador, la recta plana, la recta B, la curva, el cargo). Imprime cada línea de las tablas a mano, resuelve las tres perillas de la curva a partir de los tres puntos, grafica la corrida de parada temprana y comprueba cada valor con un `assert`. Donde el video se detiene, el notebook dice **Predice primero**. Al final hay una sección **Para ir más allá** que resuelve cuatro extras que el video se salta: la perplejidad, el sesgo y la varianza, más sobre el cargo, y el dropout. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| Apertura | El deslizador del episodio 9, diez pasos con tasa de aprendizaje 5 sobre una oración de "tapete", y luego veinte oraciones nuevas | 0.30 → 0.984 · 1.204 → 0.016 · 1.335 → 3.624 |
| 1 | A dónde se fue lo que sobró; las veinte oraciones reservadas; las dos pérdidas reservadas a mano; por qué la pérdida de entrenamiento nos engañó | 0.0046, 0.0034, 0.008 · 26.701 ÷ 20 ≈ 1.335 · 72.5 ÷ 20 = 3.625 |
| Pon a prueba lo aprendido 1 | Un conjunto reservado de dos oraciones | 1.41 · 2.70 |
| 2 | Los tres puntos del episodio 7: la recta plana, la recta B y la curva (con sus tres perillas resueltas a partir de los puntos), el punto nuevo, y si el 8 tuvo suerte | 14/9 · 1/18 · 0 · 169/9, 16/9, 9 · 35/6 |
| 3 | Tres conjuntos, espiar, la corrida de parada temprana (gráfica) y el cargo sobre una perilla grande | 1.9, 2.1, 2.0 · 2.303 → 0.477 · paso 3: 1.336 · 2, 1.6, 1, 0.2 |
| Pon a prueba lo aprendido 2 | Tres afirmaciones, cada una comprobada en código | falso, falso, verdadero |
| Mito | El embudo de Carlini y colaboradores | 1,800 → 604 |
| Pruébalo tú | Los tres ejercicios de "inténtalo esta semana" como celdas abiertas que esperan tu predicción. Las respuestas están detrás de una celda marcada **Respuestas** | tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 13 - Generalización/notebook.ipynb"
# PASS  es/Episodio 13 - Generalización/notebook.ipynb
```

## Inténtalo

Un lápiz y un cuarto de hora.

1. A mano, ponle al punto nuevo la etiqueta 6 en lugar de 8, y encuentra qué modelo falla menos (`my_misses`).
2. En el notebook, copia el ciclo del memorizador, corre tres pasos en lugar de diez y calcula las dos pérdidas. Ya tienes una copia lista (`my_steps`, `my_guess`).
3. A mano, encuentra el fondo de (z − 2)² + λz² con λ = 1/3 (`my_bottom`).

Las respuestas están en el notebook, detrás de la celda marcada **Respuestas**.

El error que debes evitar: tomar cualquier decisión con el conjunto de prueba.

## Pon a prueba lo aprendido

1. ¿Cuál es la diferencia entre la pérdida de entrenamiento y la pérdida reservada? ¿Alguna vez se da un paso con las oraciones reservadas?
2. Diez pasos con una oración de "tapete" llevaron la pérdida de entrenamiento de 1.204 a 0.016. ¿Qué pasó con la pérdida de las veinte oraciones nuevas, y por qué?
3. Después de los diez pasos, tapete tiene 0.984. ¿A dónde se fue el resto de la probabilidad, y qué le pasó a piso?
4. ¿Por qué el 1.335 del aprendiz es una vara de medir? ¿Podría algún modelo sacar menos con estas veinte oraciones?
5. En los tres puntos del episodio 7, la curva tiene una pérdida de entrenamiento de 0. ¿Por qué no es casualidad, y por qué no la convierte en el mejor modelo?
6. En el punto nuevo (4, 8), ¿qué modelo falla por menos? ¿Cuál se subajusta y cuál se sobreajusta?
7. ¿Para qué sirve cada uno de los tres conjuntos? ¿Cuál toma decisiones y cuál se lee una sola vez?
8. ¿Por qué elegir con un conjunto lo desgasta un poco? ¿Qué quiere decir "su puntuación lo favorece"?
9. En la corrida de parada temprana, la pérdida de entrenamiento baja en cada paso. ¿Con qué paso te quedas, y por qué? ¿Su pérdida de validación es una puntuación final justa?
10. ¿Dónde está el fondo de (z − 2)² + λz²? ¿Qué pasa con λ = 9, y quién elige λ?
11. "Si la pérdida de entrenamiento y la pérdida reservada están cerca, el modelo no memorizó nada." ¿Qué dicen los números de Carlini y colaboradores?

<details><summary>Respuestas</summary>

1. Las dos son la misma pérdida, la media de una penalización por ejemplo. La pérdida de entrenamiento se calcula con las oraciones que se usaron para girar las perillas; la reservada, con oraciones que se apartaron. Nunca se da un paso con las oraciones reservadas: solo sirven para medir.
2. Subió, de 1.335 a 3.624, más de dos veces y media donde empezó. El modelo no aprendió más sobre cómo terminan las oraciones; se aprendió una oración de memoria. La pérdida de entrenamiento se midió con la única oración con la que entrenó.
3. Solo se movió la puntuación de tapete, así que piso, sofá y otro se repartieron el 0.016 que sobra en su proporción de antes: piso unos 0.0046 (dos séptimos), sofá unos 0.0034, otro 0.008 (la mitad). Piso pasó de 1 posibilidad en 5 a menos de 1 en 200, así que cada oración de piso ahora cuesta unos cinco.
4. El aprendiz da exactamente los números del lenguaje. Su 1.335 es la entropía de esta mezcla del episodio 4, y ningún modelo puede sacar menos con estas oraciones. Nunca se entrenó; está ahí para medir contra él.
5. Una curva que se dobla con tres perillas siempre puede pasar por tres puntos, mientras sus entradas sean distintas. El cero solo dice que el modelo se ajusta a los ejemplos que vio. Con tantas perillas como ejemplos, el cero puede salir gratis: la curva se dobló para pasar por los pequeños errores de los puntos, que parecen ruido, y el ruido no se repite con datos nuevos.
6. La recta B: falla por 4/3 (al cuadrado, unos 1.78). La curva falla por 3 (al cuadrado, 9) y la recta plana por 13/3 (al cuadrado, unos 18.8). La recta plana se subajusta: ni siquiera puede ajustarse a lo que entrena. La curva se sobreajusta: 0 en los puntos que vio, 9 en el nuevo.
7. El conjunto de entrenamiento (la tarea) gira las perillas. El conjunto de validación (el examen de práctica) toma las decisiones: qué modelo, qué tasa de aprendizaje, cuándo parar. El conjunto de prueba (el examen final) se lee una sola vez, hasta el final.
8. Cuando eliges la mejor puntuación, eliges en parte la que tuvo suerte. En el ejemplo inventado, tres modelos igual de buenos (puntuación verdadera 2) sacan 1.9, 2.1 y 2.0; nos quedamos con el 1.9, pero no es mejor. Su puntuación se ve mejor de lo que de verdad es el modelo. Por eso una puntuación final justa necesita un conjunto de prueba que no tomó ninguna decisión.
9. El paso 3, donde la pérdida de validación es la más baja (1.336); después sube, hasta 1.546 en el paso 8, mientras el modelo memoriza la única oración de entrenamiento. No es una puntuación final justa: el paso 3 se eligió por ese número, así que lo favorece un poco. Una puntuación final justa necesita un conjunto de prueba.
10. En 2 ÷ (1 + λ): 2, 1.6, 1 y 0.2 para λ = 0, ¼, 1 y 9. Con λ = 9 el cargo ahoga a los datos y el modelo se subajusta. λ es un hiperparámetro, que se elige con el conjunto de validación.
11. Una brecha pequeña sí quiere decir que el texto nuevo le va más o menos igual que el viejo, en promedio. Pero la pérdida de entrenamiento de GPT-2 era solo más o menos 10% menor que su pérdida de prueba, y de las 1,800 piezas generadas con más probabilidad de estar memorizadas, 604 eran texto de entrenamiento, palabra por palabra. Un promedio puede esconder unos cuantos textos aprendidos de memoria.

</details>

## Errores comunes

Tres tropiezos que el playground detecta más seguido, cada uno con la idea correcta.

1. **"La pérdida de entrenamiento bajó, así que el modelo aprendió."** Bajó de 1.204 a 0.016. Pero esa pérdida cuenta solo la única oración de entrenamiento. La probabilidad que ganó tapete salió de piso, sofá y otro, y 14 de las 20 oraciones reservadas terminan en una de esas, así que la pérdida reservada subió de 1.335 a 3.624. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=1)
2. **"Elige el modelo por su puntuación de prueba: el examen final es lo más oficial."** Cada decisión que se toma con el conjunto de prueba lo desgasta un poco. La validación elige; el conjunto de prueba se guarda sellado para el único reporte final. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#heldout&m=6)
3. **"Un cargo más grande sobre las perillas solo puede ayudar."** El cargo combate el sobreajuste, así que parece que solo puede ayudar. Pero con λ = 9 el fondo queda en 0.2, lejos del 2 de los datos: los datos perdieron, y el modelo se subajusta. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/13/playground.html#charge&m=4)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- Google for Developers, [Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting) (Machine Learning Crash Course).

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016): [capítulo 5](https://www.deeplearningbook.org/contents/ml.html), §5.2 (capacidad, sobreajuste y subajuste), §5.2.2 (regularización) y §5.3 (conjuntos de validación); [capítulo 7](https://www.deeplearningbook.org/contents/regularization.html), §7.1.1 (decaimiento de pesos) y §7.8 (parada temprana).

**Los artículos**

- Carlini et al., ["Extracting Training Data from Large Language Models"](https://arxiv.org/abs/2012.07805), arXiv:2012.07805, §2.1 y §6.
- Belkin, Hsu, Ma y Mandal, ["Reconciling modern machine-learning practice and the classical bias–variance trade-off"](https://arxiv.org/abs/1812.11118), arXiv:1812.11118; *PNAS* (2019), doi:10.1073/pnas.1903070116.

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 13".

## Correcciones

Todavía ninguna.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 13: Generalización: sobreajuste, validación, regularización [edición en español del episodio 13, *Generalization: Overfitting, Validation, Regularization*]. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/PQ_nZeg30SM

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep13,
  author = {Espinoza, Mark D.},
  title  = {Episodio 13: Generalización: sobreajuste, validación, regularización},
  note   = {Edición en español de "Episode 13: Generalization: Overfitting, Validation, Regularization"},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/PQ_nZeg30SM}
}
```

</details>

---

**Anterior:** [Episodio 12, El momentum, a mano](https://youtu.be/NdmZ15SWEsU) (video en inglés) · [página del episodio](../Episodio%2012%20-%20El%20momentum%2C%20a%20mano/)

**Siguiente:** Episodio 14, Convertir texto en ejemplos de entrenamiento (por ahora solo en inglés). Nuestra oración de siempre, "El gato se sentó en el tapete porque estaba cansado" (en inglés, "The cat sat on the mat because it was tired"), se convierte en muchas preguntas de la siguiente palabra; con más ejemplos, y más variados, memorizar se vuelve mucho más difícil. Viene en el siguiente episodio; el notebook para adelantarte ya está listo: [Episode 14 - Training Examples](../../notebooks/Episode%2014%20-%20Training%20Examples.ipynb) (en inglés).

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
