# Episodio 1 · Qué es realmente un LLM

[![Ver en YouTube, en español](https://img.shields.io/badge/ver-YouTube%20en%20espa%C3%B1ol-red?logo=youtube&logoColor=white)](https://youtu.be/bCpj4ApGjfk) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/01/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20en%20espa%C3%B1ol-lightgrey)](transcripcion/Episodio%2001%20-%20transcripcion.txt)

**Video en español:** [youtu.be/bCpj4ApGjfk](https://youtu.be/bCpj4ApGjfk) · [Versión en inglés de este episodio](https://youtu.be/ZJ4BbrnXBRo) · [Página del episodio en inglés](../../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/)

> Esta es la versión en español (México) de la página del episodio. El video y la transcripción están en español, igual que esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground. Las diapositivas están solo en inglés; los números son los mismos. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 14:01 · **Parte I:** Fundamentos · **Matemáticas:** una ecuación · **Código:** GPT-2 small, corre en una CPU

Le di a un modelo de lenguaje pequeño cinco palabras, "The cat sat on the" ("El gato se sentó en el"), y le pregunté qué sigue. No me contestó con una palabra. Me contestó con una probabilidad para cada uno de sus 50,257 tokens, y "mat" ("tapete") quedó en el lugar 31. El episodio 1 abre la caja: qué es un LLM en tu disco, la única ecuación que calcula, el ciclo que convierte probabilidades en texto, cómo se ajustan las perillas y qué dice la evidencia sobre tres afirmaciones muy comunes.

> **Un aviso sobre el inglés.** Las probabilidades de este episodio las midió GPT-2 small, que usa un tokenizador en inglés. Por eso las palabras del modelo ("floor", "bed", "mat"…) se quedan en inglés, entre comillas, con su traducción al lado. No inventamos salidas del modelo en español. El modelo de juguete de la hoja de ejercicios y del playground es inventado, no es GPT-2, así que sus palabras sí están en español: "El perro corrió hacia el" y luego parque, portón, mercado, mar, veterinario. Sus números son exactamente los mismos que en inglés.

**Práctica y repaso:** [Hoja de ejercicios](worksheet.md) (lápiz y papel, con respuestas) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 1](https://kinvecta.github.io/how-llms-work/es/01/playground.html): tres escenas, *La máquina*, *Escoge y repite* y *Una oración completa*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/01/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 1: La máquina · Escoge y repite · Una oración completa"></a>

## Antes de ver el video

> **Necesitas:** nada. El episodio 1 parte de cero; si sabes sumar y multiplicar, ya puedes empezar. Los episodios siguientes se apoyan unos en otros, así que si entras a la mitad del curso, haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Cada tiempo te lleva a ese momento del video en español. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground interactivo](https://kinvecta.github.io/how-llms-work/es/01/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video (20 capítulos)</summary>

- [0:00 The cat sat on the…](https://youtu.be/bCpj4ApGjfk?t=0) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#machine&m=1)
- [1:43 ¿Qué hay en tu disco?](https://youtu.be/bCpj4ApGjfk?t=103) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#machine&m=6)
- [2:29 Un LLM es una función](https://youtu.be/bCpj4ApGjfk?t=149)
- [2:55 Tokens y vocabulario](https://youtu.be/bCpj4ApGjfk?t=175)
- [3:37 La única ecuación](https://youtu.be/bCpj4ApGjfk?t=217)
- [4:21 Un prefijo que crece](https://youtu.be/bCpj4ApGjfk?t=261) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#machine&m=4)
- [4:48 El ciclo de generación](https://youtu.be/bCpj4ApGjfk?t=288) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#loop&m=1)
- [5:12 Sorteos al azar](https://youtu.be/bCpj4ApGjfk?t=312) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#loop&m=4)
- [5:41 Una oración completa](https://youtu.be/bCpj4ApGjfk?t=341) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#sentence&m=1)
- [6:23 Por qué predecir es difícil](https://youtu.be/bCpj4ApGjfk?t=383)
- [7:30 Cómo se ajustan las perillas](https://youtu.be/bCpj4ApGjfk?t=450)
- [8:04 Postentrenamiento](https://youtu.be/bCpj4ApGjfk?t=484)
- [8:45 Razonamiento e inferencia](https://youtu.be/bCpj4ApGjfk?t=525)
- [9:24 Tres afirmaciones, revisadas](https://youtu.be/bCpj4ApGjfk?t=564) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#machine&m=5)
- [10:12 Othello: un tablero interno](https://youtu.be/bCpj4ApGjfk?t=612)
- [11:01 El contraejemplo del mapa de taxis](https://youtu.be/bCpj4ApGjfk?t=661)
- [11:38 Fluidez y comprensión](https://youtu.be/bCpj4ApGjfk?t=698)
- [12:22 Resumen](https://youtu.be/bCpj4ApGjfk?t=742)
- [12:53 Pausa y piensa](https://youtu.be/bCpj4ApGjfk?t=773)
- [13:29 Siguiente: vectores](https://youtu.be/bCpj4ApGjfk?t=809)

</details>

<sub>Los tiempos siguen la lista de capítulos del video en español.</sub>

## Lo que vas a aprender

- Un LLM, literalmente: un archivo de parámetros aprendidos (θ) más un programa pequeño que los corre
- Los tokens y el vocabulario V
- La única ecuación: p<sub>θ</sub>(x<sub>t</sub> | x<sub>&lt;t</sub>)
- La generación como ciclo: predecir, escoger, agregar, repetir
- Preentrenamiento, postentrenamiento, una etapa más nueva de razonamiento, e inferencia
- Tres afirmaciones revisadas con la evidencia: Othello-GPT, el mapa de taxis y el "loro estocástico"

## La idea en una imagen

<table>
<tr>
<td width="50%" valign="top" align="center">
<img src="../../docs/assets/next-token.gif" width="100%" alt="Animación en inglés: las probabilidades del siguiente token de GPT-2 small para 'The cat sat on the': floor 7.6%, bed 6.5%, couch 5.4% y 'mat' en el lugar 31 con 0.40%">
<br><sub>Una predicción es una probabilidad para cada token. "Mat" ("tapete") es el lugar 31.</sub>
</td>
<td width="50%" valign="top" align="center">
<img src="../../docs/assets/generation-loop.gif" width="100%" alt="Animación en inglés: el ciclo de generación, predecir, escoger, agregar, repetir, que agrega 'floor' y luego un punto a 'The cat sat on the'">
<br><sub>La generación es esa misma ecuación en un ciclo.</sub>
</td>
</tr>
</table>

Los textos de estas animaciones están en inglés porque muestran salidas reales de GPT-2.

## Ideas clave

> **En palabras sencillas.** Imagina una máquina enorme llena de perillas. Le das el texto que llevamos hasta ahora y te regresa una lista larguísima: un número junto a cada pedazo de texto que conoce, que dice qué tan probable es que ese pedazo siga. El entrenamiento ajustó las perillas; correr el modelo solo le da vueltas a la manivela.

<!--fig new:ep01-function-and-dials | El modelo completo en una imagen. Entra el texto que llevamos; sale una probabilidad para cada posible siguiente token. Adentro están las perillas θ: en Llama 2 70B son 70 mil millones de números de 2 bytes cada uno (140 GB), y los corren unas 500 líneas de C. Los 50,257 resultados son el vocabulario de GPT-2 small.-->

- Un LLM es una función. Entra el texto que llevamos hasta ahora; sale una probabilidad para cada posible siguiente token. Los parámetros θ son las perillas dentro de la función: el entrenamiento las ajustó, y usar el modelo solo las lee.
- Todo lo que el modelo "sabe" está en los números, no en el código. Llama 2 70B son unos 140 GB de parámetros y más o menos 500 líneas de C.
- El modelo no ve palabras, ve tokens. Nuestra oración son 11 tokens de GPT-2, con el punto final incluido, tomados de un vocabulario de 50,257.
- Cada vez que el prefijo crece un token, toda la distribución se calcula de nuevo desde cero.
- La predicción es el objetivo; la capacidad es lo que ese objetivo recompensa. Para predecir bien un texto necesitas gramática, hechos, el hilo de una historia y la forma de las preguntas y las respuestas.
- La evidencia apunta para los dos lados. Othello-GPT construyó un tablero que nunca le mostraron; los modelos de taxis predijeron las vueltas a la perfección a partir de un mapa que no existe. La fluidez no prueba que haya pensamiento, pero tampoco prueba que no haya nada.

<details class="deeper"><summary>Para profundizar: puntuaciones, softmax y la suma de 1</summary>

**De puntuaciones a probabilidades.** Primero el modelo calcula una puntuación hⱼ para cada token j de V (el notebook las llama logits) y luego aplica softmax: pⱼ = exp(hⱼ) ÷ Σₖ exp(hₖ). Cada pⱼ es positiva, y las 50,257 suman exactamente 1, que el notebook imprime como 1.0000. El [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) resuelve el softmax a mano, y el [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) calcula la pendiente de la sorpresa de un token respecto a cada puntuación.

</details>

## Los números, medidos

En este episodio no se resuelve nada a mano: todos los números, salvo la suma del tamaño del archivo, se midieron con GPT-2 small, y el notebook los vuelve a medir.

**Después de "The cat sat on the"** ("El gato se sentó en el"; notebook, paso 3). Una probabilidad para cada uno de los 50,257 tokens; juntas suman 1.

> **En palabras sencillas.** Pídele a la máquina que termine "The cat sat on the" y no te regresa una palabra. Te regresa una lista de probabilidades, una para cada uno de sus 50,257 tokens.

| Lugar | Siguiente token | Probabilidad |
|:--:|---|:--:|
| 1 | floor (piso) | 7.6% |
| 2 | bed (cama) | 6.5% |
| 3 | couch (sillón) | 5.4% |
| 4 | ground (suelo) | 5.2% |
| 5 | edge (borde) | 4.8% |
| 31 | **mat** (tapete) | **0.40%** |

**Qué observar:** la lista baja con suavidad, sin picos. El favorito, floor, tiene solo 7.6%, y el quinto, edge, todavía tiene 4.8%. La palabra de nuestra oración, mat, está lejísimos de los primeros lugares: lugar 31.

<details class="deeper"><summary>Para profundizar: de qué dependen estos números</summary>

**De qué dependen.** Los números se midieron con GPT-2 small (Radford et al., 2019; 124M de parámetros según el conteo del paso 1, y 117M en el artículo) con su propio tokenizador, así que otro modelo, otro tokenizador u otro prompt da otros números. Un token lleva pegado su espacio inicial: " mat" y "mat" son entradas distintas de V, y el notebook busca " mat". El lugar es 1 más el número de tokens con una probabilidad mayor que la de mat, y las probabilidades se imprimen redondeadas.

</details>

**El prefijo crece y la distribución se calcula de nuevo** (notebook, paso 4). Los tokens se quedan en inglés.

> **En palabras sencillas.** Cada vez que se agrega un token, la máquina lee el texto más largo y llena una lista de probabilidades completamente nueva. Por eso el modelo puede estar 22% seguro de la siguiente palabra en un punto de la oración y 45% seguro en otro.

| Prefijo | Siguiente token en nuestra oración | Probabilidad (lugar) |
|---|---|:--:|
| The cat sat | on | 22% (1) |
| The cat sat on | the | 45% (1) |
| The cat sat on the mat because | it | 22% (1) |
| The cat sat on the mat because it | was | 32% (1) |

**Qué observar:** la palabra de nuestra oración es la favorita del modelo en todas las filas, y aun así su probabilidad va de 22% a 45% conforme crece el prefijo. No todos los pasos son así: después de "The cat sat on the", mat es solo el lugar 31 (la tabla de arriba).

<!--fig new:ep01-prefix-grows | Los mismos cuatro prefijos de la tabla, cada uno con sus tres tokens más probables. El dorado marca la palabra que usa nuestra oración después, que es el lugar 1 en todos; didn es la primera parte de didn't en GPT-2; cada prefijo tiene su propia distribución, con palabras y alturas distintas. Porcentajes enteros medidos con GPT-2 small (notebook, paso 4).-->

**El ciclo, tomando siempre el token más probable** (paso 5): "The cat sat on the floor, and the cat was still asleep." En español: "El gato se sentó en el piso, y el gato seguía dormido."

> **En palabras sencillas.** Escribir es un juego pequeño que se juega una y otra vez: lee el texto que llevas, saca la lista de probabilidades, escoge una entrada, anótala y vuelve a empezar. Un chatbot "escribiendo" su respuesta es ese juego corriendo muy rápido.

**La oración completa, con la regla de la cadena** (paso 7): multiplica las probabilidades de los diez tokens después de "The" y obtienes alrededor de 1.5 × 10⁻¹⁷.

> **En palabras sencillas.** Para medir qué tan probable es una oración completa, revísala token por token: dado todo lo que hay antes de este token, ¿qué tan probable era? Luego multiplica esas diez probabilidades en un solo número para la oración.

<!--fig new:ep01-chain-of-factors | Los diez factores detrás de 1.5 × 10⁻¹⁷. Cada fila es una predicción del siguiente token: las celdas de acero son los tokens que ya se leyeron (el prefijo) y la celda dorada es el token que se predice. "The" no tiene factor porque el notebook no pone nada antes, así que 11 tokens dan 10 factores.-->

<details class="deeper"><summary>Para profundizar: la regla de la cadena es exacta</summary>

**Exacta, y se usa en el entrenamiento.** Para cualquier secuencia, p<sub>θ</sub>(x₁, …, x<sub>T</sub>) = p<sub>θ</sub>(x₁) · p<sub>θ</sub>(x₂ | x₁) · … · p<sub>θ</sub>(x<sub>T</sub> | x<sub>&lt;T</sub>), sin suponer independencia (el [episodio 8](../Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/) usa este producto como la verosimilitud). Aquí el notebook no pone ningún token de inicio, así que GPT-2 no da predicción para el primer token, y 1.5 × 10⁻¹⁷ es la probabilidad de los diez tokens después de "The", dado "The". Una sola pasada sobre los 11 tokens devuelve los diez factores a la vez. El software suma logaritmos en lugar de multiplicar, para evitar el subdesbordamiento (underflow); el [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) muestra por qué el producto se encoge, y el [episodio 8](../Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/) muestra cómo se redondea a cero y convierte la suma en la pérdida del entrenamiento.

</details>

**El tamaño del archivo** (paso 1): 70 mil millones de parámetros × 2 bytes cada uno = 140 GB.

## Términos clave

| Término | Significado |
|---|---|
| Modelo de lenguaje grande (LLM) | Una función aprendida que va del texto que llevamos a una probabilidad para cada posible siguiente token, más el código que la corre |
| Parámetros, θ | Los números aprendidos dentro del modelo (las "perillas"). Los fija el entrenamiento y quedan fijos mientras usas el modelo |
| Token | Un pedazo de texto, normalmente una palabra o parte de una palabra, muchas veces con el espacio pegado al principio |
| Vocabulario, V | Todos los tokens que el modelo puede producir. 50,257 en GPT-2 |
| Prefijo, x<sub>&lt;t</sub> | Todos los tokens antes de la posición t |
| p<sub>θ</sub>(x<sub>t</sub> \| x<sub>&lt;t</sub>) | La probabilidad que da el modelo para el siguiente token, dado el prefijo |
| Muestreo, x<sub>t</sub> ~ p<sub>θ</sub> | Sacar el siguiente token al azar, en proporción a su probabilidad (un "sorteo") |
| Decodificación voraz (greedy) | Escoger siempre el token más probable |
| Preentrenamiento | Aprender a predecir el siguiente token sobre un corpus muy grande; el propio texto trae sus respuestas |
| Postentrenamiento | Adaptar un modelo preentrenado para que siga instrucciones, por ejemplo con respuestas escritas y ordenadas por personas |
| Inferencia | Correr el modelo ya entrenado para generar texto |

<!--fig new:ep01-stages | Cómo se ajustan las perillas. El preentrenamiento, el postentrenamiento y la etapa más nueva de razonamiento cambian θ; la inferencia solo lo lee. Los números salen del informe de investigación (artículos de InstructGPT y DeepSeek-R1).-->

<details class="deeper"><summary>Para profundizar: tres etapas, un mismo juego de perillas</summary>

El preentrenamiento predice el siguiente token en cada posición de un corpus grande; el propio texto trae sus respuestas (episodios 7 al 19, más el 28). En la plantilla de InstructGPT (Ouyang et al., 2022), unas 40 personas escribieron respuestas para unos 13,000 prompts; luego ordenaron de 4 a 9 respuestas del modelo por prompt para entrenar un modelo de recompensa, y el modelo practicó contra él con unos 31,000 prompts más (episodio 31). La etapa más nueva de razonamiento premia respuestas que se pueden comprobar: el pass@1 de DeepSeek-R1-Zero en AIME 2024 subió de 15.6% a 71.0% solo con esa etapa (DeepSeek-AI, 2025, arXiv v1; la versión revisada reporta 77.9%), un resultado de 2025, no una receta universal. Muestreo: episodio 26 ([temario del curso, en inglés](../../course/)).

</details>

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) carga GPT-2 small y reproduce cada número del episodio, con un `assert` en cada uno. En Colab elige *Runtime → Run all* (si tu Colab está en español: *Entorno de ejecución → Ejecutar todo*); tarda más o menos un minuto en una CPU.

| Paso | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | Número de parámetros y tamaño del archivo | 124 millones de parámetros; 70 mil millones × 2 bytes = 140 GB |
| 2 | Tokeniza la oración que nos acompaña en todo el curso | 11 tokens, V = 50,257 |
| 3 | Probabilidades del siguiente token, con una gráfica | floor 7.6%, "mat" en el lugar 31 con 0.40% |
| 4 | El prefijo crece | on 22%, the 45%, it 22%, was 32% |
| 5 | El ciclo de generación, a mano | "The cat sat on the floor, and the cat was still asleep." |
| 6 | Sorteos al azar desde el mismo prompt | texto distinto con cada semilla (seed) |
| 7 | Una oración completa con la regla de la cadena | alrededor de 10⁻¹⁷ |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 01 - Qué es realmente un LLM/notebook.ipynb"
# PASS  es/Episodio 01 - Qué es realmente un LLM/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. En la celda **Pruébalo tú** del notebook, cambia `my_prompt` por algo cuya respuesta conozcas ("The capital of Texas is", es decir, "La capital de Texas es"). ¿En qué lugar queda la respuesta correcta? ¿Qué te dice eso de un modelo de 2019 con 124 millones de parámetros?
2. Cambia la semilla (seed) del paso 6 cinco veces. ¿Cuántas segundas palabras distintas te salen después de "The cat sat on the"?
3. Escoge cualquier oración y corre el paso 7 con ella: cambia `sentence` en el paso 2 y vuelve a correr el paso 2 y el paso 7. Las líneas `assert` revisan la oración del video, así que el paso 2 va a terminar con un `AssertionError` debajo de los valores impresos, y el paso 7 también puede. Es lo esperado. ¿Qué token tiene la probabilidad más baja, y por qué crees que pasa eso?

## Pon a prueba lo aprendido

1. ¿Qué entrega exactamente un LLM en cada paso?
2. ¿Dónde vive el "conocimiento" de un modelo: en el código o en los parámetros?
3. ¿Por qué "mat" ("tapete") sale en el lugar 31 y no en el 1, y qué dice eso sobre la afirmación de que es una "base de datos"?
4. ¿Qué cambia entre la decodificación voraz y el muestreo?
5. ¿Qué encontró la sonda de Othello, y qué encontró el estudio de los taxis?
6. Si un modelo se entrena solo para predecir el siguiente token, ¿por qué aun así podría aprender a responder preguntas?

<details><summary>Respuestas</summary>

1. Una probabilidad para cada token de su vocabulario (50,257 números en GPT-2), dado el prefijo. Después, la generación escoge uno.
2. En los parámetros. El código que los corre es pequeño (unas 500 líneas de C en Llama 2).
3. El modelo calcula una distribución a partir de patrones que aprendió; no recupera oraciones guardadas. Si la oración se hubiera buscado en algún lado, "mat" habría salido primero.
4. La decodificación voraz siempre toma el token más probable, así que el resultado es el mismo cada vez. El muestreo saca al azar en proporción a las probabilidades, así que varía.
5. Othello: el estado del tablero se puede leer de las activaciones del modelo (1.7% de error contra alrededor de 26% en una red sin entrenar), aunque solo se entrenó con listas de jugadas. Taxis: la predicción de la siguiente vuelta fue casi perfecta, pero el mapa que implica era incoherente y se rompía con pequeños desvíos.
6. El texto está lleno de preguntas seguidas de respuestas. La forma más barata de predecir lo que viene después de una pregunta, a lo largo de millones de ellas, es aprender la estructura que produce buenas respuestas.

</details>

## Errores comunes

Los tres errores que más detecta el playground, cada uno con la idea correcta.

1. **"El modelo debería decir tapete: es la palabra de nuestra oración."** GPT-2 small asigna una puntuación a cada token solo a partir del prefijo, y en ese punto todavía no ha visto "mat" (tapete). "Floor" (piso) saca 7.6%; "mat" saca 0.40%, lugar 31. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#machine&m=1)
2. **"Busca la oración en una lista guardada."** Si lo hiciera, "mat" saldría primero. El modelo calcula una probabilidad para cada uno de sus 50,257 tokens a partir de patrones que aprendió; no guarda oraciones para consultar. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#machine&m=5)
3. **"Una probabilidad de 1.5 × 10⁻¹⁷ para una oración significa que algo salió mal."** No hay ningún error. Una oración es una entre un número astronómico de oraciones posibles, y sus diez factores, casi todos muy por debajo de 0.3, multiplicados dan algo diminuto. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/01/playground.html#sentence&m=1)

## Para seguir leyendo

Los títulos de las fuentes están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, ["Large Language Models explained briefly"](https://www.youtube.com/watch?v=LPZh9BOjkQs) (video).
- Karpathy, ["Intro to Large Language Models"](https://www.youtube.com/watch?v=zjkBMFhNj_g) (charla, 2023): el archivo de 140 GB y las 500 líneas de C.
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): GPT-2 small en tu navegador.

**Para profundizar (intermedio)**

- Jurafsky y Martin, [*Speech and Language Processing*, borrador de la 3.ª edición](https://web.stanford.edu/~jurafsky/slp3/): capítulo 3, [N-gram Language Models](https://web.stanford.edu/~jurafsky/slp3/3.pdf), y los capítulos posteriores sobre transformers y modelos de lenguaje grandes.
- Radford et al., ["Language Models are Unsupervised Multitask Learners"](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) (OpenAI, 2019): GPT-2, el modelo que se mide en este episodio.

**Los artículos**

- Li et al., ["Emergent World Representations"](https://arxiv.org/abs/2210.13382), arXiv:2210.13382 (Othello-GPT).
- Vafa et al., ["Evaluating the World Model Implicit in a Generative Model"](https://arxiv.org/abs/2406.03689), arXiv:2406.03689 (el mapa de taxis).
- Bender, Gebru, McMillan-Major y Mitchell, ["On the Dangers of Stochastic Parrots"](https://doi.org/10.1145/3442188.3445922), FAccT 2021.
- Ouyang et al., ["Training language models to follow instructions with human feedback"](https://arxiv.org/abs/2203.02155), arXiv:2203.02155.

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 1".

## Correcciones

- Numeración: el video se grabó cuando el curso estaba planeado en 30 episodios; ahora son 35. Donde dice "los próximos 29 episodios", léase 34; el preentrenamiento, "los episodios 6 al 14, más el 23", es ahora los episodios 7 al 19, más el 28; el postentrenamiento, "el episodio 26", es el episodio 31; y la memorización, "el episodio 29", es el episodio 34. La [transcripción](transcripcion/Episodio%2001%20-%20transcripcion.txt) marca cada uno.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 1: Qué es realmente un LLM. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/bCpj4ApGjfk

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep01,
  author = {Espinoza, Mark D.},
  title  = {Episodio 1: Qué es realmente un LLM},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/bCpj4ApGjfk}
}
```

</details>

---

**Anterior:** [Tráiler de la serie animada](https://youtu.be/k53jY7kW7eA)

**Siguiente:** [Episodio 2, Vectores: cómo decide un modelo que dos palabras se parecen](https://youtu.be/-x8oTuH07MQ) · [página del episodio](../Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/). La palabra "gato" como una lista de números, y por qué "cerca en el espacio" puede significar "parecido en significado".

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
