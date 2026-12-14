# Episodio 12 · El momentum, a mano

[![Ver en YouTube, en inglés](https://img.shields.io/badge/ver-YouTube%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/NdmZ15SWEsU) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2012%20-%20El%20momentum%2C%20a%20mano/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/12/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2012%20-%20Momentum%2C%20by%20Hand/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20traducida-lightgrey)](transcripcion/Episodio%2012%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/pBH-ymomNUA)

**Video en español:** próximamente. Mientras tanto, puedes ver la [versión en inglés](https://youtu.be/NdmZ15SWEsU) · [Página del episodio en inglés](../../Episode%2012%20-%20Momentum%2C%20by%20Hand/)

> **Un aviso sobre el inglés.** Por ahora el video y las diapositivas de este episodio solo existen en inglés. Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground ya están en español. Los números son exactamente los mismos que en el video: las pendientes, los valles y las demás cifras de este episodio son ejemplos de juguete, no salidas de un modelo real. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 20:04 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · **Matemáticas:** la regla del momentum en dos líneas, velocidad máxima = empujón ÷ (1 − γ), y por qué conservar una parte del paso anterior acelera un empujón constante y calma uno que cambia de dirección todo el tiempo · **Código:** NumPy y matplotlib, corre en cualquier lado

El episodio pasado dejó a un caminante en un tramo largo y casi plano. La pendiente era 0.001 en todos lados y η era 0.1, así que cada paso avanzaba una diezmilésima y una distancia de 1 tomaba 10,000 pasos. Este episodio cambia una sola cosa: la misma pendiente, la misma tasa de aprendizaje y una línea más en la regla. Ahora la misma distancia toma 1,009 pasos, más o menos una décima parte del arrastre. Nada del terreno cambió. La línea extra es memoria: cada paso recuerda el paso anterior y conserva casi todo. Este episodio construye esa línea a mano, en tres partes: la regla misma, probada en el tramo plano y en un valle sencillo; el tazón alargado del episodio 9; y el punto silla y los dos valles del episodio 11, con una lista honesta de lo que el momentum, o impulso, no puede hacer.

> **Cómo enseña este episodio.** Este episodio está hecho para usarse con lápiz. Ocho veces, el video hace una pregunta, muestra en pantalla todo lo que necesitas y se detiene unos segundos para que predigas la respuesta antes de revelarla. Dos comprobaciones más largas, una después de la primera parte y otra después de la tercera, te piden pausar y resolver un problema completo. El notebook marca esos mismos momentos con **Predice primero**.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, unos 20 minutos) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 12](https://kinvecta.github.io/how-llms-work/es/12/playground.html): seis escenas, *El tramo plano*, *El valle*, *El tazón alargado*, *El punto silla*, *Dos valles* y *El mapa del momentum*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/12/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 12: El tramo plano · El valle · El tazón alargado · El punto silla · Dos valles · El mapa del momentum"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) (el tazón alargado) y el [episodio 11](../Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/) (el tramo plano, el punto silla y los dos valles). El [episodio 10](../Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/) ayuda para la mención de los minilotes (en inglés, mini-batch). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Los tiempos son los del video en inglés. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/12/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video en inglés (37 capítulos)</summary>

- [0:00](https://youtu.be/NdmZ15SWEsU?t=0) La misma pendiente, una línea más: ¿cuántos pasos?
- [0:42](https://youtu.be/NdmZ15SWEsU?t=42) Unos mil: la línea extra es memoria · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=3)
- [1:05](https://youtu.be/NdmZ15SWEsU?t=65) Episodio 12: el momentum, a mano
- [1:34](https://youtu.be/NdmZ15SWEsU?t=94) Las palabras: pérdida, pendiente, eta, z
- [2:06](https://youtu.be/NdmZ15SWEsU?t=126) Primera parte: imagina una pelota que rueda
- [2:39](https://youtu.be/NdmZ15SWEsU?t=159) La regla completa, en dos líneas
- [3:18](https://youtu.be/NdmZ15SWEsU?t=198) El tramo plano, a mano · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=1)
- [4:02](https://youtu.be/NdmZ15SWEsU?t=242) ¿v se estabiliza? Adivina · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=6)
- [4:29](https://youtu.be/NdmZ15SWEsU?t=269) Se estabiliza en diez veces
- [5:07](https://youtu.be/NdmZ15SWEsU?t=307) Velocidad máxima = empujón ÷ (1 − gamma) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=2)
- [5:37](https://youtu.be/NdmZ15SWEsU?t=337) Un valle: ¿la pelota cruzará el fondo? · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#valley&m=1)
- [6:06](https://youtu.be/NdmZ15SWEsU?t=366) Pasa de largo, paso a paso · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#valley&m=2)
- [6:47](https://youtu.be/NdmZ15SWEsU?t=407) Llega primero, se asienta al final · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#valley&m=3)
- [7:27](https://youtu.be/NdmZ15SWEsU?t=447) El error fácil: más momentum · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#valley&m=4)
- [7:56](https://youtu.be/NdmZ15SWEsU?t=476) Pon a prueba lo aprendido 1 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#flat-stretch&m=4)
- [8:22](https://youtu.be/NdmZ15SWEsU?t=502) Pon a prueba lo aprendido 1: la respuesta
- [8:57](https://youtu.be/NdmZ15SWEsU?t=537) Segunda parte: el tazón alargado del episodio 9
- [9:34](https://youtu.be/NdmZ15SWEsU?t=574) La perilla empinada, a mano
- [10:13](https://youtu.be/NdmZ15SWEsU?t=613) Tu turno: el paso tres · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#stretched-bowl&m=1)
- [10:32](https://youtu.be/NdmZ15SWEsU?t=632) El paso tres: los vaivenes se achican
- [11:12](https://youtu.be/NdmZ15SWEsU?t=672) La perilla suave: la velocidad crece
- [11:49](https://youtu.be/NdmZ15SWEsU?t=709) Adivina: ¿cuántos pasos necesita la pelota? · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#stretched-bowl&m=2)
- [12:09](https://youtu.be/NdmZ15SWEsU?t=729) 51 pasos, y dos notas honestas · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#stretched-bowl&m=3)
- [12:52](https://youtu.be/NdmZ15SWEsU?t=772) Tercera parte: otra vez el punto silla. Adivina · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#saddle&m=1)
- [13:25](https://youtu.be/NdmZ15SWEsU?t=805) 11 pasos en lugar de 18
- [13:55](https://youtu.be/NdmZ15SWEsU?t=835) El paso dos: la pelota se adelanta · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#saddle&m=2)
- [14:28](https://youtu.be/NdmZ15SWEsU?t=868) Justo en la cresta: no hay nada que conservar · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#saddle&m=3)
- [14:53](https://youtu.be/NdmZ15SWEsU?t=893) Los dos valles: ¿se queda o cruza? · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#two-valleys&m=1)
- [15:30](https://youtu.be/NdmZ15SWEsU?t=930) La pelota cruza la cima · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#two-valleys&m=4)
- [16:08](https://youtu.be/NdmZ15SWEsU?t=968) Probemos esa solución · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#two-valleys&m=5)
- [16:30](https://youtu.be/NdmZ15SWEsU?t=990) Sale del valle profundo y cae en el poco profundo · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#two-valleys&m=3)
- [17:09](https://youtu.be/NdmZ15SWEsU?t=1029) Pon a prueba lo aprendido 2: ¿verdadero o falso?
- [17:33](https://youtu.be/NdmZ15SWEsU?t=1053) Pon a prueba lo aprendido 2: las tres son falsas
- [17:56](https://youtu.be/NdmZ15SWEsU?t=1076) Lo que el momentum no puede hacer
- [18:26](https://youtu.be/NdmZ15SWEsU?t=1106) Resumen
- [18:57](https://youtu.be/NdmZ15SWEsU?t=1137) Inténtalo esta semana
- [19:24](https://youtu.be/NdmZ15SWEsU?t=1164) Siguiente: generalización

</details>

<sub>Los tiempos siguen la lista de capítulos del video en inglés.</sub>

## Lo que vas a aprender

- La regla del momentum, en dos líneas, y por qué el descenso de gradiente simple es la misma regla con γ = 0
- Por qué la velocidad de la pelota en un tramo plano se estabiliza, y dónde: velocidad máxima = empujón ÷ (1 − γ)
- Por qué la pelota cruza el fondo de un valle que el caminante nunca cruza, y qué cuesta eso
- Por qué más momentum no siempre es mejor: la γ correcta depende del terreno
- Cómo una parte conservada del paso anterior calma la dirección empinada de un tazón alargado y acelera la suave
- Cuánto más rápido deja la pelota un punto silla, y por qué aun así no puede dejar una cresta exacta
- Por qué que te lleve por encima de una cima solo a veces te deja en el valle correcto

## Ideas clave

> **En palabras sencillas.** El caminante siente la pendiente, da un paso y se olvida. La pelota hace lo mismo, pero conserva parte de la velocidad que ya trae, como una pelota que rueda cuesta abajo y no puede detenerse en seco. En una pendiente larga y suave, esa memoria acumula velocidad; en el fondo de un valle, la lleva más allá.

- Dos nombres. El descenso de gradiente simple es **el caminante**: se detiene, siente la pendiente, da un paso y se olvida. El momentum es **la pelota**: lleva su velocidad de un paso al siguiente. La imagen de la pelota es de Ruder.
- La pelota lleva un número más, **v**, de velocidad: rapidez con dirección. Piensa en v como el paso que de verdad damos. Y hay un ajuste nuevo, **γ** (gamma): un número entre cero y uno que dice cuánta velocidad conservamos.
- η × pendiente es el paso completo del caminante. Llámalo **el empujón**. La regla completa son dos líneas: **v ← γ·v + η × pendiente**, y luego **z ← z − v**. En palabras: conserva parte del paso anterior, suma el empujón y muévete v. v empieza en 0. Con γ = 0, v es solo el empujón, y la regla es la del episodio 6 (z nueva = z vieja − η × pendiente): el caminante es una pelota con γ = 0.
- En el tramo plano (pendiente 0.001, η = 0.1, γ = 0.9) el empujón es 0.0001. Contando en diezmilésimas, v va 1, luego 1.9, luego 2.71. Las ganancias son +0.9 y luego +0.81: crece, pero cada vez menos.
- v se estabiliza. En cada paso se pierde una décima parte de v y se suma 1, y las dos cosas se equilibran cuando una décima de v es igual al empujón: v = 10. Así que la velocidad máxima es el empujón ÷ (1 − γ), diez veces el paso del caminante, y una distancia de 1 toma 1,000 pasos más 9 mientras la pelota agarra velocidad: 1,009, contra 10,000. Con γ = 0.5 la velocidad máxima es solo 2 × el paso del caminante. Ruder: el término de momentum γ "is usually set to 0.9 or a similar value" (es decir, "suele fijarse en 0.9 o un valor parecido").
- En el valle z² (η = 0.25, inicio en z = 1), el caminante va por 1/2, 1/4, 1/8 y nunca cruza el fondo. La pelota, con γ = 0.5, llega al fondo en el paso 2 y sigue de largo, hasta −1/4: en el fondo la pendiente es cero, pero v no. Sus vaivenes son 1, 1/4, 1/16. Para quedar a menos de 0.01 del fondo, el caminante necesita 7 pasos y la pelota necesita 13. En este valle la pelota llega primero y se asienta al final: el momentum cambia suavidad por velocidad.
- Un error fácil: "más momentum siempre es mejor". El mismo valle con γ = 0.9: z va 0.5, −0.2, −0.73, −0.842. Empezó en 1, y cuatro pasos después está casi igual de lejos, del otro lado. La γ correcta depende del terreno.
- El tazón alargado del episodio 9 es z₁² + 50 z₂², desde (1, 1). El mejor caso del caminante era η = 1/51, un factor de 49/51 ≈ 0.961, y 116 pasos para dejar las dos perillas a menos de 0.01 del fondo. La pelota (γ = 0.5, η = 0.02) le da a cada perilla su propia v.
- En la perilla empinada el empujón es 2 z₂, y z₂ va 1, −1, 0, 0.5, −0.25, −0.125, 0.1875. Los vaivenes se achican: cada vez que el empujón cambia de dirección, la mitad conservada trabaja en su contra. El caminante con η = 0.02 tiene ahí un factor de −1 y rebota +1, −1 para siempre.
- En la perilla suave el empujón es 0.04 z₁ y sigue apuntando hacia el mismo lado, así que la velocidad crece, como en el tramo plano: v va 0.04, 0.0584, 0.0653, 0.0661.
- La pelota necesita 51 pasos, contra los 116 del mejor caso del caminante. Ruder: el momentum "helps accelerate SGD in the relevant direction and dampens oscillations" (es decir, "ayuda a acelerar el SGD en la dirección relevante y amortigua las oscilaciones"). Dos notas honestas: la comparación es con el mejor caso del caminante, porque con η = 0.02 el caminante nunca se asienta; y γ = 0.9 le va peor que 0.5 en este tazón, unos 90 pasos.
- En el punto silla del episodio 11 (z₁² − z₂², η = 0.25, inicio en (1, 0.001)), el caminante multiplicaba z₂ por 1.5 en cada paso y z₂ pasaba de 1 en el paso 18. La pelota, con γ = 0.9, necesita 11 pasos. En una cuesta el empujón crece en cada paso, y la pelota conserva casi todo de cada uno.
- Si empiezas justo en la cresta, z₂ = 0, nada cambia: pendiente 0, empujón 0, v = 0, y 0.9 × 0 = 0. Pendiente cero, velocidad cero, nada que conservar. z₂ se queda en 0 para siempre, con momentum o sin él. Para darle un empujoncito todavía hace falta el ruido del episodio 10.
- En los dos valles del episodio 11 (η = 0.01), el caminante que sale de z = 2 llega a 1.04 y se asienta en el valle poco profundo, pérdida 27. La pelota, con γ = 0.8, va 1.04, luego casi 0.26, luego casi −0.32: pasa sobre la cima y se asienta en z = −2, pérdida 0.
- El giro: la misma pelota desde z = −3, donde el caminante termina en −2 con pérdida 0. El primer paso cae en −1.56, que ya pasó el fondo del valle, y la pelota sigue: −0.619, −0.032, +0.43, sobre la cima en el paso 4. Se asienta en z = 1, pérdida 27. El momentum no sabe cuál valle es mejor.
- Lo que el momentum no puede hacer: dejar una cresta exacta; elegir el mejor valle; y con demasiada γ rebota: más memoria, más te pasas del fondo. La γ correcta depende de un terreno que no vemos (los excursionistas en la niebla del episodio 9). Lo que sí hace: acelera las pendientes largas y suaves, y calma un vaivén empinado.

## Resuelto a mano

**La regla.** v ← γ·v + η × pendiente, y luego z ← z − v. v empieza en 0.

<sub>Mira esta parte (en inglés): [2:39 La regla completa, en dos líneas](https://youtu.be/NdmZ15SWEsU?t=159)</sub>

**El tramo plano.** Pendiente 0.001, η = 0.1, γ = 0.9. El empujón es 0.1 × 0.001 = 0.0001. Cuenta en diezmilésimas, así que el empujón es 1.

<sub>Mira esta parte (en inglés): [3:18 El tramo plano, a mano](https://youtu.be/NdmZ15SWEsU?t=198)</sub>

> **En palabras sencillas.** Imagina el mismo terreno largo y casi plano. El caminante da siempre el mismo pasito, mientras que la pelota conserva casi todo su último paso y le suma un nuevo empujoncito, así que cada paso es un poco más grande que el anterior. Acelera, pero no sin límite: en cada paso también suelta una décima parte.

| Paso | Nueve décimos de la v anterior | Suma el empujón | v | En decimales |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 0.9 × 0 = 0 | 0 + 1 | **1** | 0.0001 |
| 2 | 0.9 × 1 = 0.9 | 0.9 + 1 | **1.9** | 0.00019 |
| 3 | 0.9 × 1.9 = 1.71 | 1.71 + 1 | **2.71** | 0.000271 |

**Qué observar:** cada paso suma menos que el anterior: +0.9, luego +0.81.

**Dónde se estabiliza.** En cada paso se pierde una décima parte de v y se suma 1. Se equilibran cuando v ÷ 10 = 1, así que v = 10. Comprobación: 0.9 × 10 + 1 = 10. En decimales: v = 0.9v + 0.0001, así que 0.1v = 0.0001, así que v = 0.001, diez veces el paso del caminante.

<sub>Mira esta parte (en inglés): [4:29 Se estabiliza en diez veces](https://youtu.be/NdmZ15SWEsU?t=269)</sub>

**Velocidad máxima = empujón ÷ (1 − γ).** 1 ÷ (1 − 0.9) = 10. Una distancia de 1 toma 1,000 pasos a velocidad máxima, más 9 mientras la pelota agarra velocidad: **1,009**, contra los **10,000** del caminante.

<sub>Mira esta parte (en inglés): [5:07 Velocidad máxima = empujón ÷ (1 − gamma)](https://youtu.be/NdmZ15SWEsU?t=307)</sub>

<!--fig new:ep12-v-levels-off | En el tramo plano (empujón = 1 diezmilésima) la v de la pelota sube 1, 1.9, 2.71, … rumbo a la velocidad máxima punteada 1 ÷ (1 − 0.9) = 10, diez veces el 1 constante del caminante. Con γ = 0.5 se estabiliza en 2. Una distancia de 1 le toma al caminante 10,000 pasos y a la pelota 1,009.-->

<details class="deeper"><summary>Para profundizar: la velocidad máxima, exactamente</summary>

**La velocidad máxima, exactamente.** Con un empujón constante, al desenrollar la regla se obtiene v[n] = empujón × (1 − γⁿ) ÷ (1 − γ) después de n pasos, una serie geométrica, así que v sube hacia empujón ÷ (1 − γ) para cualquier γ desde 0 hasta (sin incluir) 1. Sumando las velocidades, una distancia D toma más o menos D ÷ (velocidad máxima) + γ ÷ (1 − γ) pasos una vez que pasa el arranque (γⁿ cerca de 0): aquí 1,000 + 9 = 1,009. Todo esto necesita un empujón constante, como el del tramo plano del [episodio 11](../Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/); donde la pendiente cambia de un paso al siguiente, la velocidad máxima es una guía, no una promesa. La actualización misma es la ecuación 4 de Ruder (§4.1).

</details>

**El valle.** Pérdida z², pendiente 2z, η = 0.25, γ = 0.5, inicio en z = 1. El empujón es ¼ × 2z = ½ z.

<sub>Mira esta parte (en inglés): [6:06 Pasa de largo, paso a paso](https://youtu.be/NdmZ15SWEsU?t=366) · [6:47 Llega primero, se asienta al final](https://youtu.be/NdmZ15SWEsU?t=407)</sub>

> **En palabras sencillas.** Ahora un valle cuyo fondo está en z = 0. El caminante va más lento a medida que el terreno se aplana y nunca llega. La pelota ya va rodando cuando llega al fondo, y el terreno plano no la detiene: sube por el otro lado, regresa y vuelve a pasar de largo, un poco menos cada vez.

| Paso | Conserva la mitad de v | Empujón = ½ z | v | z |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 0 | 1/2 | 1/2 | **1/2** |
| 2 | 1/4 | 1/4 | 1/2 | **0** |
| 3 | 1/4 | 0 | 1/4 | **−1/4** |
| 4 | 1/8 | −1/8 | 0 | **−1/4** |
| 5 | | | −1/8 | **−1/8** |
| 6 | | | −1/8 | **0** |
| 7 | | | | **+1/16** |

**Qué observar:** compara z con la del caminante, 1/2, 1/4, 1/8: la pelota y el caminante coinciden después del paso 1 (1/2) y se separan desde el paso 2 (0 contra 1/4); solo la z de la pelota cambia de signo.

El caminante, para comparar: 1/2, 1/4, 1/8, y 1/64 después de seis pasos, sin pasar nunca del fondo. Los tamaños de los vaivenes de la pelota: 1, 1/4, 1/16, luego 1/64. Para quedar a menos de 0.01 del fondo, el caminante necesita **7** pasos y la pelota necesita **13**.

**El mismo valle con γ = 0.9.** z = 0.5, −0.2, −0.73, −0.842.

<sub>Mira esta parte (en inglés): [7:27 El error fácil: más momentum](https://youtu.be/NdmZ15SWEsU?t=447)</sub>

<!--fig new:ep12-valley-paths | El valle z² desde z = 1. A la izquierda, γ = 0.5: el caminante (círculos) se desliza 1/2, 1/4, 1/8 y nunca cruza el fondo; la pelota está en 0 después del paso 2, en −1/4 después del paso 3, y regresa a +1/16 después del paso 7. A la derecha, γ = 0.9: la pelota está en −0.842 después del paso 4, casi tan lejos como empezó.-->

<details class="deeper"><summary>Para profundizar: una línea para z</summary>

**Una línea para z.** En un valle κz² (pendiente 2κz; este tiene κ = 1), las dos líneas de la regla se combinan, a partir del paso 2, en z[t+1] = (1 + γ − 2ηκ)·z[t] − γ·z[t−1] (deducida de la ecuación 4 de Ruder, §4.1), donde z[t] es z después del paso t. Aquí 2ηκ = ½: con γ = 0.5, z[2] = 1 × ½ − ½ × 1 = 0 y z[3] = 0 − ½ × ½ = −¼, la tabla. z sigue cruzando el fondo exactamente cuando 2ηκ > (1 − √γ)²: aquí ½ > 0.09. Para el caminante (γ = 0) eso requiere 2ηκ > 1, un factor negativo: nunca en este valle (factor ½), pero sí en la perilla empinada del tazón alargado. Todo esto necesita una sola constante κ.

</details>

**Pon a prueba lo aprendido 1.** Pendiente constante 0.002, η = 0.1, γ = 0.5. El empujón es 0.1 × 0.002 = 0.0002, que son 2 diezmilésimas. Paso 1: no hay nada que conservar, así que v = 2. Paso 2: ½ × 2 + 2 = 3. Paso 3: ½ × 3 + 2 = 3.5. En decimales: 0.0002, 0.0003, 0.00035. La velocidad máxima: la mitad de v debe ser igual al empujón, v ÷ 2 = 2, así que v = 4 (0.0004, el doble del paso del caminante).

<sub>Mira esta parte (en inglés): [7:56 Pon a prueba lo aprendido 1](https://youtu.be/NdmZ15SWEsU?t=476) · [8:22 Pon a prueba lo aprendido 1: la respuesta](https://youtu.be/NdmZ15SWEsU?t=502)</sub>

**El tazón alargado, perilla empinada.** Pérdida z₁² + 50 z₂², γ = 0.5, η = 0.02. La pendiente para z₂ es 100 z₂, así que el empujón es 0.02 × 100 z₂ = 2 z₂.

<sub>Mira esta parte (en inglés): [9:34 La perilla empinada, a mano](https://youtu.be/NdmZ15SWEsU?t=574) · [10:13 Tu turno: el paso tres](https://youtu.be/NdmZ15SWEsU?t=613) · [10:32 El paso tres: los vaivenes se achican](https://youtu.be/NdmZ15SWEsU?t=632)</sub>

> **En palabras sencillas.** El tazón alargado del episodio 9 es como un canal largo y angosto: empinado a lo ancho, suave a lo largo. Cada perilla guarda su propia velocidad, así que la misma regla puede comportarse muy distinto en las dos. Fíjate en lo que hace el empujón de un paso al siguiente en cada perilla.

| Paso | Conserva la mitad de v | Empujón = 2 z₂ | v | z₂ |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 0 | 2 | 2 | 1 − 2 = **−1** |
| 2 | 1 | −2 | −1 | −1 − (−1) = **0** |
| 3 (tu turno) | −0.5 | 0 | −0.5 | 0 − (−0.5) = **0.5** |
| 4 | | | 0.75 | **−0.25** |
| 5 | | | −0.125 | **−0.125** |
| 6 | | | −0.3125 | **0.1875** |

**Qué observar:** los puntos de giro de z₂, −1, 0.5, −0.25, 0.1875, cambian de lado de 0 cada vez y se acercan cada vez más a 0.

**El tazón alargado, perilla suave.** La pendiente para z₁ es 2 z₁, así que el empujón es 0.02 × 2 z₁ = 0.04 z₁.

<sub>Mira esta parte (en inglés): [11:12 La perilla suave: la velocidad crece](https://youtu.be/NdmZ15SWEsU?t=672)</sub>

| Paso | v | z₁ |
|:--:|:--:|:--:|
| 1 | 0.04 | 0.96 |
| 2 | 0.02 + 0.0384 = 0.0584 | 0.9016 |
| 3 | 0.0653 | 0.8363 |
| 4 | 0.0661 | 0.7703 |

**Qué observar:** en estos cuatro pasos v crece, pero cada vez menos: más o menos +0.018, +0.007 y luego +0.001. Llega a su máximo en el paso 4: a medida que z₁ se achica, también se achica el empujón.

<!--fig new:ep12-two-knobs | El tazón alargado, γ = 0.5, η = 0.02. A la izquierda, la perilla empinada z₂: el caminante con la misma η rebota +1, −1 para siempre, mientras que la pelota va por 1, −1, 0, 0.5, −0.25, −0.125, 0.1875. A la derecha, la perilla suave z₁: la velocidad de la pelota crece, 0.04, 0.0584, 0.0653, 0.0661.-->

**La cuenta.** La pelota: **51** pasos. El mejor caso del caminante (η = 1/51, factor 49/51 ≈ 0.961): **116**. Con γ = 0.9 y η = 0.02: unos 90 (88 para asentarse).

<sub>Mira esta parte (en inglés): [11:49 Adivina: ¿cuántos pasos necesita la pelota?](https://youtu.be/NdmZ15SWEsU?t=709) · [12:09 51 pasos, y dos notas honestas](https://youtu.be/NdmZ15SWEsU?t=729)</sub>

<details class="deeper"><summary>Para profundizar: qué fija el 51</summary>

**Qué fija el 51.** Cada perilla es su propio tazón chiquito, con su propia copia de la recurrencia de una línea de la caja del valle, donde 2ηκ es 2 en la perilla empinada (κ = 50) y 0.04 en la suave (κ = 1). Perilla empinada: las raíces son complejas, y los vaivenes se achican por √γ ≈ 0.71 en cada paso. Perilla suave: la raíz más grande es de más o menos 0.911, contra el 0.96 del caminante con la misma η. Así que la perilla suave es la lenta, y 0.911ⁿ ≈ 0.01 da n ≈ 50, cerca del 51 contado. Esta división en perillas funciona porque las direcciones empinada y suave de este tazón coinciden con z₂ y z₁ ([episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/)).

</details>

**El punto silla.** Pérdida z₁² − z₂², η = 0.25, γ = 0.9, inicio en (1, 0.001). Cuenta z₂ en milésimas, así que empieza en 1. La pendiente es −2z₂, así que el empujón es ¼ × (−2z₂) = −½ z₂.

<sub>Mira esta parte (en inglés): [12:52 Tercera parte: otra vez el punto silla. Adivina](https://youtu.be/NdmZ15SWEsU?t=772) · [13:25 11 pasos en lugar de 18](https://youtu.be/NdmZ15SWEsU?t=805) · [13:55 El paso dos: la pelota se adelanta](https://youtu.be/NdmZ15SWEsU?t=835)</sub>

> **En palabras sencillas.** El punto silla es una cuesta en una dirección y un valle en la otra, y empezamos un pelito fuera de la cresta, así que z₂ es un desvío minúsculo. En una cuesta, un empujoncito crece un poco más en cada paso. La pelota conserva casi todo de cada empujón, así que su empujoncito crece más rápido que el del caminante.

| Paso | Conserva nueve décimos de v | Empujón = −½ z₂ | v | z₂ | En decimales |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | 0 | −0.5 | −0.5 | 1 + 0.5 = **1.5** | 0.0015 |
| 2 | 0.9 × (−0.5) = −0.45 | −0.75 | −1.2 | **2.7** | 0.0027 |
| 3 | | | −2.43 | **5.13** | 0.00513 |

**Qué observar:** el paso 1 es exactamente el del caminante (1.5); desde el paso 2, el 0.9 conservado de v se suma a un empujón que crece con z₂, así que v crece en tamaño en cada paso: −0.5, −1.2, −2.43.

Después de dos pasos el caminante lleva 2.25. z₂ pasa de 1 en el paso **11** para la pelota y en el paso **18** para el caminante.

<details class="deeper"><summary>Para profundizar: crecimiento por paso en la cuesta</summary>

**Crecimiento por paso en la cuesta.** La misma recurrencia, ahora con κ = −1 para z₂ (una cuesta), así que 2ηκ = −½ y γ = 0.9: z₂[t+1] = 2.4·z₂[t] − 0.9·z₂[t−1]. Su raíz más grande es de más o menos 1.93, así que z₂ termina creciendo unas 1.93 veces por paso, contra las 1.5 del caminante ([episodio 11](../Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/)). Las razones de la tabla, 1.8 y luego 1.9, se van acercando a ese valor. En la cresta exacta z₂ = 0, cada término de la recurrencia es 0 y se queda en 0. Las dos perillas no interactúan en esta pérdida, así que aquí es exacto; en una pérdida real la curvatura cambia a medida que te mueves, y 1.93 es solo una tasa local.

</details>

**Los dos valles, desde z = 2.** Pérdida 3z⁴ + 4z³ − 12z² + 32, pendiente 12z (z − 1)(z + 2), η = 0.01, γ = 0.8.

<sub>Mira esta parte (en inglés): [14:53 Los dos valles: ¿se queda o cruza?](https://youtu.be/NdmZ15SWEsU?t=893) · [15:30 La pelota cruza la cima](https://youtu.be/NdmZ15SWEsU?t=930)</sub>

> **En palabras sencillas.** Dos valles con una colina en medio: uno profundo en z = −2 y uno poco profundo en z = 1. A la pelota la lleva su velocidad, y la velocidad puede llevarla sobre la colina. En qué valle termina depende de dónde empezó.

| Paso | Conserva 0.8 × v | Empujón | v | z |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 0 | pendiente 96, empujón 0.96 | 0.96 | **1.04** |
| 2 | 0.8 × 0.96 = 0.768 | pendiente ≈ 1.52, empujón ≈ 0.0152 | 0.7832 | **0.2568** |
| 3 | | | | **−0.318** |

**Qué observar:** z = 1 es el fondo del valle poco profundo, y la pelota lo atraviesa rodando entre los pasos 1 y 2, donde el caminante se detuvo.

En el paso 2 casi toda la v es memoria. La pelota pasa sobre la cima en el paso 3 y se asienta en z = −2, pérdida 0. El caminante desde el mismo inicio se asienta en z = 1, pérdida 27.

**Los dos valles, desde z = −3.** El primer paso: v = −1.44, y cae en −1.56, que ya pasó el fondo del valle en −2. Luego −0.619, −0.032, +0.43: sobre la cima en el paso 4. Se asienta en z = 1, pérdida 27. El caminante desde −3 termina en −2, pérdida 0.

<sub>Mira esta parte (en inglés): [16:08 Probemos esa solución](https://youtu.be/NdmZ15SWEsU?t=968) · [16:30 Sale del valle profundo y cae en el poco profundo](https://youtu.be/NdmZ15SWEsU?t=990)</sub>

<!--fig new:ep12-two-valleys | La pérdida 3z⁴ + 4z³ − 12z² + 32: valle profundo en z = −2 (pérdida 0), cima en z = 0 (pérdida 32), valle poco profundo en z = 1 (pérdida 27). Desde z = 2 la pelota (γ = 0.8) pasa sobre la cima en el paso 3 y se asienta en el valle profundo; desde z = −3 pasa en el paso 4 y se asienta en el poco profundo. El caminante termina en el otro valle cada vez.-->

**Pon a prueba lo aprendido 2.** Verdadero o falso, con una razón. (1) "El momentum siempre encuentra el valle más profundo." Falso: desde −3 la pelota salió rodando del valle profundo y terminó en 27. (2) "El momentum saca un punto de una cresta exacta." Falso: la pendiente es 0 y v es 0, así que z₂ nunca se mueve. (3) "Una γ más grande siempre es más rápida." Falso: en el tazón alargado γ = 0.5 tomó 51 pasos, y γ = 0.9 unos 90.

<sub>Mira esta parte (en inglés): [17:09 Pon a prueba lo aprendido 2: ¿verdadero o falso?](https://youtu.be/NdmZ15SWEsU?t=1029) · [17:33 Pon a prueba lo aprendido 2: las tres son falsas](https://youtu.be/NdmZ15SWEsU?t=1053)</sub>

## Términos clave

| Término | Significado |
|---|---|
| Pérdida | Qué tan mal está el modelo. Imagínala como tu altura en un paisaje |
| Pendiente | Hacia dónde es cuesta arriba, y qué tan empinada (episodio 5) |
| η (eta) | La tasa de aprendizaje: qué tan grande es el paso que damos (episodio 9) |
| z | La posición: la perilla que estamos girando |
| El caminante | El descenso de gradiente simple: se detiene, siente la pendiente, da un paso y se olvida |
| La pelota | El caminante con memoria: lleva su velocidad de un paso al siguiente |
| El empujón | η × pendiente, el paso completo del caminante |
| v, velocidad | Rapidez con dirección: el paso que la pelota de verdad da. Empieza en 0 |
| γ (gamma) | Un número entre cero y uno que dice cuánta velocidad conservamos |
| Momentum | El nombre de la regla de la pelota: v ← γ·v + η × pendiente, y luego z ← z − v |
| Velocidad máxima | Donde v se estabiliza con un empujón constante: el empujón ÷ (1 − γ) |
| Factor | El número por el que cada paso multiplica tu distancia al fondo (episodio 9) |
| SGD | Descenso de gradiente estocástico: el descenso con minilotes del episodio 10 |
| Amortigua las oscilaciones (*dampens oscillations*) | Calma el vaivén |
| Parámetro | La palabra formal para una perilla |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, en el mismo orden y con los mismos nombres (el caminante, la pelota, el empujón, γ, v). Imprime cada línea de la hoja de ejercicios con fracciones exactas, grafica cómo v se estabiliza, el valle, las dos perillas del tazón alargado, el punto silla y los dos valles, y comprueba cada valor con un `assert`. Donde el video se detiene, el notebook dice **Predice primero**. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | La regla, y γ = 0 comprobada contra el caminante paso por paso; el tramo plano a mano; dónde se estabiliza v (gráfica); la velocidad máxima y los 1,009 pasos; el valle con el caminante y luego con la pelota; el error fácil con γ = 0.9 (gráfica) | 1, 1.9, 2.71 · 10× · 1,009 contra 10,000 · 1/2, 0, −1/4 · 7 contra 13 · 0.5, −0.2, −0.73, −0.842 |
| Pon a prueba lo aprendido 1 | Un tramo plano nuevo: pendiente 0.002, η = 0.1, γ = 0.5 | 0.0002 · 0.0002, 0.0003, 0.00035 · 0.0004 |
| 2 | El tazón alargado: el mejor caso del caminante; la perilla empinada a mano, con el paso tres para ti; el rebote del caminante con la misma η; la perilla suave; la cuenta, con las dos notas honestas (gráfica) | 0.961 · 116 · 1, −1, 0, 0.5, −0.25, −0.125, 0.1875 · 0.96, 0.9016 · 51 · unos 90 |
| 3 | El punto silla: las cuentas, tres pasos a mano (gráfica) y un inicio justo en la cresta; los dos valles desde z = 2 y desde z = −3 (gráfica) | 11 contra 18 · 0.0015, 0.0027, 0.00513 · nunca · 1.04, 0.2568, −0.318 · −1.56, −0.619, −0.032, 0.43 |
| Pon a prueba lo aprendido 2 | Tres afirmaciones, cada una probada en código | las tres son falsas |
| Resumen | Lo que el momentum no puede hacer, el marcador y la pista hacia Adam | 10× · 51 contra 116 · 11 contra 18 |
| Inténtalo | Los tres ejercicios de "inténtalo esta semana" como celdas abiertas que esperan tu predicción. Las respuestas están hasta el final, detrás de una celda marcada **Respuestas** | tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 12 - El momentum, a mano/notebook.ipynb"
# PASS  es/Episodio 12 - El momentum, a mano/notebook.ipynb
```

## Inténtalo

Un lápiz y un cuarto de hora.

1. En el notebook, corre el tramo plano con γ = 0.5, luego 0.9 y luego 0.99, y predice primero cada velocidad máxima (`my_gammas`, `my_top_speeds`).
2. En el tazón alargado, prueba γ = 0.7 y cuenta los pasos (`my_gamma`, `my_bowl_steps`).
3. A mano, da los primeros tres pasos de la pelota en el valle z² con γ = 0.9, y compáralos con los del video (`my_z`).

Las respuestas están al final del notebook, detrás de la celda marcada **Respuestas**.

El error que debes evitar: subir γ porque más suena a más rápido.

## Pon a prueba lo aprendido

1. Escribe la regla del momentum en dos líneas. ¿En qué se convierte cuando γ = 0?
2. En el tramo plano (pendiente 0.001, η = 0.1, γ = 0.9), ¿cuál es el empujón y cuáles son los primeros tres valores de v?
3. ¿Por qué v se estabiliza en lugar de crecer para siempre, y dónde se estabiliza? ¿Cuál es la velocidad máxima con γ = 0.5?
4. Una distancia de 1 le toma 10,000 pasos al caminante. ¿Cuántos le toma a la pelota, y por qué no son exactamente 1,000?
5. En el valle z² con η = 0.25, el caminante nunca cruza el fondo. ¿Por qué lo cruza la pelota (γ = 0.5), y qué tan lejos pasa?
6. "Más momentum siempre es mejor." ¿Qué pasa en ese mismo valle con γ = 0.9?
7. En el tazón alargado con γ = 0.5 y η = 0.02, ¿por qué se achican los vaivenes de la perilla empinada mientras que la velocidad de la perilla suave crece?
8. La pelota necesita 51 pasos en el tazón alargado, y el mejor caso del caminante es 116. ¿Cuáles son las dos notas honestas sobre esa comparación?
9. En el punto silla la pelota necesita 11 pasos donde el caminante necesitó 18. ¿Por qué el momentum no ayuda si empiezas justo en la cresta?
10. En los dos valles, la pelota que sale de z = 2 termina con pérdida 0, y la que sale de z = −3 termina con pérdida 27. ¿Qué dice eso del momentum como solución para un valle poco profundo?

<details><summary>Respuestas</summary>

1. v ← γ·v + η × pendiente, y luego z ← z − v, con v empezando en 0. Conserva parte del paso anterior, suma el empujón y muévete v. Con γ = 0, v es solo el empujón, así que la regla es la del episodio 6: z nueva = z vieja − η × pendiente. El caminante es una pelota con γ = 0.
2. El empujón es 0.1 × 0.001 = 0.0001, una diezmilésima. Contando en diezmilésimas: 0.9 × 0 + 1 = 1; 0.9 × 1 + 1 = 1.9; 0.9 × 1.9 = 1.71, y 1.71 + 1 = 2.71. En decimales: 0.0001, 0.00019, 0.000271.
3. En cada paso se pierde una décima parte de v y se suma el empujón. Mientras v es chica, gana más de lo que pierde; deja de crecer cuando una décima de v es igual al empujón, en v = 10 (comprobación: 0.9 × 10 + 1 = 10). Esa es la velocidad máxima, el empujón ÷ (1 − γ): diez veces el paso del caminante. Con γ = 0.5 la velocidad máxima es 2 × el paso del caminante.
4. 1,009. A velocidad máxima, una milésima por paso, una distancia de 1 toma 1,000 pasos; los otros 9 compensan el arranque lento, mientras v todavía va agarrando velocidad.
5. La pelota llega al fondo en el paso 2 con v = 1/2. En el fondo la pendiente es cero, así que el empujón es cero, pero la pelota conserva la mitad de v: v = 1/4, y llega rodando hasta −1/4. Ahí el 1/8 conservado y el empujón de −1/8 se cancelan, v es 0 y la pelota regresa. Los vaivenes son 1, 1/4, 1/16.
6. z va 0.5, −0.2, −0.73, −0.842: desde un inicio en 1, cuatro pasos después está casi igual de lejos, del otro lado. El tramo plano pedía mucha memoria; este valle pedía muy poca. La γ correcta depende del terreno.
7. En la perilla empinada el empujón cambia de dirección cada vez que z₂ cruza el fondo, así que la mitad conservada trabaja en su contra: z₂ va 1, −1, 0, 0.5, −0.25, −0.125, 0.1875. En la perilla suave el empujón sigue apuntando hacia el mismo lado, así que la mitad conservada se suma y la velocidad crece, como en el tramo plano: v va 0.04, 0.0584, 0.0653, 0.0661.
8. Primera, la comparación es con el mejor caso del caminante (η = 1/51), porque con η = 0.02 el caminante nunca se asienta: su factor en la perilla empinada es −1, y rebota +1, −1 para siempre. Segunda, γ = 0.9, la elección común, le va peor que 0.5 en este tazón: unos 90 pasos.
9. En la cresta exacta la pendiente es 0, así que el empujón es 0. v empieza en 0, y 0.9 × 0 = 0. Pendiente cero, velocidad cero, nada que conservar: z₂ se queda en 0 para siempre. El momentum hace crecer más rápido un empujoncito chico; no puede hacer uno de la nada. Para eso todavía hace falta el ruido del episodio 10.
10. No es una solución. Desde z = 2 la pelota pasó sobre la cima y cayó en el valle profundo. Desde z = −3, donde el caminante termina en el valle profundo, la misma pelota lo atravesó rodando, pasó sobre la cima en el paso 4 y se asentó en el poco profundo. El momentum no sabe cuál valle es mejor: que te lleve por encima de una cima solo a veces te deja en el valle correcto.

</details>

## Errores comunes

Los tres tropiezos que más detecta el playground, cada uno con la idea correcta.

1. **"Un tamaño de paso malo se dispara."** Un factor de exactamente −1 conserva el mismo tamaño. Con η = 0.02 la perilla empinada cambia de signo y nunca crece, así que el caminante rebota para siempre en lugar de dispararse. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#stretched-bowl&m=3)
2. **"Más memoria siempre es mejor."** Más memoria ayudó en el tramo plano. Pero en el tazón alargado la mejor celda con γ por encima de 0.8 necesita 42 pasos, el doble del mejor resultado general de 20. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#momentum-map&m=1)
3. **"En la cresta, el momentum es mucho más rápido que el caminante simple."** La velocidad se construye con empujones, y en la cresta todos los empujones son 0. Con un empujoncito inicial de exactamente 0, no hay vaivén que la pelota pueda hacer crecer. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/12/playground.html#saddle&m=3)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- Gabriel Goh, ["Why Momentum Really Works"](https://distill.pub/2017/momentum/), *Distill* (2017): figuras interactivas de una pelota que rueda por un valle. Empieza por las figuras; las secciones del final son más difíciles.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), [capítulo 8](https://www.deeplearningbook.org/contents/optimization.html), §8.3.2 (momentum).
- Ruder, ["An overview of gradient descent optimization algorithms"](https://arxiv.org/abs/1609.04747), arXiv:1609.04747 (2016), §4.1 (momentum) y §4.6 (Adam).

**Los artículos**

- Polyak, "Some methods of speeding up the convergence of iteration methods", *USSR Computational Mathematics and Mathematical Physics* 4 (1964), [doi:10.1016/0041-5553(64)90137-5](https://doi.org/10.1016/0041-5553(64)90137-5): el método de la bola pesada (*heavy ball*).
- Kingma y Ba, ["Adam: A Method for Stochastic Optimization"](https://arxiv.org/abs/1412.6980), arXiv:1412.6980 (2014): el optimizador con el que se entrenan hoy la mayoría de los modelos, que se apoya en el momentum.

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 12".

## Correcciones

Ninguna por ahora.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 12: El momentum, a mano [edición en español del episodio 12, *Momentum, by Hand*]. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/NdmZ15SWEsU

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep12,
  author = {Espinoza, Mark D.},
  title  = {Episodio 12: El momentum, a mano},
  note   = {Edición en español de "Episode 12: Momentum, by Hand"},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/NdmZ15SWEsU}
}
```

</details>

---

**Anterior:** [Episodio 11, Dónde se atora el descenso de gradiente](https://youtu.be/eEh0VeqEbX4) (video en inglés) · [página del episodio](../Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/)

**Siguiente:** [Episodio 13, Generalización](https://youtu.be/PQ_nZeg30SM) (video en inglés) · [página del episodio](../Episodio%2013%20-%20Generalizaci%C3%B3n/). Por qué una pérdida de entrenamiento baja, por sí sola, prueba muy poco.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
