# Episodio 5 · Derivadas y la regla de la cadena, a mano

[![Ver en YouTube](https://img.shields.io/badge/ver-YouTube%20en%20espa%C3%B1ol-red?logo=youtube&logoColor=white)](https://youtu.be/_1gPsO11-Ek) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/05/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20en%20espa%C3%B1ol-lightgrey)](transcripcion/Episodio%2005%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20de%2041%20s%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/VlrSOMDDYk0)

**Video en español:** [youtu.be/_1gPsO11-Ek](https://youtu.be/_1gPsO11-Ek) · [Versión en inglés de este episodio](https://youtu.be/gYxNFd3bLk8) · [Página del episodio en inglés](../../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/)

> **Un aviso sobre el inglés.** Las diapositivas de este episodio están en inglés. El video, esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground están en español. Las palabras de juguete se tradujeron (*mat* = tapete, *floor* = piso, *sofa* = sofá, *other* = otro), y los números son exactamente los mismos: las probabilidades de este episodio son un ejemplo de juguete, no salidas de un modelo real. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 14:43 · **Parte I:** Fundamentos · **Matemáticas:** f′(z), la regla de la potencia, la regla del cociente y la regla de la cadena del cálculo · **Código:** NumPy y matplotlib, corre en cualquier lado

Una excursionista está en la ladera de una montaña, en una neblina espesa. No tiene mapa ni vista del valle, solo la inclinación del suelo bajo sus botas. Esa sola sensación, la inclinación, es como aprende un modelo de lenguaje, y tiene nombre: la derivada. El episodio 4 dejó la sorpresa de tapete en 1.204 nats; este episodio, el primero de dos sobre cálculo para el aprendizaje, encuentra hacia dónde empujar al modelo para que esa sorpresa baje, y cuánto. Cada paso se resuelve a mano: una pendiente por el camino lento, la regla de la potencia demostrada en lugar de memorizada, la regla del cociente escrita completa, y la regla de la cadena del cálculo llevada de punta a punta a través de un softmax real, hasta una pendiente de −0.70.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, con respuestas) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 5](https://kinvecta.github.io/how-llms-work/es/05/playground.html): cuatro escenas, *La pendiente, despacio*, *Pendiente de la sorpresa*, *La regla de la cadena* y *La cadena como grafo*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/05/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 5: La pendiente, despacio · Pendiente de la sorpresa · La regla de la cadena · La cadena como grafo"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) (softmax y sorpresa, −ln p) y álgebra de la escuela: desarrollar (z + h)². ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Cada tiempo te lleva a ese momento del video en español. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/05/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video (24 capítulos)</summary>

- [0:00](https://youtu.be/_1gPsO11-Ek?t=0) Intro, y luego: una excursionista en la neblina
- [0:39](https://youtu.be/_1gPsO11-Ek?t=39) La inclinación tiene nombre: la derivada
- [1:15](https://youtu.be/_1gPsO11-Ek?t=75) Dos partes
- [1:48](https://youtu.be/_1gPsO11-Ek?t=108) Un velocímetro: razón de cambio ahorita
- [2:22](https://youtu.be/_1gPsO11-Ek?t=142) Una derivada es una pendiente · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#slope&m=2)
- [2:50](https://youtu.be/_1gPsO11-Ek?t=170) A mano: una pendiente por el camino lento · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#slope&m=1)
- [3:41](https://youtu.be/_1gPsO11-Ek?t=221) Demostración en 3 líneas: por qué z² tiene pendiente 2z · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#slope&m=4)
- [4:35](https://youtu.be/_1gPsO11-Ek?t=275) La regla de la potencia y la regla del logaritmo
- [4:56](https://youtu.be/_1gPsO11-Ek?t=296) La pendiente de la sorpresa, −ln p · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#surprisal&m=1)
- [5:20](https://youtu.be/_1gPsO11-Ek?t=320) Predice y luego mide · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#surprisal&m=2)
- [5:51](https://youtu.be/_1gPsO11-Ek?t=351) La regla de la cadena del cálculo · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#graph&m=3)
- [6:34](https://youtu.be/_1gPsO11-Ek?t=394) A mano: una cadena chiquita · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#chain&m=3)
- [7:11](https://youtu.be/_1gPsO11-Ek?t=431) La cadena real: puntuación → probabilidad → sorpresa
- [7:58](https://youtu.be/_1gPsO11-Ek?t=478) Laboratorio de matemáticas: los eslabones externo e interno · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#chain&m=1)
- [8:30](https://youtu.be/_1gPsO11-Ek?t=510) De dónde sale p(1 − p): la regla del cociente
- [9:13](https://youtu.be/_1gPsO11-Ek?t=553) Sustituye, cancela, da 0.21
- [10:00](https://youtu.be/_1gPsO11-Ek?t=600) Es simplemente p(1 − p)
- [10:37](https://youtu.be/_1gPsO11-Ek?t=637) Multiplica los eslabones: −0.70 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#chain&m=2)
- [11:16](https://youtu.be/_1gPsO11-Ek?t=676) Prueba la predicción, en pequeño y en grande · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#chain&m=5)
- [12:02](https://youtu.be/_1gPsO11-Ek?t=722) Resumen
- [12:35](https://youtu.be/_1gPsO11-Ek?t=755) Una pregunta
- [12:58](https://youtu.be/_1gPsO11-Ek?t=778) La respuesta
- [13:27](https://youtu.be/_1gPsO11-Ek?t=807) Inténtalo esta semana
- [14:07](https://youtu.be/_1gPsO11-Ek?t=847) Siguiente: episodio 6, el gradiente y el paso, a mano
</details>

<sub>Los tiempos siguen la lista de capítulos del video en español.</sub>

## Lo que vas a aprender

- Qué es una derivada: una razón de cambio en un punto, como un velocímetro, y la regla del cambio pequeño f(z + Δ) ≈ f(z) + Δ · f′(z)
- Cómo encontrar una pendiente por el camino lento (7, 6.1, 6.01 para z² en 3) y por qué la regla de la potencia da exactamente 6
- Cómo demostrar la regla de la potencia en tres líneas, y por qué el "pedacito extra" de cada pendiente secante es el tamaño del paso
- Por qué la pendiente de la sorpresa, −ln p, es −1/p, y qué tan bien predice un empujoncito pequeño (1.137 contra el valor real de 1.139)
- La regla de la cadena del cálculo, d/dz f(g(z)) = f′(g(z)) · g′(z), y por qué no es la regla de la cadena de la probabilidad del episodio 4
- La regla del cociente, y cómo convierte la pendiente de una probabilidad del softmax en p(1 − p)
- Cómo corre la regla de la cadena a través del softmax: puntuación → probabilidad → sorpresa, con pendiente −(1 − p) = −0.70
- Por qué una pendiente es una guía local, no una promesa para pasos grandes

## Ideas clave

> **En palabras sencillas.** Una excursionista en una neblina espesa no puede ver el valle; solo siente la inclinación del suelo bajo sus botas. Esa inclinación es la derivada: como un velocímetro, dice qué tan rápido cambia la salida justo donde estás. Cuando una cantidad alimenta a la siguiente, las inclinaciones de los eslabones se multiplican. Eso nos dice hacia dónde empujar la puntuación de un modelo, pero solo para un paso corto, porque la inclinación describe nada más el suelo cercano a sus pies.

<!--fig new:ep05-chain-links | El episodio en dos cadenas. Cada flecha es un eslabón con su pendiente, y las pendientes se multiplican: 6 × 3 = 18 para la cadena chiquita g(z) = 3z, f(u) = u² en z = 1, y (−3.33) × 0.21 = −0.70 para la cadena de tapete: puntuación → probabilidad → sorpresa.-->

- La derivada f′(z) es la pendiente de f en z: qué tan rápido cambia la salida, por cada unidad de entrada, justo en un punto. Para un empujoncito Δ, f(z + Δ) ≈ f(z) + Δ · f′(z).
- La pendiente secante de z² con paso Δ es exactamente 2z + Δ. Deja que el paso se encoja y lo que queda es 2z: la regla de la potencia, demostrada.
- Las reglas ahorran el trabajo lento: d/dz z² = 2z y d/dz ln z = 1/z. Así que la sorpresa S(p) = −ln p tiene pendiente −1/p.
- La regla de la cadena del cálculo multiplica los efectos a lo largo de una cadena: mueves z, g cambia g′ veces el empujoncito, y f cambia f′ veces ese cambio.
- A través del softmax, con el peso R de las otras palabras fijo, la regla del cociente le da a la probabilidad de tapete una pendiente de R · eᶻ ÷ (eᶻ + R)², que es p(1 − p). Entonces la sorpresa de tapete tiene pendiente (−1/p) · p(1 − p) = −(1 − p).
- La pendiente es local: predice casi exacto un empujoncito pequeño, y predice mal un paso grande, porque la curva se aparta de la línea recta.

## Resuelto a mano

**Una pendiente por el camino lento: f(z) = z² en z = 3** (f(3) = 9).

<sub>Mira esta parte: [2:50 A mano: una pendiente por el camino lento](https://youtu.be/_1gPsO11-Ek?t=170)</sub>

> **En palabras sencillas.** Un velocímetro no te dice tu velocidad promedio de todo el viaje, sino qué tan rápido vas ahorita. Para leer una curva de la misma forma, toma el cambio en un paso, divídelo entre el paso y encoge el paso: 1, luego 0.1, luego 0.01. Las lecturas se asientan en un solo número.

| Paso | Valor nuevo | Cambio | Pendiente | = 2z + paso |
|---|---|---|---|---|
| 1 | f(4) = 16 | 16 − 9 = 7 | 7 ÷ 1 = **7** | 6 + 1 |
| 0.1 | 3.1² = 9.61 | 0.61 | 0.61 ÷ 0.1 = **6.1** | 6 + 0.1 |
| 0.01 | 3.01² = 9.0601 | 0.0601 | 0.0601 ÷ 0.01 = **6.01** | 6 + 0.01 |
| Regla de la potencia | d/dz z² = 2z | | 2 × 3 = **6** | paso → 0 |

**Qué observar:** la columna Cambio se encoge hacia 0 (7, luego 0.61, luego 0.0601), pero Cambio ÷ Paso no se encoge con ella: se asienta. Ese valor donde se asienta es la derivada.

<!--fig new:ep05-secants-close-in | Izquierda: z² cerca de z = 3. La secante de paso 1, de z = 3 a z = 4, sube 7 en un avance de 1 y se inclina más que la tangente; las secantes de 0.1 y 0.01 quedan sobre la tangente a esta escala. Derecha: las tres pendientes secantes, 7, 6.1 y 6.01, se acercan a 6.-->

<details class="deeper"><summary>Para profundizar: cuando no hay pendiente</summary>

**Cuando no hay pendiente.** La derivada es el número en el que se asientan las pendientes secantes cuando el paso Δ se encoge, y existe solo cuando se asientan en el mismo número por los dos lados. Para z² lo hacen. Para f(z) = |z| en z = 0 no: cada paso a la derecha da pendiente +1 y cada paso a la izquierda da −1, así que esa esquina no tiene pendiente. La regla del cambio pequeño f(z + Δ) ≈ f(z) + Δ · f′(z) (Goodfellow, Bengio y Courville, §4.3, p. 81) supone que la pendiente existe. El [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) aplica la misma idea a varias entradas, y congela todas menos una.

</details>

<sub>Mira esta parte: [3:41 Demostración en 3 líneas: por qué z² tiene pendiente 2z](https://youtu.be/_1gPsO11-Ek?t=221)</sub>

> **En palabras sencillas.** En lugar de confiar en el patrón 7, 6.1, 6.01, podemos ver de dónde sale. Desarrolla la altura después de un paso Δ, réstale la altura anterior y divide entre el paso: lo único que depende del paso es una sola Δ, así que cuando el paso se encoge hasta "ahorita", solo queda 2z.

**La regla de la potencia, demostrada.** (z + Δ)² = z² + 2zΔ + Δ². Réstale z²: el cambio es 2zΔ + Δ². Divide entre Δ: **2z + Δ**. Cuando Δ → 0, la pendiente es 2z; en z = 3, 6.

<!--fig new:ep05-square-grows | La misma demostración, con áreas. Un cuadrado de lado 3 crece un paso Δ: el área nueva es el 9 de antes, más dos franjas de 3 × Δ, más una esquina de Δ × Δ. Para Δ = 1 el cambio es 3 + 3 + 1 = 7, así que la pendiente es 6 + 1; para Δ = 0.1 es 0.3 + 0.3 + 0.01 = 0.61, así que la pendiente es 6 + 0.1.-->

<sub>Mira esta parte: [4:56 La pendiente de la sorpresa, −ln p](https://youtu.be/_1gPsO11-Ek?t=296) · [5:20 Predice y luego mide](https://youtu.be/_1gPsO11-Ek?t=320)</sub>

> **En palabras sencillas.** La sorpresa también tiene pendiente. Léela en p = 0.30, úsala para predecir en línea recta la sorpresa después de un empujoncito a 0.32 y luego compara tu predicción con el valor real.

La pendiente de la sorpresa en p = 0.30 es −1 ÷ 0.30 = −3.33. Mueve p a 0.32: la predicción 1.204 − 0.02 × 3.33 ≈ 1.137; el valor real, −ln 0.32 = 1.139. Una diferencia de 0.002.

<sub>Mira esta parte: [5:51 La regla de la cadena del cálculo](https://youtu.be/_1gPsO11-Ek?t=351) · [6:34 A mano: una cadena chiquita](https://youtu.be/_1gPsO11-Ek?t=394)</sub>

> **En palabras sencillas.** La mayoría de las funciones reales son cadenas: primero g actúa sobre z, y luego f actúa sobre lo que le da g. Léelo como causa y efecto: empujas z y g se mueve; ese movimiento de g mueve a f. Encontramos por separado qué tan fuerte pasa cada eslabón el empujón, y la regla dice cómo combinarlos; primero va un ejemplo chiquito, porque lo podemos comprobar por el camino largo.

**La regla de la cadena del cálculo.** Primero un ejemplo chiquito: g(z) = 3z, f(u) = u², en z = 1, así que g = 3, g′ = 3, f′(3) = 6, y 6 × 3 = **18**. Por el camino largo: f(g(z)) = 9z², derivada 18z, en 1: 18.

<details class="deeper"><summary>Para profundizar: más de dos eslabones</summary>

**Más de dos eslabones.** Con tres eslabones, d/dz c(f(g(z))) = c′(f(g(z))) · f′(g(z)) · g′(z): una pendiente por eslabón, cada una tomada en el valor que recibe ese eslabón (OpenStax, Key Equations, da la regla de dos eslabones; aplícala dos veces). Cada eslabón tiene que tener pendiente donde se usa. Pon c(v) = 5v después de la cadena chiquita: las pendientes 3, 6 y 5 se multiplican y dan 90, y por el camino largo, 5 × 9z² = 45z², tiene pendiente 90z, que vale 90 en z = 1. El episodio 17 (retropropagación, en inglés *backpropagation*) aplica esta regla eslabón tras eslabón; el [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) primero deja que muchas puntuaciones se muevan a la vez.

</details>

**Laboratorio de matemáticas: a través del softmax.** z es la puntuación de tapete; R = 0.20 + 0.15 + 0.35 = 0.70 se mantiene fija; g(z) = eᶻ ÷ (eᶻ + R) y f(p) = −ln p. Empieza en z = ln 0.30, así que g = 0.30 (las cuatro probabilidades son el modelo A, la distribución de juguete del episodio 4; el episodio 1 midió GPT-2 y encontró "floor" (piso) con 7.6% y "mat" (tapete) con 0.40%).

<details class="deeper"><summary>Para profundizar: qué significa "R fija"</summary>

**Qué significa "R fija".** R suma e elevado a la puntuación de cada una de las otras palabras. Solo se mueve la puntuación z de tapete, así que R de verdad es fija. R = 0.70 es igual a las probabilidades de las otras palabras (0.20 + 0.15 + 0.35) solo mientras el denominador, eᶻ + R, vale 1, como al principio; después de un empujoncito de +0.1, el denominador vale 1.032. La comprobación del desplazamiento del episodio 4 dice que sumar el mismo número a todas las puntuaciones no cambia ninguna probabilidad, así que podemos empezar desde puntuaciones donde el denominador vale 1.

</details>

<sub>Mira esta parte: [7:58 Laboratorio de matemáticas: los eslabones externo e interno](https://youtu.be/_1gPsO11-Ek?t=478) · [8:30 De dónde sale p(1 − p): la regla del cociente](https://youtu.be/_1gPsO11-Ek?t=510) · [10:37 Multiplica los eslabones: −0.70](https://youtu.be/_1gPsO11-Ek?t=637) · [11:16 Prueba la predicción, en pequeño y en grande](https://youtu.be/_1gPsO11-Ek?t=676)</sub>

> **En palabras sencillas.** La perilla del modelo es una puntuación. El softmax convierte esa puntuación en la probabilidad de tapete, y la sorpresa convierte la probabilidad en qué tan sorprendido queda el modelo, así que un empujoncito a la puntuación pasa por dos eslabones. Encontramos la inclinación de cada eslabón por separado, las multiplicamos y luego probamos la respuesta con un empujoncito pequeño y con un paso grande.

| Eslabón | Cuenta | Resultado |
|---|---|---|
| Externo: f′(p) = −1/p | −1 ÷ 0.30 | **−3.33** |
| Interno, regla del cociente | (arriba′ · abajo − arriba · abajo′) ÷ abajo², arriba = eᶻ, abajo = eᶻ + R, las dos pendientes son eᶻ | [eᶻ(eᶻ + R) − eᶻ · eᶻ] ÷ (eᶻ + R)² |
| Cancela eᶻ · eᶻ | R · eᶻ ÷ (eᶻ + R)² | g′(z) |
| Números | eᶻ = 0.30, abajo = 0.30 + 0.70 = 1; 0.70 × 0.30 ÷ 1² | **0.21** |
| Reescribe | eᶻ ÷ abajo = p, R ÷ abajo = 1 − p, así que p(1 − p) = 0.30 × 0.70 | **0.21** |
| Multiplica | (−1 ÷ 0.30) × 0.21 = −(0.21 ÷ 0.30) | **−0.70** |
| Atajo | (1/p) · p(1 − p) = 1 − p, así que −(1 − p) | **−0.70** |
| Sube z en 0.1 | bajada predicha 0.1 × 0.70 = 0.070; p 0.300 → 0.321, S 1.204 → 1.135 | bajada real **0.069** |
| Sube z en 1.0 | bajada predicha 0.70; p → 0.538, S → 0.620 | bajada real **0.584** |

**Qué observar:** el −0.70 sale dos veces, una al multiplicar los dos eslabones y otra con el atajo −(1 − p). Las dos últimas filas comparan la predicción en línea recta con la bajada real, una vez para un empujoncito pequeño y otra para un paso grande.

<!--fig new:ep05-nudge-vs-step | Izquierda: la sorpresa de tapete contra su puntuación, con la línea recta de pendiente −0.70 desde z = ln 0.30. Un empujoncito de +0.1 cae en 1.135 y un paso de +1.0, en 0.620. Derecha: la bajada predicha y la bajada real son 0.070 y 0.069 para el empujoncito, y 0.70 y 0.584 para el paso.-->

<details class="deeper"><summary>Para profundizar: la misma pendiente sin la regla del cociente</summary>

**Sin la regla del cociente.** Saca primero el logaritmo: S = −ln p = −z + ln(eᶻ + R). La pendiente de −z es −1, y la pendiente de ln(eᶻ + R) es eᶻ ÷ (eᶻ + R), que es p (d/dz ln g = g′ ÷ g, OpenStax, Key Equations). Así que la pendiente de S es −1 + p = −(1 − p): el mismo −0.70 en p = 0.30, para cualquier R. Este es el camino que escala a muchas palabras: el [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) lo toma para las cuatro puntuaciones a la vez. Necesita que eᶻ + R > 0, algo que siempre se cumple.

</details>

## Términos clave

| Término | Significado |
|---|---|
| Derivada, f′(z) | La pendiente de f en z: qué tan rápido cambia la salida, por cada unidad de entrada, en un punto |
| Regla del cambio pequeño | f(z + Δ) ≈ f(z) + Δ · f′(z), buena para una Δ pequeña |
| Pendiente secante | (f(z + Δ) − f(z)) ÷ Δ: la pendiente medida con un paso finito; se acerca a f′(z) cuando Δ se encoge |
| Regla de la potencia | d/dz zⁿ = n zⁿ⁻¹; para z², 2z |
| Regla del cociente | (arriba ÷ abajo)′ = (arriba′ · abajo − arriba · abajo′) ÷ abajo² |
| Regla de la cadena del cálculo | d/dz f(g(z)) = f′(g(z)) · g′(z): multiplica los efectos a lo largo de una cadena. No es la regla de la cadena de la probabilidad |
| Pendiente de la sorpresa | d/dp (−ln p) = −1/p |
| Pendiente del softmax, p(1 − p) | La pendiente de una probabilidad del softmax con respecto a su propia puntuación |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de ejercicios, grafica las curvas y comprueba cada valor con un `assert`. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | La idea del velocímetro; `slope_by_hand` para z² en 3; la demostración de la regla de la potencia revisada con varios pasos; las reglas; secantes que se acercan a la tangente (gráfica) | 7, 6.1, 6.01 → 6 · 2z + Δ |
| 2 | La pendiente de la sorpresa y la comprobación de 0.30 → 0.32; −ln p con su tangente (gráfica) | −3.33 · 1.137 contra 1.139 |
| 3 | `chain_by_hand` para el ejemplo chiquito; softmax con R fija; la regla del cociente resuelta y comprobada con diferencias finitas y con p(1 − p); multiplica los eslabones | 18 · −3.33 · 0.21 · −0.70 |
| 4 | `nudge_by_hand` para +0.1 y +1.0; la sorpresa contra la puntuación con la diferencia de +1.0 (gráfica) | 0.069 · 0.584 |
| 5 | La pregunta de comprobación, a mano y medida sobre la cadena real | tus respuestas, comprobadas |
| 6 | Pruébalo tú: z³ en 2 con una pista para demostrar 3z², tu propio empujoncito, la regla del cociente en p = 0.50 | tus respuestas, comprobadas · tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 05 - Derivadas y la regla de la cadena, a mano/notebook.ipynb"
# PASS  es/Episodio 05 - Derivadas y la regla de la cadena, a mano/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. Encuentra la pendiente de z³ en 2 por el camino lento, con pasos de 1, 0.1 y 0.01. Luego demuestra la regla como lo hizo el video con z². Pon tu respuesta en `my_answer` del notebook para comprobarla.
2. En el notebook, sube 0.1 la puntuación de tapete y confirma la bajada de unos 0.07. Luego prueba un empujón más grande y mira cómo la predicción en línea recta se va alejando del valor real.
3. Rehaz la regla del cociente con p = 0.50, todo en papel, y comprueba tu eslabón interno en `my_inner` del notebook.

## Pon a prueba lo aprendido

1. Las pendientes secantes de z² en 3 son 7, 6.1 y 6.01 para pasos de 1, 0.1 y 0.01. ¿Cuál es la derivada, y qué regla la da directamente?
2. Demuestra que la pendiente secante de z² con paso Δ es 2z + Δ. ¿Qué dice eso sobre el 7, el 6.1 y el 6.01?
3. ¿Cuál es la pendiente de la sorpresa, −ln p, en p = 0.30, qué te dice su signo, y qué tan buena es la predicción para p = 0.32?
4. Con g(z) = eᶻ ÷ (eᶻ + R), R = 0.70 y z = ln 0.30, usa la regla del cociente para encontrar g′(z). Luego compruébalo con p(1 − p).
5. La sorpresa de tapete tiene pendiente −0.70 con respecto a la puntuación de tapete. Más o menos, ¿cuánto baja la sorpresa si subes la puntuación 0.1? ¿Por qué falla la predicción para un paso de 1.0?
6. Supón que la probabilidad de tapete fuera 0.50 en lugar de 0.30. ¿Cuánto valen el eslabón externo, el eslabón interno y la pendiente de la sorpresa con respecto a la puntuación de tapete?

<details><summary>Respuestas</summary>

1. 6. La regla de la potencia: d/dz z² = 2z, y 2 × 3 = 6. Las pendientes secantes se acercan a ese valor cuando el paso se encoge.
2. (z + Δ)² = z² + 2zΔ + Δ²; réstale z² para obtener 2zΔ + Δ²; divide entre Δ para obtener 2z + Δ. En z = 3: 7 = 6 + 1, 6.1 = 6 + 0.1, 6.01 = 6 + 0.01. El pedacito extra siempre fue el tamaño del paso, y desaparece cuando el paso se encoge.
3. −1 ÷ 0.30 = −3.33. Negativa: si subes la probabilidad de tapete, su sorpresa baja, unas 3.33 veces más rápido. La predicción 1.204 − 0.02 × 3.33 ≈ 1.137 se queda a solo 0.002 del valor real, −ln 0.32 = 1.139.
4. [eᶻ(eᶻ + R) − eᶻ · eᶻ] ÷ (eᶻ + R)² = R · eᶻ ÷ (eᶻ + R)². Con eᶻ = 0.30 y un denominador de 0.30 + 0.70 = 1: 0.70 × 0.30 ÷ 1² = 0.21. Y p(1 − p) = 0.30 × 0.70 = 0.21. La misma respuesta, de dos formas.
5. Unos 0.1 × 0.70 = 0.070 (la bajada real es 0.069). Para un paso de 1.0 la predicción dice 0.70, pero la bajada real es 0.584: la pendiente es local, y la curva se aparta de la línea recta.
6. Externo: −1 ÷ 0.50 = −2. Interno: 0.50 × 0.50 = 0.25. Multiplica: −2 × 0.25 = −0.50, y el atajo −(1 − p) coincide.

</details>

## Errores comunes

Los tres errores que más detecta el playground, cada uno con la idea correcta.

1. **"La pendiente de la secante de z² es 2z − h, o solo 2z."** (z + h)² − z² es 2zh + h², así que al dividir entre h la pendiente de la secante es exactamente 2z + h: la h extra se suma, no se resta. Con z = 3 y h = 0.1 vale 6.1; solo cuando h se achica se acerca a 2z = 6. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#slope&m=4)
2. **"La predicción en línea recta de la sorpresa falló, así que la pendiente debe estar mal."** La pendiente −1 ÷ 0.50 = −2 es correcta en 0.50. El paso de 0.50 a 0.90 es demasiado grande para ella: la pendiente es un dato local (de 0.30 a 0.32 la predicción da 1.137 contra 1.139 real). [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#surprisal&m=5)
3. **"En una cadena se suman las pendientes."** Cada eslabón escala el empujón, así que las escalas se multiplican. Para g(z) = 3z y f(u) = u² en z = 1 la pendiente es 6 × 3 = 18, no 6 + 3 = 9. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/05/playground.html#graph&m=3)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, ["The paradox of the derivative"](https://www.3blue1brown.com/lessons/derivatives) y ["Visualizing the chain rule and product rule"](https://www.3blue1brown.com/lessons/chain-rule-and-product-rule), *Essence of calculus*.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), [capítulo 4](https://www.deeplearningbook.org/contents/numerical.html), §4.3 (la derivada y la regla del cambio pequeño).
- OpenStax, [*Calculus Volume 1*](https://openstax.org/books/calculus-volume-1/pages/3-introduction), capítulo 3 (derivadas).

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 5".

## Correcciones

Por ahora, ninguna.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 5: Derivadas y la regla de la cadena, a mano. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/_1gPsO11-Ek

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep05,
  author = {Espinoza, Mark D.},
  title  = {Episodio 5: Derivadas y la regla de la cadena, a mano},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/_1gPsO11-Ek}
}
```

</details>

---

**Anterior:** [Episodio 4, Probabilidad, entropía y perplejidad, resueltas a mano](https://youtu.be/eG2uJ_21SJU) · [página del episodio](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/)

**Siguiente:** [Episodio 6, El gradiente y el paso, a mano](https://youtu.be/SQzDj2jtptc) · [página del episodio](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/). Un modelo real tiene millones de números, no uno. Juntamos todas sus pendientes en una sola flecha, damos un paso cuesta abajo y vemos cómo un paso demasiado grande nos manda cuesta arriba, de 3 hasta 19.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
