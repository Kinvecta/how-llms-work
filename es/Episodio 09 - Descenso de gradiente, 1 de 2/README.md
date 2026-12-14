# Episodio 9 · Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano

[![Ver en YouTube, en inglés](https://img.shields.io/badge/ver-YouTube%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/9H0EDfR4wFo) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/09/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20traducida-lightgrey)](transcripcion/Episodio%2009%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/xgkeDlXSpdU)

**Video en español:** próximamente. Mientras tanto, puedes ver la [versión en inglés](https://youtu.be/9H0EDfR4wFo) · [Página del episodio en inglés](../../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/)

> **Un aviso sobre el inglés.** Por ahora el video y las diapositivas de este episodio solo existen en inglés. Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground ya están en español. La palabra de juguete se tradujo (*mat* = tapete), y los números son exactamente los mismos: las probabilidades de tapete son un ejemplo de juguete, no salidas de un modelo real. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 16:44 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · **Matemáticas:** θ ← θ − η ∇_θ L(θ), z ← (1 − 2ηκ) z, converge exactamente cuando 0 < η < 1/κ · **Código:** NumPy y matplotlib, corre en cualquier lado

Tres excursionistas están en la cima de la misma colina con niebla. Los tres sienten la misma pendiente y caminan en el mismo sentido. La primera da pasos diminutos y al atardecer sigue cerca de la cima. El segundo da saltos gigantes y sale lanzado del otro lado. La tercera da pasos justo del tamaño correcto, y pronto está parada en el fondo. La única diferencia es el tamaño de la zancada, y cuando un modelo de lenguaje aprende, esa zancada tiene nombre: la tasa de aprendizaje. El episodio 6 dio un paso cuesta abajo en un tazón (de altura 3 a 1.36 con un paso de 0.1, y hasta 19 con un paso de 1). El entrenamiento da miles. Este episodio, el primero de dos sobre el descenso de gradiente, repite ese paso a mano: la regla de actualización leída pieza por pieza, un valle con una sola perilla donde cada paso multiplica tu distancia al fondo por el mismo factor, 1 − 2ηκ, seis tasas de aprendizaje que se deslizan, llegan en un paso, saltan, rebotan y se disparan, y el tazón del episodio 6, donde la dirección más empinada pone el límite de velocidad y el mejor paso para repetir es 1/3, no el 0.278 del episodio 6.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, unos 20 minutos) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 9](https://kinvecta.github.io/how-llms-work/es/09/playground.html): cuatro escenas, *El valle*, *Dos perillas*, *El tazón alargado* y *Cuatro caminantes*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/09/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 9: El valle · Dos perillas · El tazón alargado · Cuatro caminantes"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 5](../Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/) (la pendiente de z²), el [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) (el gradiente y un paso cuesta abajo por un tazón) y el [episodio 7](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) (la pérdida). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Los tiempos son los del video en inglés. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/09/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video en inglés (33 capítulos)</summary>

- [0:00](https://youtu.be/9H0EDfR4wFo?t=0) Intro, y luego: tres excursionistas, una sola pendiente
- [0:44](https://youtu.be/9H0EDfR4wFo?t=44) El tamaño de la zancada lo decide todo
- [1:06](https://youtu.be/9H0EDfR4wFo?t=66) Un paso, y luego miles
- [1:32](https://youtu.be/9H0EDfR4wFo?t=92) Tres partes
- [2:05](https://youtu.be/9H0EDfR4wFo?t=125) Un recordatorio rápido: qué es un gradiente
- [2:31](https://youtu.be/9H0EDfR4wFo?t=151) La regla de actualización, una pieza a la vez
- [3:01](https://youtu.be/9H0EDfR4wFo?t=181) Otra vez y otra vez: los pasos se achican solos
- [3:24](https://youtu.be/9H0EDfR4wFo?t=204) Dos formas de fallar
- [3:52](https://youtu.be/9H0EDfR4wFo?t=232) El valle más sencillo: f(z) = κz²
- [4:23](https://youtu.be/9H0EDfR4wFo?t=263) Un paso, despacio: el factor 1 − 2ηκ
- [4:53](https://youtu.be/9H0EDfR4wFo?t=293) Qué significa el factor
- [5:21](https://youtu.be/9H0EDfR4wFo?t=321) η = 0.1 a mano: despacio · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#valley&m=1)
- [5:52](https://youtu.be/9H0EDfR4wFo?t=352) η = 0.25: a la mitad
- [6:16](https://youtu.be/9H0EDfR4wFo?t=376) η = 0.5: un paso · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#valley&m=2)
- [6:44](https://youtu.be/9H0EDfR4wFo?t=404) η = 0.75: salta y se achica
- [7:13](https://youtu.be/9H0EDfR4wFo?t=433) η = 1: rebota para siempre · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#valley&m=3)
- [7:34](https://youtu.be/9H0EDfR4wFo?t=454) η = 1.25: se dispara · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#four-walkers&m=2)
- [7:59](https://youtu.be/9H0EDfR4wFo?t=479) Toda la historia: una recta numérica para η · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#four-walkers&m=3)
- [8:29](https://youtu.be/9H0EDfR4wFo?t=509) ¿Qué tan lento es ir a la segura? Contando pasos · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#valley&m=4)
- [8:55](https://youtu.be/9H0EDfR4wFo?t=535) El tazón: dos perillas, dos inclinaciones
- [9:23](https://youtu.be/9H0EDfR4wFo?t=563) Cada perilla, su propio factor: 1.36
- [10:02](https://youtu.be/9H0EDfR4wFo?t=602) La dirección más empinada pone el límite · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#bowl&m=1)
- [10:36](https://youtu.be/9H0EDfR4wFo?t=636) Un buen paso no basta · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#bowl&m=2)
- [11:09](https://youtu.be/9H0EDfR4wFo?t=669) El mejor paso para repetir: η = 1/3 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#bowl&m=3)
- [11:54](https://youtu.be/9H0EDfR4wFo?t=714) Los tazones alargados son lentos · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#stretched&m=1)
- [12:25](https://youtu.be/9H0EDfR4wFo?t=745) Un patinador en una media tubería
- [12:50](https://youtu.be/9H0EDfR4wFo?t=770) No toda pérdida es un tazón
- [13:33](https://youtu.be/9H0EDfR4wFo?t=813) Mito: una tasa de aprendizaje más chica siempre es más segura · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#four-walkers&m=1)
- [14:08](https://youtu.be/9H0EDfR4wFo?t=848) Resumen
- [14:37](https://youtu.be/9H0EDfR4wFo?t=877) Tu turno
- [15:03](https://youtu.be/9H0EDfR4wFo?t=903) La respuesta
- [15:41](https://youtu.be/9H0EDfR4wFo?t=941) Inténtalo esta semana
- [16:13](https://youtu.be/9H0EDfR4wFo?t=973) Siguiente: la media contra la suma, y los minilotes (en inglés, mini-batch)

</details>

<sub>Los tiempos siguen la lista de capítulos del video en inglés.</sub>

## Lo que vas a aprender

- Cómo leer la regla de actualización θ ← θ − η ∇_θ L(θ), pieza por pieza, y por qué los pasos se achican solos cerca del fondo
- Por qué cada paso en el valle f(z) = κz² multiplica tu distancia al fondo por el mismo factor, 1 − 2ηκ
- Qué hace cada tasa de aprendizaje: deslizarse hacia el fondo, llegar en un paso, saltar y achicarse, rebotar para siempre o dispararse, y por qué converge exactamente cuando 0 < η < 1/κ
- Qué tan lento es ir a la segura: 228 pasos con η = 0.01, 7 con 0.25, 1 con 0.5
- Por qué, en un tazón con dos direcciones, la dirección más empinada pone el límite de velocidad para todos
- Por qué el mejor paso individual no es el mejor paso para repetir, y por qué un tazón alargado es lento para toda η
- Por qué la sorpresa de tapete del episodio 5 no tiene un fondo del que pasarse, y por qué "una tasa de aprendizaje más chica siempre es más segura" es un mito

## Ideas clave

> **En palabras sencillas.** Piensa en la colina con niebla del episodio 6: sientes la pendiente, das un paso cuesta abajo, y η marca qué tan larga es tu zancada. En un valle de una perilla, cada zancada multiplica tu distancia al fondo por el mismo número, así que ese número te dice si te deslizas hacia el fondo, saltas de un lado a otro o sales lanzado del otro lado. En un tazón con dos perillas, el terreno más empinado decide qué tan larga puede ser la zancada que te arriesgas a dar.

- El descenso de gradiente repite una sola regla: θ ← θ − η ∇_θ L(θ). θ son todas las perillas, el gradiente es la lista de pendientes, el signo menos nos hace ir cuesta abajo, y η es la tasa de aprendizaje, "a positive scalar determining the size of the step" (es decir, un escalar positivo que determina el tamaño del paso; Goodfellow, Bengio y Courville). Repite hasta que el gradiente sea cero o muy cercano a cero.
- El paso es η × pendiente, así que, incluso con una η fija, los pasos se achican a medida que el terreno se aplana cerca del fondo.
- En el valle f(z) = κz², la pendiente es 2κz (episodio 5), y un paso da z − η · 2κz = (1 − 2ηκ) z. Después de k pasos, z = (1 − 2ηκ)^k · z₀. Un factor de 0.8 conserva el 80% de la distancia en cada paso.
- Las zonas: con 0 < η < 1/(2κ) te deslizas hacia el fondo desde un lado; con η = 1/(2κ) llegas en un paso; entre 1/(2κ) y 1/κ saltas y te achicas; con η = 1/κ rebotas para siempre; por encima de 1/κ te disparas. El descenso de gradiente converge exactamente cuando 0 < η < 1/κ.
- Chica es segura, pero lenta: para η chica, el número de pasos es más o menos 2.3 / η. Con una η diez veces más chica, unas diez veces más tiempo.
- En el tazón f = z₁² + 2z₂², cada perilla tiene su propio factor, 1 − 2η y 1 − 4η. Los dos deben ser menores que 1 en tamaño, así que el límite es 0.5, puesto por la dirección más empinada.
- Un paso no es la caminata. El paso individual del episodio 6 baja con cualquier η menor que 0.556, pero repetido, η = 0.52 da 3, 2.334, 2.721. El mejor paso repetido hace que los dos factores tengan el mismo tamaño: η = 1/3.
- Un tazón alargado es lento para toda η. Alargado 50 a 1, el mejor factor es 0.961 y se necesitan 116 pasos; la pérdida del episodio 7 para los tres puntos está alargada unas 46 a 1 (mejor factor 0.958, unos 107 pasos). Goodfellow y colaboradores: el mal condicionamiento puede dejar al descenso de gradiente estocástico (SGD) "stuck" (atorado).
- No toda pérdida es un tazón. En la sorpresa de tapete, una η más grande fue más rápida en todas las corridas revisadas: la pérdida sigue bajando hacia cero y nunca llega, así que no hay un fondo del que pasarse.

## Resuelto a mano

**La regla de actualización, pieza por pieza.**

<sub>Mira esta parte (en inglés): [2:31 La regla de actualización, una pieza a la vez](https://youtu.be/9H0EDfR4wFo?t=151)</sub>

> **En palabras sencillas.** Una zancada de la caminata: sientes la pendiente bajo tus pies, te giras hacia donde es cuesta abajo y caminas η veces esa pendiente. La regla solo dice que lo repitas, y otra vez, y otra.

| Pieza | Significado |
|---|---|
| θ | Todas las perillas |
| ∇_θ L(θ) | El gradiente: la lista de pendientes, una por perilla; apunta cuesta arriba lo más rápido posible |
| − | El signo menos: nos hace dar la vuelta, para caminar cuesta abajo |
| η | La tasa de aprendizaje: qué tan lejos ir |

**Un paso en el valle f(z) = κz².** La pendiente es 2κz, así que la nueva z es z − η · 2κz = **(1 − 2ηκ) · z**. El paréntesis es el factor.

<sub>Mira esta parte (en inglés): [4:23 Un paso, despacio: el factor 1 − 2ηκ](https://youtu.be/9H0EDfR4wFo?t=263) · [4:53 Qué significa el factor](https://youtu.be/9H0EDfR4wFo?t=293)</sub>

> **En palabras sencillas.** En un valle con una perilla solo puedes ir a la izquierda o a la derecha, y el terreno es más empinado lejos del fondo. Cada zancada convierte tu distancia al fondo en un múltiplo fijo de sí misma, el factor: con 0.8 te queda el 80% del camino por recorrer, y un factor negativo te lleva al otro lado del fondo.

<!--fig ep09:valley | La primera fila del video: desde z = 1, con η = 0.1 y κ = 1, cada paso conserva el 80% de la distancia al fondo, así que z va 0.8, 0.64, 0.512.-->

**Seis tasas de aprendizaje** (κ = 1, empezando en z = 1).

<sub>Mira esta parte (en inglés): [5:21 η = 0.1 a mano: despacio](https://youtu.be/9H0EDfR4wFo?t=321) · [5:52 η = 0.25: a la mitad](https://youtu.be/9H0EDfR4wFo?t=352) · [6:16 η = 0.5: un paso](https://youtu.be/9H0EDfR4wFo?t=376) · [6:44 η = 0.75: salta y se achica](https://youtu.be/9H0EDfR4wFo?t=404) · [7:13 η = 1: rebota para siempre](https://youtu.be/9H0EDfR4wFo?t=433) · [7:34 η = 1.25: se dispara](https://youtu.be/9H0EDfR4wFo?t=454)</sub>

> **En palabras sencillas.** Estas son las filas del video: los pasos diminutos de la primera excursionista (η = 0.1), los saltos gigantes del segundo excursionista (η = 1.25) y cuatro intermedios. La misma colina, la misma pendiente; solo cambia el largo de la zancada.

| η | Factor 1 − 2η | z después de los pasos 1, 2, 3 | Qué pasa |
|:--:|:--:|---|---|
| 0.1 | 0.8 | 0.8, 0.64, 0.512 | se desliza hacia el fondo despacio (la primera excursionista) |
| 0.25 | 0.5 | 0.5, 0.25, 0.125 | a la mitad en cada paso |
| 0.5 | 0 | 0, 0, 0 | llega en un paso (la tercera excursionista): la pendiente en z = 1 es 2, y 0.5 × 2 = 1, la distancia |
| 0.75 | −0.5 | −0.5, 0.25, −0.125 | salta de lado, se achica |
| 1 | −1 | −1, 1, −1 | rebota para siempre |
| 1.25 | −1.5 | −1.5, 2.25, −3.375 | diverge (el segundo excursionista) |

**Qué observar:** cada factor negativo hace que z alterne entre los dos lados del fondo.

<!--fig new:ep09-six-walks | Las seis tasas de aprendizaje como caminatas, z contra el paso en una misma escala. Los factores 0.8 y 0.5 se deslizan hacia el fondo; 0 llega en un paso; −0.5 salta y se achica; −1 rebota entre 1 y −1; −1.5 crece, hasta −3.375 en el paso 3.-->

**Pasos para quedar a menos de 0.01 del fondo** (κ = 1, desde z = 1).

<sub>Mira esta parte (en inglés): [8:29 ¿Qué tan lento es ir a la segura? Contando pasos](https://youtu.be/9H0EDfR4wFo?t=509)</sub>

| η | 0.01 | 0.25 | 0.5 |
|---|:--:|:--:|:--:|
| Pasos | **228** | **7** | **1** |

Para η chica, la cuenta es más o menos 2.3 / η.

**Qué observar:** η crece 25 veces, de 0.01 a 0.25, y la cuenta baja unas 33 veces, de 228 a 7: un poco más que las 25 veces que daría 1/η por sí sola.

<details class="deeper"><summary>Para profundizar: de dónde sale 2.3/η</summary>

**Contar pasos.** Para 0 < ηκ < ½ el factor es positivo, así que después de k pasos la distancia es (1 − 2ηκ)ᵏ veces la del inicio, y llegar a 0.01 desde una distancia de 1 toma el primer k con (1 − 2ηκ)ᵏ ≤ 0.01, es decir, k ≥ ln 100 ÷ ln(1/(1 − 2ηκ)). Para ηκ chica, ln(1/(1 − 2ηκ)) ≈ 2ηκ, así que k ≈ ln 100 ÷ 2ηκ ≈ 2.3 ÷ ηκ, que es 2.3/η cuando κ = 1. Esto se deduce aquí, y el notebook lo comprueba con un margen del 2% para η ≤ 0.01. Con η = 0.01 da 230 contra los 228 exactos; con η = 0.25 da 9.2 contra los 7 verdaderos, así que úsalo solo para pasos chicos.

</details>

**El tazón f = z₁² + 2z₂²**, inicio (1, 1), altura 3. El gradiente es (2z₁, 4z₂); los factores son 1 − 2η para z₁ y 1 − 4η para z₂.

<sub>Mira esta parte (en inglés): [8:55 El tazón: dos perillas, dos inclinaciones](https://youtu.be/9H0EDfR4wFo?t=535) · [9:23 Cada perilla, su propio factor: 1.36](https://youtu.be/9H0EDfR4wFo?t=563) · [10:02 La dirección más empinada pone el límite](https://youtu.be/9H0EDfR4wFo?t=602) · [10:36 Un buen paso no basta](https://youtu.be/9H0EDfR4wFo?t=636)</sub>

> **En palabras sencillas.** Cada perilla es su propio valle chiquito con su propio factor, así que la caminata son dos caminatas de valle, una junto a la otra, y un tamaño de paso tiene que servirles a las dos.

| η | Alturas después de 0, 1, 2, 3 pasos | |
|:--:|---|---|
| 0.1 | 3, 1.36, 0.669, 0.355 | factores 0.8 y 0.6: 0.8² + 2 × 0.6² = 0.64 + 0.72 = 1.36, exactamente el paso del episodio 6 |
| 1/3 | 3, 0.333, 0.037, 0.004 | los dos factores son 1/3: la altura se divide entre 9 en cada paso (3/9^k); con 5 pasos las dos perillas quedan a menos de 0.01 |
| 0.278 | 3, 0.222, 0.039, 0.008 | el mejor paso individual del episodio 6: va adelante después del paso 1, y atrás en el paso 2 |
| 0.5 | 3, 2, 2, 2 | el límite: z₂ salta entre −1 y 1, atorada en 2 |
| 0.52 | 3, 2.334, 2.721 | baja, y luego vuelve a subir |
| 1 | 3, 19, 163, 1459 | se dispara |

**Qué observar:** el primer paso de cada fila es el paso individual del episodio 6 con esa η (1.36 con η = 0.1, 19 con η = 1); repetirlo es lo que las separa: η = 0.5 se atora en 2, η = 0.52 baja y luego vuelve a subir, y η = 1 explota.

<details class="deeper"><summary>Para profundizar: por qué el límite repetido es más estricto</summary>

**Por qué el límite repetido es más estricto.** Sea C la matriz de curvatura (la matriz hessiana; no H, que es la entropía), aquí diagonal con 2 y 4, es decir, 2κ para cada perilla. Repetir la regla multiplica cada perilla por 1 − η × su curvatura: 1 − 2η y 1 − 4η. En un tazón cuadrático con curvaturas positivas, los pasos repetidos convergen exactamente cuando 0 < η < 2 ÷ (la mayor curvatura) = 0.5. El límite de un paso del [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/), 40/72 ≈ 0.556, es 2 ÷ un promedio de las curvaturas ponderado por los cuadrados de las componentes del gradiente, (2 × 2² + 4 × 4²) ÷ 20 = 3.6, así que nunca queda por debajo de 0.5. Después de un paso con η = 0.52, el gradiente es (−0.08, −4.32), así que el límite de un paso ahí es 2 ÷ 3.9993 ≈ 0.5001, por debajo de 0.52, y el siguiente paso sube.

</details>

**El mejor paso para repetir.** Haz que los dos factores tengan el mismo tamaño: 1 − 2η = −(1 − 4η), así que **η = 1/3**.

<sub>Mira esta parte (en inglés): [11:09 El mejor paso para repetir: η = 1/3](https://youtu.be/9H0EDfR4wFo?t=669)</sub>

<!--fig new:ep09-bowl-factors | El tamaño del factor de cada perilla en el tazón, para cuatro tamaños de paso. El mayor de los dos, en negritas, marca el ritmo. Es el más chico con η = 1/3, donde los dos valen 1/3; llega a 1 en el límite, 0.5; con 0.52, el de la perilla empinada es 1.08.-->

<details class="deeper"><summary>Para profundizar: cualquier alargamiento</summary>

**Cualquier alargamiento.** Para f = κ₁z₁² + κ₂z₂² con 0 < κ₁ < κ₂, los factores son 1 − 2ηκ₁ y 1 − 2ηκ₂, y la mejor η repetida los hace iguales en tamaño y de signo contrario. Con r = κ₂/κ₁, el mejor factor es 1/3 para r = 2 y ≈ 0.961 para r = 50. La pérdida del [episodio 7](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) para los tres puntos tiene r ≈ 46 a lo largo de sus dos direcciones principales, de ahí el 0.958. Esto es exacto solo para cuadráticas; una pérdida real se parece a una solo cerca de un fondo (Goodfellow, Bengio y Courville, §8.2.1, sobre el mal condicionamiento). El [episodio 12](../../Episode%2012%20-%20Momentum%2C%20by%20Hand/) (en inglés) agrega el momentum, o impulso.

</details>

**La sorpresa de tapete** (episodio 5: pendiente −0.70, así que cada paso sube la puntuación de tapete en 0.70 × η). Un paso desde p(tapete) = 0.30:

<sub>Mira esta parte (en inglés): [12:50 No toda pérdida es un tazón](https://youtu.be/9H0EDfR4wFo?t=770)</sub>

> **En palabras sencillas.** Todos los valles hasta ahora tenían un piso del que podías pasarte. La sorpresa de tapete no: sube la puntuación de tapete y la sorpresa solo baja, aplanándose hacia cero sin tocarlo nunca. Así que, en este juguete de una sola puntuación, una zancada más larga solo llega más abajo por la misma pendiente.

| η | 0.1 | 1 | 5 |
|---|:--:|:--:|:--:|
| p(tapete) | 0.315 | 0.463 | **0.934** |

**Qué observar:** una zancada más larga llega más abajo por la misma pendiente: p(tapete) sube de 0.30 a 0.315, 0.463 y 0.934 a medida que crece η, y ninguna de las tres pasa un fondo, porque no hay.

<!--fig new:ep09-mat-curve | A la izquierda: el valle tiene un fondo, y η = 1.25 se pasa de él desde z = 1 hasta z = −1.5, en la pared de enfrente (altura 2.25). A la derecha: la sorpresa de tapete no tiene fondo, así que un paso más largo, η = 1 o η = 5, solo llega más abajo por la misma curva, hasta p = 0.463 y 0.934.-->

<details class="deeper"><summary>Para profundizar: no hay un fondo del que pasarse</summary>

**No hay un fondo del que pasarse.** Escribe p = e^z ÷ (e^z + R) con R = 0.70, así que la sorpresa es L = −ln p y su pendiente es dL/dz = −(1 − p), negativa para todo z. Así que cada paso sube z y baja L, sea cual sea η > 0. Que una η más grande también vaya más adelante se deduce solo para un paso; después de 10 pasos se comprobó numéricamente (η de 0.01 a 1000), no se demostró. Y este juguete tiene una sola perilla: en un modelo real z viene de muchos pesos (episodio 17), donde los fondos, y pasarse de ellos, pueden volver.

</details>

## Términos clave

| Término | Significado |
|---|---|
| Descenso de gradiente | Repetir θ ← θ − η ∇_θ L(θ) hasta que el gradiente sea cero o muy cercano a cero |
| Tasa de aprendizaje, η (eta) | El tamaño del paso: qué tan lejos llega cada paso. Goodfellow y colaboradores la escriben con otra letra griega; esta serie usa η, como Ruder |
| Inclinación, κ (kappa) | Qué tan empinado es el valle f(z) = κz²; κ > 0 |
| El factor, 1 − 2ηκ | Por lo que cada paso multiplica la distancia al fondo |
| Converger (en inglés, settle) | Los pasos se acercan al fondo: el factor es menor que 1 en tamaño |
| Divergir | Los números se escapan y crecen sin fin: el factor es mayor que 1 en tamaño |
| Tazón alargado (mal condicionado) | Un tazón mucho más empinado en una dirección que en otra; la dirección empinada pone el límite y la suave paga por ello |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de ejercicios, grafica las caminatas, la recta numérica de η, los conteos de pasos y el tazón, y comprueba cada valor con un `assert`. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | La regla de actualización; un paso en el tazón del episodio 6; pasos que se achican solos con una η fija | 1.36 · 19 |
| 2 | El valle κz²: la pendiente 2κz, el factor 1 − 2ηκ comprobado en casos al azar, seis tasas de aprendizaje (gráficas), las zonas en una recta numérica (gráfica) y los pasos hasta 0.01 contra η (gráfica) | 0.8, 0.64, 0.512 · −1.5, 2.25, −3.375 · 228 / 7 / 1 · 2.3 / η |
| 3 | El tazón z₁² + 2z₂²: dos factores, el límite 0.5, los números de un paso del episodio 6, el mejor paso repetido y la carrera (gráficas) | 1.36, 0.669, 0.355 · 2, 2, 2 · 19, 163, 1459 · 2.334, 2.721 · 3/9^k · 5 pasos |
| 4 | Un tazón alargado 50 a 1; los tres puntos del episodio 7 como un tazón alargado (la media tubería, gráfica); la sorpresa de tapete (gráfica) | 0.961, 116 · unos 46 a 1, 0.958, unos 107 · 0.315, 0.463, 0.934 |
| 5 | El mito: conteos de pasos, un presupuesto fijo de pasos en el tazón y un valle casi plano | 228 contra 7 · 1/3 |
| 6 | La pregunta de comprobación | tus respuestas, comprobadas |
| 7 | Pruébalo tú: la η de un paso para tu propia κ, mover η alrededor de 1/κ y la carrera entre 0.278 y 1/3, cada uno con su autocomprobación | tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 09 - Descenso de gradiente, 1 de 2/notebook.ipynb"
# PASS  es/Episodio 09 - Descenso de gradiente, 1 de 2/notebook.ipynb
```

## Inténtalo

Un lápiz y un cuarto de hora.

1. Elige tu propia κ, encuentra la η que llega al fondo en un paso y compruébala con un lápiz (`my_kappa`, `my_eta_one_step`).
2. En el notebook, mueve η alrededor de 1/κ y mira cómo los pasos pasan de converger a dispararse (`slide_kappa`, `slide`).
3. En el tazón, corre cinco pasos con 0.278 y cinco pasos con 1/3, y mira cuál gana (`my_race`, `my_winner`).

El error que debes evitar: juzgar una tasa de aprendizaje por un solo paso. Un paso puede bajar mientras los siguientes diez suben.

## Pon a prueba lo aprendido

1. En θ ← θ − η ∇_θ L(θ), ¿qué hace cada pieza, y por qué importa el signo menos?
2. ¿Por qué los pasos se achican cerca del fondo aunque η se quede igual?
3. En el valle f(z) = κz², ¿por cuánto multiplica z un paso, y cuánto vale z después de k pasos?
4. Con κ = 1 y z = 1, ¿qué pasa con η = 0.75? ¿Y con η = 1? ¿Y con η = 1.25?
5. En el tazón z₁² + 2z₂², ¿por qué el límite es 0.5 y no 1?
6. El mejor paso individual del episodio 6 fue de más o menos 0.278. ¿Por qué el mejor paso para repetir es, en cambio, 1/3?
7. Toma f(z) = 3z². ¿Para qué η converge el descenso de gradiente? Partiendo de z = 1 con η = 0.1, ¿cuánto valen z y f después de un paso? ¿Qué η llega al fondo en un solo paso?
8. Verdadero o falso: una tasa de aprendizaje más chica siempre es más segura.

<details><summary>Respuestas</summary>

1. θ son todas las perillas; el gradiente es la lista de pendientes y apunta cuesta arriba lo más rápido posible; el signo menos nos hace dar la vuelta para caminar cuesta abajo; η, la tasa de aprendizaje, dice qué tan lejos ir. Sin el signo menos, subiríamos.
2. El paso es η × pendiente. Cerca del fondo el terreno se aplana, así que la pendiente se achica, y el paso se achica con ella.
3. El factor 1 − 2ηκ, porque z − η · 2κz = (1 − 2ηκ) z. Después de k pasos, z = (1 − 2ηκ)^k · z₀.
4. η = 0.75: el factor es −0.5, así que z va −0.5, 0.25, −0.125: salta de lado pero se achica, y aun así llega. η = 1: el factor es −1, así que z va −1, 1, −1 para siempre. η = 1.25: el factor es −1.5, así que z va −1.5, 2.25, −3.375: diverge.
5. Cada perilla tiene su propio factor: 1 − 2η para z₁ necesita η < 1, pero 1 − 4η para z₂ necesita η < 0.5. Las dos deben converger, así que la dirección más empinada pone el límite: 0.5.
6. 0.278 es lo mejor solo para un paso. Repetido, el mejor paso hace que los dos factores tengan el mismo tamaño: 1 − 2η = −(1 − 4η) da η = 1/3, y los dos factores valen 1/3. La carrera: 0.278 va adelante después de un paso (0.222 contra 0.333), atrás en el paso 2, y al doble de altura en el paso 3 (0.008 contra 0.004).
7. κ = 3, así que 0 < η < 1/3. El factor es 1 − 2 × 0.1 × 3 = 1 − 0.6 = 0.4, así que z = 0.4 y f = 3 × 0.4² = 3 × 0.16 = 0.48, cuando antes valía 3. El paso que llega al fondo es la mitad de 1/3: η = 1/6.
8. Falso. Cualquier valor entre 0 y 1/κ converge, y uno demasiado grande puede dispararse. Pero más chica es más lenta: 228 pasos con 0.01 contra 7 con 0.25. Donde el terreno es casi plano, una η diminuta se arrastra; en el tazón el mejor paso fue 1/3, no el más chico; y los entrenamientos reales tienen un presupuesto que se puede acabar antes de que llegues.

</details>

## Errores comunes

Los tres tropiezos que más detecta el playground, cada uno con la idea correcta.

1. **"Un paso chico es la opción cuidadosa y segura."** Chico se siente cuidadoso. Pero con η = 0.01 el factor es 0.98 por paso, que todavía deja 0.55 de la distancia después de 30 pasos. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#four-walkers&m=1)
2. **"Un paso grande cubre más terreno, así que η = 1 es la más rápida."** Con η = 1 el factor es −1: el caminante solo cambia de signo y nunca se acerca. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#valley&m=3)
3. **"Todavía más grande es mejor: η = 1.25."** Pasando de η = 1 el factor es −1.5, lo que deja al caminante 1.5 veces más lejos en cada paso. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/09/playground.html#four-walkers&m=2)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, [Gradient descent, how neural networks learn](https://www.3blue1brown.com/lessons/gradient-descent) (*Neural networks*, capítulo 2): pasarse y oscilar.
- Andrej Karpathy, [The spelled-out intro to neural networks and backpropagation: building micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0) (video, un recorrido escribiendo el código que entrena una red diminuta con descenso de gradiente).

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016): [capítulo 4](https://www.deeplearningbook.org/contents/numerical.html), §4.3 (optimización basada en gradiente: la regla de actualización, ec. 4.5, y la tasa de aprendizaje) y [capítulo 8](https://www.deeplearningbook.org/contents/optimization.html), §8.2.1 (mal condicionamiento).

**El artículo**

- Ruder, ["An overview of gradient descent optimization algorithms"](https://arxiv.org/abs/1609.04747), arXiv:1609.04747 (2016), §2 (variantes del descenso de gradiente) y §3 (retos: elegir la tasa de aprendizaje).

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 9".

## Correcciones

Ninguna por ahora.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 9: Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano [edición en español del episodio 9, *Gradient Descent, Part 1: The Learning Rate, by Hand*]. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/9H0EDfR4wFo

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep09,
  author = {Espinoza, Mark D.},
  title  = {Episodio 9: Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano},
  note   = {Edición en español de "Episode 9: Gradient Descent, Part 1: The Learning Rate, by Hand"},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/9H0EDfR4wFo}
}
```

</details>

---

**Anterior:** [Episodio 8, Máxima verosimilitud](https://youtu.be/u1bSbpKfF6g) (video en inglés) · [página del episodio](../Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/)

**Siguiente:** [Episodio 10, Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes](https://youtu.be/775cpR2pelw) (video en inglés) · [página del episodio](../Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/). Por qué la misma η puede estar tranquila con un promedio y explotar con una suma, y los minilotes: por qué el entrenamiento real nunca usa todos sus datos en un solo paso, y por qué eso resulta ser una virtud, no un defecto.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
