# Episodio 11 · Dónde se atora el descenso de gradiente

[![Ver en YouTube, en inglés](https://img.shields.io/badge/ver-YouTube%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/eEh0VeqEbX4) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/11/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20traducida-lightgrey)](transcripcion/Episodio%2011%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/DWxaOB4jf2k)

**Video en español:** próximamente. Mientras tanto, puedes ver la [versión en inglés](https://youtu.be/eEh0VeqEbX4) · [Página del episodio en inglés](../../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/)

> **Un aviso sobre el inglés.** Por ahora el video y las diapositivas de este episodio solo existen en inglés. Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground ya están en español. Los números son exactamente los mismos que en el video: el punto silla z₁² − z₂² y la curva de dos valles 3z⁴ + 4z³ − 12z² + 32 son terrenos de juguete inventados para este episodio, no la pérdida de ningún modelo real. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 21:52 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · **Matemáticas:** pendiente cero no siempre es el fondo, los factores 1 − 2η y 1 + 2η en un punto silla, dónde es cero una pendiente factorizada, mínimo local y global · **Código:** NumPy y matplotlib, corre en cualquier lado

Una curva de pérdida empieza en más o menos 1, baja rápido, y en el paso 4 ya está a menos de una centésima de cero. Luego se queda ahí, plana, hasta el paso 11. ¿Ya terminó el entrenamiento? No: unos pasos después la curva se dobla, y en el paso 18 ya cayó atravesando el piso. Nunca estuvo en el fondo. Estaba en equilibrio casi exacto sobre una cresta, y durante ocho pasos completos la curva de pérdida no pudo notar la diferencia. Ese es el primer acertijo de este episodio. El segundo: dos excursionistas salen de lugares cercanos, uno de cada lado de una pequeña cima, con la misma regla y el mismo tamaño de paso. Uno termina con una pérdida de 0. El otro termina con una pérdida de 27, y se queda ahí para siempre. Ninguno cometió un error. Este episodio resuelve los dos acertijos a mano, en tres partes: el punto silla y el tramo plano, dos lugares que parecen terminados y no lo están; dos valles, y por qué el punto de partida decide dónde acabas; y qué hace el ruido al respecto, con un mito.

> **Cómo enseña este episodio.** Este está hecho para un lápiz. Once veces, el video hace una pregunta, muestra en pantalla todo lo que necesitas y se detiene unos segundos para que predigas la respuesta antes de que se revele. Dos comprobaciones más largas, una después de cada una de las dos primeras partes, te piden pausar y resolver un problema completo. El notebook marca los mismos momentos con **Predice primero**.

> **El momentum se movió.** El episodio 10 prometió el momentum también para este episodio. Resuelto a mano necesitaba espacio, así que tiene el siguiente episodio para él solo: [Episodio 12, El momentum, a mano](../Episodio%2012%20-%20El%20momentum%2C%20a%20mano/).

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, unos 20 minutos) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 11](https://kinvecta.github.io/how-llms-work/es/11/playground.html): cuatro escenas, *El punto silla*, *Dos valles*, *El tramo plano* y *¿Qué valle?*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/11/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 11: El punto silla · Dos valles · El tramo plano · ¿Qué valle?"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) (el factor por el que se multiplica en cada paso) y, para la tercera parte, el [episodio 10](../Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/) (el ruido de los minilotes; minilote, en inglés, mini-batch). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Los tiempos son los del video en inglés. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/11/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video en inglés (43 capítulos)</summary>

- [0:00](https://youtu.be/eEh0VeqEbX4?t=0) ¿Ya terminó este entrenamiento? · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#saddle&m=1)
- [0:38](https://youtu.be/eEh0VeqEbX4?t=38) Estaba en equilibrio sobre una cresta
- [1:03](https://youtu.be/eEh0VeqEbX4?t=63) Un segundo acertijo: dos excursionistas
- [1:26](https://youtu.be/eEh0VeqEbX4?t=86) Episodio 11: dónde se atora el descenso de gradiente
- [2:04](https://youtu.be/eEh0VeqEbX4?t=124) Tres palabras: pérdida, pendiente, eta
- [2:46](https://youtu.be/eEh0VeqEbX4?t=166) Primera parte: el punto silla
- [3:24](https://youtu.be/eEh0VeqEbX4?t=204) Las pendientes, una por perilla
- [4:05](https://youtu.be/eEh0VeqEbX4?t=245) Una se encoge, otra crece
- [4:32](https://youtu.be/eEh0VeqEbX4?t=272) Un paso, a mano
- [5:16](https://youtu.be/eEh0VeqEbX4?t=316) Tu turno: el paso dos
- [5:34](https://youtu.be/eEh0VeqEbX4?t=334) Paso dos: dónde caemos
- [5:57](https://youtu.be/eEh0VeqEbX4?t=357) Adivina: ¿cuántos pasos?
- [6:19](https://youtu.be/eEh0VeqEbX4?t=379) Por qué son 18 pasos · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#saddle&m=2)
- [6:41](https://youtu.be/eEh0VeqEbX4?t=401) La columna de la pérdida, y una advertencia
- [7:13](https://youtu.be/eEh0VeqEbX4?t=433) Empezar justo sobre la cresta · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#saddle&m=5)
- [7:29](https://youtu.be/eEh0VeqEbX4?t=449) Nunca: pendiente cero no es un valle
- [8:03](https://youtu.be/eEh0VeqEbX4?t=483) El error fácil: plano no es terminado · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#flat-stretch&m=6)
- [8:34](https://youtu.be/eEh0VeqEbX4?t=514) El tramo plano: tu turno · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#flat-stretch&m=1)
- [8:54](https://youtu.be/eEh0VeqEbX4?t=534) 10,000 pasos · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#flat-stretch&m=2)
- [9:28](https://youtu.be/eEh0VeqEbX4?t=568) Pon a prueba lo aprendido 1
- [9:58](https://youtu.be/eEh0VeqEbX4?t=598) Pon a prueba lo aprendido 1: la respuesta
- [10:42](https://youtu.be/eEh0VeqEbX4?t=642) Segunda parte: dos valles
- [11:16](https://youtu.be/eEh0VeqEbX4?t=676) La pendiente, pieza por pieza
- [11:58](https://youtu.be/eEh0VeqEbX4?t=718) ¿Dónde es cero la pendiente?
- [12:18](https://youtu.be/eEh0VeqEbX4?t=738) Tres lugares planos
- [12:47](https://youtu.be/eEh0VeqEbX4?t=767) Sus alturas, a mano
- [13:32](https://youtu.be/eEh0VeqEbX4?t=812) Valle profundo, cima, valle poco profundo
- [13:50](https://youtu.be/eEh0VeqEbX4?t=830) Predice: ¿qué valle? · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#two-valleys&m=1)
- [14:08](https://youtu.be/eEh0VeqEbX4?t=848) La caminata desde 0.5
- [14:51](https://youtu.be/eEh0VeqEbX4?t=891) Tu turno: el otro lado · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#two-valleys&m=2)
- [15:11](https://youtu.be/eEh0VeqEbX4?t=911) La caminata desde -0.5
- [15:47](https://youtu.be/eEh0VeqEbX4?t=947) Mínimo global y mínimo local · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#basins&m=1)
- [16:19](https://youtu.be/eEh0VeqEbX4?t=979) Pon a prueba lo aprendido 2 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#two-valleys&m=3)
- [16:46](https://youtu.be/eEh0VeqEbX4?t=1006) Pon a prueba lo aprendido 2: la respuesta
- [17:25](https://youtu.be/eEh0VeqEbX4?t=1045) Tercera parte: lo que hace el ruido
- [17:58](https://youtu.be/eEh0VeqEbX4?t=1078) El ruido: los dos lados · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#two-valleys&m=4)
- [18:32](https://youtu.be/eEh0VeqEbX4?t=1112) ¿Verdadero o falso?
- [18:46](https://youtu.be/eEh0VeqEbX4?t=1126) El mito: el argumento a favor
- [19:16](https://youtu.be/eEh0VeqEbX4?t=1156) El mito: el argumento en contra
- [20:01](https://youtu.be/eEh0VeqEbX4?t=1201) Sin memoria contra una pelota que rueda
- [20:31](https://youtu.be/eEh0VeqEbX4?t=1231) Resumen
- [21:00](https://youtu.be/eEh0VeqEbX4?t=1260) Inténtalo esta semana
- [21:29](https://youtu.be/eEh0VeqEbX4?t=1289) Siguiente: el momentum, a mano

</details>

<sub>Los tiempos siguen la lista de capítulos del video en inglés.</sub>

## Lo que vas a aprender

- Por qué pendiente cero no quiere decir que estás en el fondo
- Qué es un punto silla, por qué una perilla se encoge mientras la otra crece, y por qué una curva de pérdida plana te puede engañar
- Por qué ninguna tasa de aprendizaje es lo bastante chica para mantenerte sobre una cresta: el factor es 1 + 2η, mayor que 1 para cualquier η por encima de cero
- Cómo predecir cuándo llega el escape: 1.5 multiplicado seis veces es más o menos 11, así que z₂ gana un cero cada seis pasos
- Por qué un tramo plano avanza a paso de tortuga, y por qué reducir η a la mitad ahí duplica la espera
- Cómo encontrar dónde es plana una curva a partir de su pendiente factorizada, y distinguir los valles de una cima por sus alturas
- Qué quieren decir mínimo local y mínimo global, y por qué el punto de partida decide a cuál llegas
- En qué ayuda el ruido de los minilotes (un empujoncito que te saca de una cresta) y en qué no (el tramo plano, el valle profundo)

## Ideas clave

> **En palabras sencillas.** Imagina a una persona que va de excursión en la niebla y solo siente el suelo bajo sus pies, y que se detiene o va más lento donde el suelo se siente plano. Plano puede ser el fondo de un valle, pero también puede ser el centro de una papa frita, un camino largo y suave, o un valle que no es el más profundo. La pendiente sola no distingue entre estos casos, así que el lugar donde empieza decide con cuál se encuentra.

<!--fig new:ep11-saddle-cuts | Corta el punto silla z₁² − z₂² a lo largo de cada perilla (η = 0.25, la corrida desde (1, 0.001)). Arriba: a lo largo de z₁ es un valle, y cada paso multiplica z₁ por ½: 1, 0.5, 0.25 en los pasos 0, 1, 2. Abajo: a lo largo de z₂ es una colina, y cada paso multiplica z₂ por 1.5: 0.657, 0.985, 1.48 en los pasos 16, 17, 18. El centro es plano en los dos cortes: el fondo de uno y la cima del otro.-->

- El descenso de gradiente se detiene donde la pendiente es cero, y ese no siempre es el fondo. Este episodio muestra tres lugares que parecen terminados y no lo están: un punto silla, un tramo plano y un valle que no es el más profundo.
- El punto silla es la pérdida z₁² − z₂². z₁² es un valle, como el del episodio 9; −z₂² es ese valle puesto de cabeza, una colina. Las pendientes son 2z₁ y −2z₂. Justo en el centro el suelo es plano en todas las direcciones. La línea donde z₂ = 0 es la cresta.
- Con η = 0.25, cada paso reduce z₁ a la mitad y multiplica z₂ por 1.5. Dos factores: ½ y 1.5. En el episodio 9, un factor mayor que 1 quería decir que el paso era demasiado grande, y una η más chica lo arreglaba. Aquí no: este factor es 1 + 2η, mayor que 1 para cualquier η por encima de cero. En una colina, ningún tamaño de paso es lo bastante chico; una η más chica solo hace más lento el escape.
- Empieza a una milésima de la cresta, en (1, 0.001). La pérdida baja desde 1 y se queda a menos de 0.01 de cero del paso 4 al paso 11, mientras z₂ crece en silencio. z₂ pasa de 1 en el paso 18, y la pérdida es más o menos −2.2. Por qué 18: 1.5 multiplicado seis veces es más o menos 11, así que cada seis pasos z₂ gana un cero, y 0.001 necesita tres ceros.
- Empieza justo sobre la cresta, z₂ = 0, y nunca se va: 1.5 × 0 = 0. El punto se desliza hacia el centro, donde las dos pendientes son cero. La pendiente es cero, pero esto no es un valle. Un empujoncito más chico solo retrasa las cosas: desde una millonésima, la cuenta exacta es 35 pasos. Cualquier empujoncito te saca; solo un equilibrio perfecto se queda.
- Un error fácil: ver que una curva de pérdida se pone plana y decidir que el entrenamiento terminó. Una curva plana dice que los pasos dejaron de ayudar. No dice por qué. Mientras la pérdida estaba plana, z₂ nunca dejó de crecer. Antes de decir que terminó, revisa si las perillas todavía se mueven.
- En un tramo plano, con pendiente 0.001 en todas partes y η = 0.1, un paso avanza 0.0001, así que una distancia de 1 toma 10,000 pasos. Aquí nada crece; cada paso es igual de diminuto. Reduce η a la mitad, y 10,000 pasos se vuelven 20,000: el mito del episodio 9, "una tasa de aprendizaje más chica siempre es más segura", con un número.
- La curva de dos valles es 3z⁴ + 4z³ − 12z² + 32. Su pendiente se factoriza en 12z (z − 1)(z + 2), que es cero en cuanto cualquiera de sus piezas es cero: en z = −2, 0 y 1. Sus alturas son 0, 32 y 27: un valle profundo, una cima y un valle poco profundo.
- Con η = 0.01, un inicio en z = 0.5 pasa a 0.575 y se asienta en z = 1, pérdida 27. Un inicio en z = −0.5 pasa a −0.635 y se asienta en z = −2, pérdida 0. Los dos inicios están a una distancia de 1. Nada en la regla sabe que el otro valle existe: cada paso solo pregunta hacia dónde es cuesta abajo, justo aquí.
- El punto más bajo de todos es el mínimo global. Un valle que solo es el más bajo de su propio vecindario es un mínimo local. 3Blue1Brown: "no guarantee that the local minimum you land in will be the smallest possible value for the cost function" (es decir, no hay garantía de que el mínimo local en el que caes sea el valor más pequeño posible de la función de costo).
- El ruido de los minilotes (episodio 10) es un empujoncito, no una cura. En la cresta de juguete, el temblor es el empujoncito, pero salir de un punto silla de verdad todavía puede ser lento. La revisión de Ruder da los dos lados: el ruido "enables it to jump to new and potentially better local minima" (es decir, le permite saltar a mínimos locales nuevos y quizá mejores), y el mismo ruido "complicates convergence to the exact minimum" (es decir, complica la convergencia al mínimo exacto). No hace nada por el tramo plano, y no promete el valle profundo.
- El mito: "el descenso de gradiente siempre llega a la mejor respuesta". Falso, pero hay un argumento real a favor. Ruder: el descenso de gradiente por lotes está "guaranteed to converge to the global minimum for convex error surfaces" (es decir, garantizado a converger al mínimo global en superficies de error convexas). Converger quiere decir asentarse; convexa quiere decir un solo tazón, sin otras hondonadas. El argumento en contra es este episodio.
- ¿Qué tan grave es para los modelos reales? Ruder reporta que Dauphin y colegas sostienen que la dificultad viene "not from local minima but from saddle points" (es decir, no de los mínimos locales sino de los puntos silla). Goodfellow, Bengio y Courville (2016) parten de la preocupación, que los mínimos locales "can be problematic if they have high cost in comparison to the global minimum" (es decir, pueden ser un problema si tienen un costo alto en comparación con el mínimo global), y luego ofrecen algo de consuelo: los expertos, escribieron, "now suspect" (es decir, ahora sospechan) que en redes lo bastante grandes "most local minima have a low cost function value" (es decir, la mayoría de los mínimos locales tienen un valor bajo de la función de costo). Sospechar no es una demostración.

## Resuelto a mano

**El punto silla.** Pérdida z₁² − z₂², pendientes 2z₁ y −2z₂, η = 0.25, inicio (1, 0.001).

<sub>Mira esta parte (en inglés): [2:46 Primera parte: el punto silla](https://youtu.be/eEh0VeqEbX4?t=166) · [3:24 Las pendientes, una por perilla](https://youtu.be/eEh0VeqEbX4?t=204)</sub>

> **En palabras sencillas.** Un punto silla es una papa frita: se curva hacia arriba en una dirección y hacia abajo en la otra. Párate en el centro y el suelo es plano, pero una perilla siente un valle que la jala hacia adentro mientras la otra siente una cima que la empuja hacia afuera. Así que cada paso encoge una perilla por una parte fija y hace crecer la otra por una parte fija.

**Paso 1.**

<sub>Mira esta parte (en inglés): [4:32 Un paso, a mano](https://youtu.be/eEh0VeqEbX4?t=272)</sub>

| Perilla | Pendiente | Una cuarta parte | Valor nuevo |
|:--:|:--:|:--:|:--:|
| z₁ | 2 × 1 = 2 | 0.5 | 1 − 0.5 = **0.5** |
| z₂ | −2 × 0.001 = −0.002 | −0.0005 | 0.001 − (−0.0005) = **0.0015** |

La pérdida nueva es 0.5² = 0.25 (z₂ es demasiado chica para importar): de 1, baja a un cuarto. Paso 2: z₁ = 0.25, z₂ = 0.00225, pérdida 0.25² = 1/16 ≈ 0.06.

**Qué observar:** la misma regla dio resultados opuestos. z₁ perdió la mitad de sí misma y z₂ ganó la mitad de sí misma. La diferencia es el signo de enfrente: la pendiente 2z₁ apunta hacia el mismo lado que z₁, así que el paso le quita algo a z₁, mientras que −2z₂ apunta en contra de z₂, así que el paso le suma.

<details class="deeper"><summary>Para profundizar: de dónde salen 1 − 2η y 1 + 2η</summary>

**De dónde salen los dos factores.** Cerca de un punto plano m, una pérdida suave se parece a f(m) + ½(z − m)ᵀC(z − m), donde C es la matriz de las segundas derivadas parciales, la curvatura (se escribe C, como en el [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/), porque en esta serie H es la entropía). A lo largo de cada dirección que C solo estira, por una cantidad c, un paso multiplica la distancia a m por 1 − ηc. Aquí c = +2 a lo largo de z₁ y −2 a lo largo de z₂, lo que da 1 − 2η y 1 + 2η; el valle κz² del [episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) tiene c = 2κ, de donde sale su factor 1 − 2ηκ. Cualquier c < 0 da un factor mayor que 1 para toda η > 0. Esto es exacto para una pérdida puramente cuadrática, como este punto silla o el valle del episodio 9; para cualquier otra pérdida, incluida la curva de dos valles de más abajo, solo vale cerca de m.

</details>

**La corrida completa.** z₁ se reduce a la mitad y z₂ se multiplica por 1.5, en cada paso.

<sub>Mira esta parte (en inglés): [6:41 La columna de la pérdida, y una advertencia](https://youtu.be/eEh0VeqEbX4?t=401)</sub>

> **En palabras sencillas.** Ahora repite el paso y anota cada fila. Una perilla sigue encogiéndose y la otra sigue creciendo, cada una por una parte fija en cada paso. La columna de la pérdida las combina, z₁² menos z₂², así que solo muestra el neto de las dos.

| Paso | z₁ | z₂ | Pérdida |
|:--:|:--:|:--:|:--:|
| 0 | 1 | 0.001 | 1.000 |
| 1 | 0.5 | 0.0015 | 0.250 |
| 2 | 0.25 | 0.00225 | 0.062 |
| 3 | 0.125 | 0.0034 | 0.016 |
| 4 | 0.0625 | 0.0051 | 0.004 |
| 6 | 0.016 | 0.011 | 0.000 |
| 8 | 0.004 | 0.026 | −0.001 |
| 11 | 0.000 | 0.086 | −0.007 |
| 12 | 0.000 | 0.130 | −0.017 |
| 16 | 0.000 | 0.657 | −0.431 |
| 17 | 0.000 | 0.985 | −0.971 |
| 18 | 0.000 | **1.48** | **−2.18** |

Del paso 4 al paso 11 la pérdida está a menos de 0.01 de cero: ocho pasos que parecen terminados. Una advertencia: una pérdida de verdad no puede bajar de cero (los errores al cuadrado y la sorpresa nunca lo hacen). Este terreno de juguete no tiene piso, así que lee el número como una altura y detén aquí la tabla.

**Qué observar:** lee las columnas una por una. z₁ cae a la mitad en cada paso y z₂ crece en la mitad en cada paso, incluso en las filas que la tabla se salta. La pérdida, z₁² − z₂², es una pieza que baja menos una pieza que sube.

<!--fig new:ep11-looks-finished | La misma corrida, dos vistas de los mismos pasos. Arriba: la pérdida se queda a menos de 0.01 de cero del paso 4 al paso 11 (zona sombreada), y luego cae a −2.18 en el paso 18. Abajo, en escala log, donde cada línea de la cuadrícula vale 100 veces la de abajo: z₁ se reduce a la mitad en cada paso, y z₂ se multiplica por 1.5 en cada paso, 17 veces más grande entre el paso 4 y el paso 11.-->

**Por qué 18.** 1.5 × 1.5 × 1.5 × 1.5 × 1.5 × 1.5 ≈ 11, digamos 10: cada 6 pasos, z₂ gana un cero. 0.001 → 0.01 → 0.1 → 1 son tres ceros, y 3 × 6 = 18.

<sub>Mira esta parte (en inglés): [6:19 Por qué son 18 pasos](https://youtu.be/eEh0VeqEbX4?t=379)</sub>

**El inicio decide la espera.**

<sub>Mira esta parte (en inglés): [7:13 Empezar justo sobre la cresta](https://youtu.be/eEh0VeqEbX4?t=433)</sub>

| z₂ de inicio | Ceros que hay que ganar | Pasos hasta que z₂ pasa de 1 |
|:--:|:--:|:--:|
| 0.001 | 3 | 18 |
| 0.000001 | 6 | 35 (unos 6 × 6) |
| exactamente 0 | | nunca: 1.5 × 0 = 0 |

**Qué observar:** el doble de ceros por ganar (3, luego 6) toma casi el doble de pasos (18, luego 35). La última fila es otra clase de respuesta: no un número más grande, sino ningún número.

<details class="deeper"><summary>Para profundizar: de dónde sale el empujoncito</summary>

**De dónde sale el empujoncito.** En una corrida real nadie pone z₂ en 0.001. El ruido de los minilotes puede hacerlo ([episodio 10](../Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/)): la pendiente del lote casi siempre se desvía un poco, en una dirección al azar, y su promedio es la pendiente verdadera. Un empujón así saca a z₂ de cero, y el factor 1 + 2η hace el resto. En el sustituto con semilla del notebook (un error aleatorio de más o menos una millonésima en la pendiente de z₂), las 200 corridas desde exactamente z₂ = 0 se salieron de la cresta (z₂ pasó de 1 en tamaño) después de 35 a 51 pasos, más o menos la mitad hacia cada lado. Ruder (§3) señala que los puntos silla suelen estar rodeados por una meseta donde el gradiente es casi cero en todas las direcciones, lo que hace difícil que el descenso de gradiente estocástico salga de ellos.

</details>

**El tramo plano.** Pendiente 0.001 en todas partes, η = 0.1: un paso = 0.1 × 0.001 = 0.0001, así que una distancia de 1 toma **10,000** pasos. Con η = 0.05: **20,000**.

<sub>Mira esta parte (en inglés): [8:34 El tramo plano: tu turno](https://youtu.be/eEh0VeqEbX4?t=514) · [8:54 10,000 pasos](https://youtu.be/eEh0VeqEbX4?t=534)</sub>

<details class="deeper"><summary>Para profundizar: cuándo vale la cuenta</summary>

**Cuándo vale la cuenta.** Distancia ÷ un paso solo funciona mientras la pendiente se mantenga igual todo el camino. Las mesetas de verdad rara vez son tan parejas: la pendiente puede crecer o encogerse a lo largo del camino, y la cuenta no dice nada de lo que hay al otro extremo. El ruido tampoco la acorta: en el notebook, 10,000 pasos con ruido todavía cubren una distancia de más o menos 1. El [episodio 12](../Episodio%2012%20-%20El%20momentum%2C%20a%20mano/) pregunta qué hace una pelota que rueda en este mismo tramo plano.

</details>

**Pon a prueba lo aprendido 1.** El mismo punto silla, η = 0.5, inicio (1, 0.01). Para z₁, quita η × 2z₁: 0.5 × 2 = 1, así que se va todo y el factor es 0. Para z₂, se suma todo y el factor es 2. z₁ cae en 0 en un solo paso. z₂ se duplica: 0.01, 0.02, 0.04, 0.08 después de tres pasos. Con η = 0.25, los mismos tres pasos llegan solo a más o menos 0.03. Aquí el paso más grande salió del punto silla más rápido. Pero no te pases: con η = 1, el valle del episodio 9 rebota para siempre.

<sub>Mira esta parte (en inglés): [9:28 Pon a prueba lo aprendido 1](https://youtu.be/eEh0VeqEbX4?t=568) · [9:58 Pon a prueba lo aprendido 1: la respuesta](https://youtu.be/eEh0VeqEbX4?t=598)</sub>

**Dos valles: la pendiente, pieza por pieza.** La pérdida es 3z⁴ + 4z³ − 12z² + 32. El patrón del episodio 5: baja la potencia al frente y réstale uno a la potencia.

<sub>Mira esta parte (en inglés): [11:16 La pendiente, pieza por pieza](https://youtu.be/eEh0VeqEbX4?t=676) · [11:58 ¿Dónde es cero la pendiente?](https://youtu.be/eEh0VeqEbX4?t=718)</sub>

> **En palabras sencillas.** Ahora el terreno tiene una cima entre dos valles, con una sola perilla para caminar. Para encontrar dónde el suelo es plano, escribimos la pendiente como un producto de piezas, lo que hace fácil leer los ceros.

| Pieza | Su pendiente |
|:--:|:--:|
| 3z⁴ | 3 × 4z³ = 12z³ |
| 4z³ | 4 × 3z² = 12z² |
| −12z² | −12 × 2z = −24z |
| 32 | 0 |

12z³ + 12z² − 24z = 12z (z² + z − 2) = **12z (z − 1)(z + 2)**. Es cero cuando z = 0, cuando z = 1 o cuando z = −2.

**Qué observar:** cada pendiente tiene una potencia menos que su pieza (z⁴ da z³, z³ da z², z² da z), y el 32 no tiene pendiente: una constante nunca cambia, por mucho que z se mueva.

<details class="deeper"><summary>Para profundizar: ¿cuántos lugares planos hay?</summary>

**¿Cuántos lugares planos hay?** Una pérdida que es un polinomio de grado n tiene una pendiente de grado n − 1, que puede ser cero en a lo más n − 1 lugares. Esta pérdida tiene grado 4, así que a lo más tres, y los tiene los tres. El +32 solo levanta la curva para que su punto más bajo sea 0, como una pérdida de verdad; no mueve ningún lugar plano. Un modelo real tiene millones de perillas y ninguna fórmula que factorizar, así que esta curva de una sola perilla solo muestra la idea.

</details>

**Sus alturas.**

<sub>Mira esta parte (en inglés): [12:47 Sus alturas, a mano](https://youtu.be/eEh0VeqEbX4?t=767) · [13:32 Valle profundo, cima, valle poco profundo](https://youtu.be/eEh0VeqEbX4?t=812)</sub>

| z | Cálculos | Pérdida | Qué es |
|:--:|---|:--:|---|
| −2 | 3 × 16 = 48; 4 × (−8) = −32; 12 × 4 = 48 (se resta); 48 − 32 = 16; 16 − 48 = −32; −32 + 32 | **0** | valle profundo (mínimo global) |
| 0 | todos los términos con z desaparecen | **32** | cima |
| 1 | 3 + 4 = 7; 7 − 12 = −5; −5 + 32 | **27** | valle poco profundo (mínimo local) |

**Qué observar:** en z = 0 todos los términos con z desaparecen, así que la altura es solo la constante, 32. En z = −2 cuatro términos grandes, 48, −32, −48 y +32, se cancelan exactamente a 0.

<!--fig new:ep11-two-valleys | La curva y su pendiente sobre el mismo eje z. La pendiente, 12z (z − 1)(z + 2), cruza el cero en z = −2, 0 y 1. En la curva, esos puntos son el valle profundo (pérdida 0), la cima (pérdida 32) y el valle poco profundo (pérdida 27).-->

**El primer paso de cada caminata, η = 0.01.**

<sub>Mira esta parte (en inglés): [14:08 La caminata desde 0.5](https://youtu.be/eEh0VeqEbX4?t=848) · [15:11 La caminata desde -0.5](https://youtu.be/eEh0VeqEbX4?t=911)</sub>

> **En palabras sencillas.** Dos excursionistas salen a una distancia de 1, uno de cada lado de la cima. Cada uno siente la pendiente bajo sus pies y da un paso cuesta abajo, que para los dos quiere decir alejándose de la cima, hacia su propio lado.

| Inicio | 12z | × (z − 1) | × (z + 2) = pendiente | Cuesta abajo | Paso | Cae en | Se asienta en |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 0.5 | 6 | 6 × (−0.5) = −3 | −3 × 2.5 = **−7.5** | derecha | 0.075 | **0.575** | z = 1, pérdida 27 |
| −0.5 | −6 | −6 × (−1.5) = 9 | 9 × 1.5 = **13.5** | izquierda | 0.135 | **−0.635** | z = −2, pérdida 0 |

Cuesta abajo apunta lejos de 0 de los dos lados. Eso es lo que hace de 0 una cima.

**Qué observar:** las dos pendientes tienen signos opuestos, así que los dos pasos van en direcciones opuestas. Los pasos también difieren en tamaño, porque el terreno es más empinado en −0.5 que en 0.5.

<!--fig new:ep11-two-walks | Las dos caminatas en la curva, η = 0.01. Los primeros pasos, 0.075 desde 0.5 y 0.135 desde −0.5, son demasiado cortos para distinguirlos de los inicios a esta escala. Cada caminata sigue cuesta abajo, lejos de la cima, y se asienta en un valle distinto: z = 1 (pérdida 27) y z = −2 (pérdida 0).-->

**Pon a prueba lo aprendido 2.** Inicio en z = 2, η = 0.01. 12 × 2 = 24; z − 1 = 1; z + 2 = 4; 24 × 4 = 96. Una centésima de 96 es 0.96, así que el paso cae en 1.04, justo al lado del valle poco profundo, y ahí es donde se asienta: pérdida 27. Para llegar a pérdida 0: un punto de partida distinto; un paso más grande que por suerte salte la cima (suerte, no un plan); o algo que nos lleve por encima de la cima en lugar de detenernos en el primer lugar plano. Si nos lleva al valle correcto es otra pregunta.

<sub>Mira esta parte (en inglés): [16:19 Pon a prueba lo aprendido 2](https://youtu.be/eEh0VeqEbX4?t=979) · [16:46 Pon a prueba lo aprendido 2: la respuesta](https://youtu.be/eEh0VeqEbX4?t=1006)</sub>

## Términos clave

| Término | Significado |
|---|---|
| Pérdida | Qué tan mal está el modelo. Imagínala como tu altura en un terreno |
| Pendiente | Mueve una perilla un poquito: ¿qué tan rápido cambia la pérdida? Positiva quiere decir cuesta arriba en esa dirección (episodio 5) |
| Tamaño de paso, η (eta) | La tasa de aprendizaje: qué tan grande es el paso que damos (episodio 9) |
| Factor | El número por el que se multiplica en cada paso (episodio 9) |
| Punto silla | Terreno que se curva hacia arriba en una dirección y hacia abajo en otra, como una papa frita. Plano en el centro, pero no es un valle |
| Cresta | La línea a lo largo de lo alto de la colina del punto silla (z₂ = 0) |
| Tramo plano | Un tramo largo de terreno con una pendiente diminuta, donde cada paso es diminuto |
| Mínimo global | El punto más bajo de todos |
| Mínimo local | Un valle que solo es el más bajo de su propio vecindario |
| Converger | Asentarse |
| Convexa | La palabra matemática para un solo tazón, sin otras hondonadas |
| Costo | Otra palabra para pérdida (la palabra de Goodfellow, Bengio y Courville) |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de ejercicios con fracciones exactas, grafica la curva de pérdida que parece terminada, la curva de dos valles con las dos caminatas y las corridas con ruido que salen de la cresta, y comprueba cada valor con un `assert`. Donde el video se detiene, el notebook dice **Predice primero**. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | El punto silla: la curva de pérdida hasta el paso 11 (gráfica), las pendientes comprobadas contra un empujoncito numérico, los dos factores y 1 + 2η para η cada vez más chica, los pasos uno y dos a mano, por qué 18, la tabla completa y la curva completa (gráficas), y un inicio justo sobre la cresta | ½ y 1.5 · 0.5, 0.0015 · 0.25, 0.00225 · 18 · 1.5⁶ ≈ 11 · pasos 4 a 11 · −2.2 · nunca · 35 |
| 2 | El tramo plano, recorrido un paso a la vez | 0.0001 · 10,000 · 20,000 |
| 3 | Pon a prueba lo aprendido 1: el mismo punto silla con η = 0.5 | 0 y 2 · 0.08 · más o menos 0.03 |
| 4 | Dos valles: la pendiente pieza por pieza y su forma factorizada, comprobadas de forma exacta y contra un empujoncito numérico; los tres lugares planos; sus alturas a mano; la caminata desde cada lado de la cima (gráfica) | 12z (z − 1)(z + 2) · −2, 0, 1 · 0, 32, 27 · 0.5 → 0.575 · −0.5 → −0.635 · 1 y −2 |
| 5 | Pon a prueba lo aprendido 2: la caminata desde z = 2, y qué hace un paso más grande desde el mismo inicio | 96 · 1.04 · 27 |
| 6 | Ruido: un inicio justo sobre la cresta con empujoncitos al azar diminutos, 200 corridas con semilla (gráfica); el tramo plano con el mismo tipo de ruido; y el mito: un tazón contra dos valles desde 51 inicios | un empujoncito, no una cura |
| 7 | Pruébalo tú: un empujoncito más chico, inicios entre −3 y 2, y un paso desde z = −3 a mano, cada uno con su autocomprobación | tus números |
| Repaso | Las secciones que traía el notebook adelantado: la tasa de aprendizaje (episodio 9), la media contra la suma y los minilotes (episodio 10) | Episodios 9 y 10 |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 11 - Dónde se atora el descenso de gradiente/notebook.ipynb"
# PASS  es/Episodio 11 - Dónde se atora el descenso de gradiente/notebook.ipynb
```

## Inténtalo

Un lápiz y un cuarto de hora.

1. En el notebook, corre el punto silla, luego haz más chico el empujoncito inicial y mira cómo el escape llega más tarde (`my_nudge`, `my_guess_steps`).
2. Empieza la curva de dos valles desde algunos lugares entre −3 y 2, y adivina el final antes de correrla (`my_starts`, `my_guesses`).
3. A mano, da un paso desde z = −3 con η = 0.01, y fíjate dónde cae (`my_slope`, `my_landing`). La respuesta está en el notebook.

El error que debes evitar: leer una curva de pérdida plana como terminada.

## Pon a prueba lo aprendido

1. En el punto silla z₁² − z₂² con η = 0.25, ¿qué hace cada paso con z₁ y con z₂? ¿Por qué una η más chica no puede arreglar el factor de z₂?
2. Desde (1, 0.001), la pérdida se queda a menos de 0.01 de cero del paso 4 al paso 11. ¿Había terminado el entrenamiento? ¿Qué te lo habría dicho?
3. ¿Por qué z₂ pasa de 1 más o menos en el paso 18? ¿Más o menos cuántos pasos desde un inicio de una millonésima?
4. Empieza justo sobre la cresta, z₂ = 0. ¿Qué pasa, y por qué el centro del punto silla no es un valle?
5. En un tramo plano con pendiente 0.001 y η = 0.1, ¿cuántos pasos toma una distancia de 1? ¿Qué pasa si reduces η a la mitad?
6. El mismo punto silla, pero con η = 0.5 y un inicio en (1, 0.01). ¿Cuáles son los dos factores, dónde está z₁ después de un paso y cuánto vale z₂ después de tres?
7. La pendiente de la curva de dos valles es 12z (z − 1)(z + 2). ¿Dónde es cero, y cómo distingues cuáles de esos lugares son valles?
8. Con η = 0.01, ¿dónde cae un paso desde z = 0.5, y desde z = −0.5? ¿Dónde termina cada caminata?
9. Desde z = 2 con η = 0.01: ¿cuál es la pendiente, dónde cae un paso y qué tendría que cambiar para llegar a pérdida 0?
10. "El descenso de gradiente siempre llega a la mejor respuesta". ¿Verdadero o falso? ¿Cuál es el argumento a favor, y qué cambia el ruido de los minilotes?

<details><summary>Respuestas</summary>

1. z₁ se reduce a la mitad (se vuelve z₁ − ¼ × 2z₁) y z₂ se multiplica por 1.5 (al restar un cuarto de −2z₂ se le suma la mitad). El factor de z₂ es 1 + 2η, que es mayor que 1 para cualquier η por encima de cero. En una colina, ningún tamaño de paso es lo bastante chico; una η más chica solo hace más lento el escape.
2. No. Estaba en equilibrio casi exacto sobre una cresta, y en el paso 18 la pérdida había bajado a más o menos −2.2. Una curva plana dice que los pasos dejaron de ayudar, no por qué. Las perillas te lo habrían dicho: mientras la pérdida estaba plana, z₂ nunca dejó de crecer.
3. 1.5 multiplicado seis veces es más o menos 11, digamos 10, así que cada seis pasos z₂ gana un cero. Desde 0.001 necesita tres ceros: 3 × 6 = 18. Desde una millonésima necesita seis ceros, unos 6 × 6; la cuenta exacta es 35 pasos.
4. Nunca se va: 1.5 × 0 = 0, paso tras paso, mientras z₁ sigue reduciéndose a la mitad hacia el centro. En el centro las dos pendientes son cero, pero el suelo cae a lo largo de z₂, así que no es un valle. Cualquier empujoncito te saca; solo un equilibrio perfecto se queda.
5. Un paso es 0.1 × 0.001 = 0.0001, así que una distancia de 1 toma 10,000 pasos. Aquí nada crece, así que cada paso es igual de diminuto. Reduce η a la mitad y toma 20,000.
6. Para z₁: 0.5 × 2 = 1, así que se quita todo y el factor es 0. Para z₂ se suma todo: el factor es 2. z₁ vale 0 después de un paso. z₂ va 0.01, 0.02, 0.04, 0.08. (Con η = 0.25, tres pasos llegan solo a más o menos 0.03.)
7. Un producto es cero en cuanto cualquiera de sus piezas es cero, y solo entonces: 12z = 0 en z = 0, z − 1 = 0 en z = 1, z + 2 = 0 en z = −2. La pendiente es cero en los tres, así que no puede distinguirlos; sus alturas sí. La pérdida es 0 en −2 (valle profundo), 32 en 0 (cima) y 27 en 1 (valle poco profundo).
8. Desde 0.5: 12 × 0.5 = 6; 6 × (−0.5) = −3; −3 × 2.5 = −7.5. Una pendiente negativa quiere decir que cuesta abajo es hacia la derecha; el paso es 0.075, hasta 0.575, y la caminata se asienta en z = 1, pérdida 27. Desde −0.5: −6 × (−1.5) = 9; 9 × 1.5 = 13.5. Positiva, así que cuesta abajo es hacia la izquierda; el paso es 0.135, hasta −0.635, y la caminata se asienta en z = −2, pérdida 0.
9. 12 × 2 = 24; 24 × 1 × 4 = 96. Una centésima de 96 es 0.96, así que cae en 1.04 y se asienta en el valle poco profundo, pérdida 27. Para llegar a 0: un punto de partida distinto; un paso más grande que por suerte salte la cima (suerte, no un plan); o algo que nos lleve por encima de la cima, aunque si nos lleva al valle correcto es otra pregunta.
10. Falso. El argumento a favor: en un solo tazón, con un paso lo bastante chico, sí lo hace. Ruder escribe que el descenso de gradiente por lotes está "guaranteed to converge to the global minimum for convex error surfaces" (es decir, garantizado a converger al mínimo global en superficies de error convexas). El argumento en contra: una cresta y un valle poco profundo, donde se queda corto, y un tramo plano, donde avanza a paso de tortuga. El ruido te puede sacar de una cresta, y con un tamaño de paso fijo te impide asentarte exactamente; no hace nada por el tramo plano y no promete el valle profundo.

</details>

## Errores comunes

Tres tropiezos que el playground detecta más seguido, cada uno con la idea correcta.

1. **"Una η más chica mantiene al caminante a salvo sobre la cresta."** Una η más chica parece más segura. Pero el factor de z₂ es 1 + 2η, que se mantiene por encima de 1 para cualquier η por encima de 0: con η = 0.1 todavía pasa de 1 después de 38 pasos, y con η = 0.01, después de 349 pasos. Solo llega más tarde. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#saddle&m=3)
2. **"La mitad de la tasa de aprendizaje quiere decir la mitad de los pasos."** Es al revés: un paso más corto necesita más pasos. La mitad del paso quiere decir el doble de pasos. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#flat-stretch&m=3)
3. **"Justo sobre la cima, el caminante rueda hacia el valle profundo, el mejor."** Justo en z = 0 la pendiente es 0, así que el paso es 0 y nada lo jala hacia ningún lado. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/11/playground.html#two-valleys&m=5)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, [Gradient descent, how neural networks learn](https://www.3blue1brown.com/lessons/gradient-descent) (*Neural networks*, capítulo 2): no hay garantía de que el mínimo al que llegas sea el más bajo.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), [capítulo 8](https://www.deeplearningbook.org/contents/optimization.html): §8.2.2 (mínimos locales) y §8.2.3 (mesetas, puntos silla y otras regiones planas).
- Ruder, ["An overview of gradient descent optimization algorithms"](https://arxiv.org/abs/1609.04747), arXiv:1609.04747 (2016), §2.1, §2.2 y §3 (los retos).

**El artículo**

- Dauphin, Pascanu, Gulcehre, Cho, Ganguli y Bengio, ["Identifying and attacking the saddle point problem in high-dimensional non-convex optimization"](https://arxiv.org/abs/1406.2572), arXiv:1406.2572 (2014).

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 11".

## Correcciones

Ninguna por ahora.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 11: Dónde se atora el descenso de gradiente [edición en español del episodio 11, *Where Gradient Descent Gets Stuck*]. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/eEh0VeqEbX4

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep11,
  author = {Espinoza, Mark D.},
  title  = {Episodio 11: Dónde se atora el descenso de gradiente},
  note   = {Edición en español de "Episode 11: Where Gradient Descent Gets Stuck"},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/eEh0VeqEbX4}
}
```

</details>

---

**Anterior:** [Episodio 10, Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes](https://youtu.be/775cpR2pelw) (video en inglés) · [página del episodio](../Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/)

**Siguiente:** [Episodio 12, El momentum, a mano](https://youtu.be/NdmZ15SWEsU) (video en inglés) · [página del episodio](../Episodio%2012%20-%20El%20momentum%2C%20a%20mano/). Una pelota que rueda no se olvida: lleva su velocidad de un momento al siguiente. Qué hace eso en el tramo plano, el punto silla y los dos valles de este episodio, resuelto a mano.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
