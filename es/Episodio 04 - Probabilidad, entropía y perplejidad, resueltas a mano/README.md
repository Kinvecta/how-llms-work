# Episodio 4 · Probabilidad, entropía y perplejidad, resueltas a mano

[![Ver en YouTube](https://img.shields.io/badge/ver-YouTube%20en%20espa%C3%B1ol-red?logo=youtube&logoColor=white)](https://youtu.be/eG2uJ_21SJU) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/04/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20en%20espa%C3%B1ol-lightgrey)](transcripcion/Episodio%2004%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/0p3KPutSE9c)

**Video en español:** [youtu.be/eG2uJ_21SJU](https://youtu.be/eG2uJ_21SJU) · [Versión en inglés de este episodio](https://youtu.be/WAzPH6pRwUc) · [Página del episodio en inglés](../../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/)

> **Un aviso sobre el inglés.** El video y la transcripción de este episodio están en español. Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground también. Las diapositivas solo existen en inglés. Las palabras de juguete se tradujeron (*mat* = tapete, *floor* = piso, *sofa* = sofá, *other* = otro), y los números son exactamente los mismos. Las probabilidades de GPT-2 ("on" 0.22, "the" 0.45…) se midieron sobre la oración en inglés, así que esos tokens se quedan en inglés. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 21:44 · **Parte I:** Fundamentos · **Matemáticas:** softmax, −Σ p ln p, e a la sorpresa promedio · **Código:** NumPy y matplotlib, corre en cualquier lado

Dos modelos terminan "El gato se sentó en el…". Uno dice: tapete 30%, piso 20%, sofá 15%. El otro dice: sofá 97%. Los dos tienen una barra más alta, pero uno está mucho más seguro de sí mismo. En 1948, Claude Shannon definió el número que mide qué tan seguro está un modelo, y a los modelos de lenguaje todavía se les califica con él. El episodio 4 resuelve cada paso a mano: la regla de la cadena con las probabilidades reales de GPT-2, el softmax cuatro veces con cada exponencial escrita, la entropía término por término para tres modelos, y la perplejidad para un token, dos tokens y una frase completa. Y luego el mito: un modelo puede estar 97% seguro y aun así sacar una perplejidad de 100.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, con respuestas) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 4](https://kinvecta.github.io/how-llms-work/es/04/playground.html): cuatro escenas, *Softmax*, *Sorpresa y entropía*, *Perplejidad* y *Saca al azar*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/04/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 4: Softmax · Sorpresa y entropía · Perplejidad · Saca al azar"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 1](../Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/) (una probabilidad para cada token siguiente), el [episodio 3](../Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/) (la salida de una capa, h = Wu + β) y saber qué es un logaritmo natural. ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Cada tiempo te lleva a ese momento del video en español. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/04/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video (29 capítulos)</summary>

- [0:00](https://youtu.be/eG2uJ_21SJU?t=0) Intro, y luego: dos modelos, ¿cuál está más seguro?
- [0:43](https://youtu.be/eG2uJ_21SJU?t=43) Un número para la incertidumbre
- [1:11](https://youtu.be/eG2uJ_21SJU?t=71) Cuatro partes
- [1:51](https://youtu.be/eG2uJ_21SJU?t=111) Probabilidad: números que suman uno
- [2:32](https://youtu.be/eG2uJ_21SJU?t=152) La regla de la cadena: una frase es un producto
- [3:03](https://youtu.be/eG2uJ_21SJU?t=183) A mano: multiplica dos factores reales
- [3:45](https://youtu.be/eG2uJ_21SJU?t=225) Por qué usamos logaritmos
- [4:17](https://youtu.be/eG2uJ_21SJU?t=257) Las puntuaciones no son probabilidades
- [4:38](https://youtu.be/eG2uJ_21SJU?t=278) Softmax: exponencia y luego divide
- [5:12](https://youtu.be/eG2uJ_21SJU?t=312) A mano: softmax de (0, 1, 2) · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#softmax&m=1)
- [6:35](https://youtu.be/eG2uJ_21SJU?t=395) La prueba del desplazamiento: suma 5 a cada puntuación · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#softmax&m=2)
- [7:13](https://youtu.be/eG2uJ_21SJU?t=433) Cómo lo hace el código real · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#softmax&m=6)
- [7:50](https://youtu.be/eG2uJ_21SJU?t=470) Softmax de ln p devuelve p
- [8:40](https://youtu.be/eG2uJ_21SJU?t=520) Sorpresa: lo raro sorprende
- [9:30](https://youtu.be/eG2uJ_21SJU?t=570) Nats y bits · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#entropy&m=5)
- [10:03](https://youtu.be/eG2uJ_21SJU?t=603) Entropía: sorpresa promedio · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#entropy&m=2)
- [10:37](https://youtu.be/eG2uJ_21SJU?t=637) A mano: la entropía de tres modelos · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#entropy&m=1)
- [12:55](https://youtu.be/eG2uJ_21SJU?t=775) La cubeta agrupada · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#entropy&m=7)
- [13:25](https://youtu.be/eG2uJ_21SJU?t=805) El pronóstico del clima
- [14:08](https://youtu.be/eG2uJ_21SJU?t=848) Entropía cruzada: modelo contra objetivo
- [14:55](https://youtu.be/eG2uJ_21SJU?t=895) A mano: perplejidad de un token · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=1)
- [15:39](https://youtu.be/eG2uJ_21SJU?t=939) Perplejidad: e a la sorpresa promedio
- [16:05](https://youtu.be/eG2uJ_21SJU?t=965) A mano: GPT-2 con "on the" · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=4)
- [16:47](https://youtu.be/eG2uJ_21SJU?t=1007) La frase completa: perplejidad 48 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=5)
- [17:25](https://youtu.be/eG2uJ_21SJU?t=1045) Mito: ¿perplejidad = número de opciones? · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=7)
- [18:54](https://youtu.be/eG2uJ_21SJU?t=1134) Resumen
- [19:24](https://youtu.be/eG2uJ_21SJU?t=1164) Una pregunta, y la respuesta
- [20:24](https://youtu.be/eG2uJ_21SJU?t=1224) Inténtalo esta semana
- [21:01](https://youtu.be/eG2uJ_21SJU?t=1261) Siguiente: derivadas y la regla de la cadena

</details>

<sub>Los tiempos siguen la lista de capítulos del video en español.</sub>

## Lo que vas a aprender

- Qué es una distribución de probabilidad, y cómo la regla de la cadena convierte una oración en un producto de probabilidades del siguiente token
- Por qué esos productos se achican tan rápido (≈ 1.5 × 10⁻¹⁷ para nuestra oración en GPT-2 small), y por qué pasamos a logaritmos
- El softmax a mano: exponenciar, sumar, dividir; por qué sumar el mismo número a todas las puntuaciones no cambia nada; y la forma estable que usa el código real
- La sorpresa, −ln p, en nats y en bits
- La entropía como sorpresa promedio, resuelta para cuatro resultados iguales, el modelo A (un modelo de juguete de cuatro palabras, inventado para este episodio) y un modelo seguro
- La entropía cruzada, la divergencia KL, y por qué un modelo puede empatar la entropía del objetivo pero nunca superarla
- La perplejidad: 1/p para un token, ≈ 3.2 para dos tokens de GPT-2, ≈ 48 para toda la oración
- Por qué "la perplejidad es el número de opciones" es exacto solo para una distribución uniforme, y por qué estar seguro no es estar en lo correcto

## Ideas clave

> **En palabras sencillas.** Piensa en el pronóstico del clima del video: un meteorólogo dice 97% de lluvia y otro les da a cuatro tipos de clima un cuarto a cada uno. La probabilidad es cómo reparte un meteorólogo un todo entre los resultados, y la sorpresa es qué tanto te sobresalta que ocurra uno, más mientras menos probable era. La entropía es el sobresalto que un meteorólogo espera en promedio; la perplejidad toma el sobresalto promedio con lo que de verdad pasó y lo vuelve "más o menos tantas opciones igual de probables", así que un meteorólogo muy seguro todavía puede salir mal calificado.

<!--fig new:ep04-chain-slices | La regla de la cadena dibujada a escala. Después de "The cat sat", el factor 0.22 se queda con una rebanada de 0.22 de toda la probabilidad, y el factor 0.45 se queda con 0.45 de esa rebanada, 0.099 en total. Los otros seis factores dejan unos 2 × 10⁻¹⁰ de ella, demasiado delgado para dibujarlo; los diez factores, con "cat" y "sat" incluidos, le dan a la oración 1.5 × 10⁻¹⁷. Sus logaritmos se suman.-->

- Una distribución le da a cada resultado un número de 0 a 1, y los números suman 1. La distribución de un modelo de lenguaje es condicional: el siguiente token, dado el prefijo.
- La regla de la cadena: P(x₁, …, xₙ) = Π p(xₜ | x<ₜ). Cada factor es menor que 1, así que los textos largos tienen probabilidades diminutas; los logaritmos convierten el producto en una suma.
- Softmax(h)ᵢ = exp(hᵢ) / Σⱼ exp(hⱼ). Las salidas son positivas, suman 1 y conservan el orden de las puntuaciones. Solo importan las diferencias entre puntuaciones, así que el código real resta primero la puntuación más grande.
- La sorpresa es −ln p (nats) o −log₂ p (bits). Los resultados raros sorprenden más; un resultado seguro no sorprende nada.
- La entropía H(p) = −Σ pᵢ ln pᵢ es la sorpresa promedio. Vale 0 cuando un resultado es seguro y es la más grande (ln c) cuando c resultados son igual de probables.
- Entropía cruzada H(q, p) = H(q) + D_KL(q ‖ p) ≥ H(q). La perplejidad es e a la sorpresa promedio de los tokens que el modelo de verdad vio: uno entre la media geométrica de sus probabilidades.
- La perplejidad dice qué tan sorprendido está un modelo por el texto. No dice si el modelo tiene razón, y solo se puede comparar entre vocabularios idénticos.

<details class="deeper"><summary>Para profundizar: la regla de la cadena no necesita independencia</summary>

**La regla de la cadena es exacta.** Para cualquier distribución, P(x₁, …, xₙ) = Π p(xₜ | x<ₜ) (Goodfellow, Bengio y Courville, ec. 3.6; Jurafsky y Martin, ec. 3.4). Cada token se condiciona a todo lo que lo precede, así que no se supone ninguna independencia y el producto es exacto, no una aproximación. El primer factor tiene un prefijo vacío, y sin token de inicio el modelo no lo califica: nuestra oración tiene 11 tokens de GPT-2 ([episodio 1](../Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/)), pero 10 factores calificados, y "The" no tiene ninguno. El episodio 14 arma sus ejemplos de entrenamiento de la misma manera. El nombre es el mismo que el de la regla de la cadena del cálculo del [episodio 5](../Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/), que es otra regla distinta.

</details>

## Resuelto a mano

**Softmax de h = (0, 1, 2).**

<sub>Mira esta parte: [5:12 A mano: softmax de (0, 1, 2)](https://youtu.be/eG2uJ_21SJU?t=312) · [6:35 La prueba del desplazamiento: suma 5 a cada puntuación](https://youtu.be/eG2uJ_21SJU?t=395) · [7:13 Cómo lo hace el código real](https://youtu.be/eG2uJ_21SJU?t=433)</sub>

> **En palabras sencillas.** La última capa de un modelo entrega puntuaciones crudas, que pueden ser de cualquier tamaño y de cualquier signo. El softmax las convierte en porciones de un todo: elevar e a cada puntuación vuelve positivo cada número y deja arriba la puntuación más grande, y dividir entre el total hace que las porciones sumen 1.

| Paso | Cuenta | Resultado |
|---|---|---|
| Exponenciar | e⁰ = 1 · e¹ = 2.718 · e² = 7.389 | |
| Sumar | 1 + 2.718 = 3.718; 3.718 + 7.389 | **11.107** |
| Dividir | 1 ÷ 11.107 · 2.718 ÷ 11.107 · 7.389 ÷ 11.107 | **0.090 · 0.245 · 0.665** |
| Desplazar +5 | e⁵ = 148.4 · e⁶ = 403.4 · e⁷ = 1096.6; suma 1648.5 | los mismos tres números |
| Forma estable, −2 | e⁻² = 0.135 · e⁻¹ = 0.368 · e⁰ = 1; suma 1.503 | los mismos tres números |

**Qué observar:** cada probabilidad es su propia exponencial entre el mismo total, así que las tres tienen que sumar 1 (0.090 + 0.245 + 0.665 = 1.000), y la puntuación más grande se queda con la porción más grande.

<!--fig ep04:softmax | El softmax de (0, 1, 2), panel por panel: las puntuaciones 0, 1, 2; sus exponenciales 1, 2.718 y 7.389, que suman 11.107; y cada una dividida entre esa suma, 0.090, 0.245 y 0.665, que suman 1.-->

<details class="deeper"><summary>Para profundizar: el softmax en general</summary>

**El softmax en general.** Con dos o más puntuaciones finitas h = Wu + β (la salida de la capa del [episodio 3](../Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/)), cada salida queda estrictamente entre 0 y 1, así que el softmax nunca dice "imposible" ni "seguro" (fórmula: Goodfellow, Bengio y Courville, ec. 6.29). Es un arg máx suave: la puntuación más grande se lleva la porción más grande, no todo. Si le das ln p (para una p sin ceros), te devuelve p exacta, porque exp(ln p) = p y las p suman 1. El [episodio 5](../Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/) lleva la regla de la cadena a través de este softmax, y el [episodio 6](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) escribe la pendiente de cada puntuación: la probabilidad menos su objetivo.

</details>

**Entropía, término por término** (probabilidad × sorpresa; el modelo A es una distribución de juguete que se presenta en este episodio, no los números medidos de GPT-2 del episodio 1, donde "floor" tiene 7.6% y "mat" tiene 0.40%, lugar 31).

<sub>Mira esta parte: [10:37 A mano: la entropía de tres modelos](https://youtu.be/eG2uJ_21SJU?t=637)</sub>

> **En palabras sencillas.** La sorpresa es qué tanto te sobresalta que aparezca una palabra, y mientras más rara la palabra, mayor el sobresalto. La entropía es tu sobresalto promedio, y el de cada palabra cuenta tantas veces como esa palabra ocurre. Cada fila de abajo suma esos sobresaltos contados.

| Modelo | Términos | H (nats) | H (bits) |
|---|---|---|---|
| Cuatro resultados iguales | 4 × (0.25 × 1.386 = 0.347) | **1.386** | 2 |
| Modelo A: tapete 0.30, piso 0.20, sofá 0.15, otro 0.35 | 0.361 + 0.322 + 0.285 + 0.367 | **1.335** | 1.93 |
| Modelo B: sofá 0.97, los demás 0.01 | 0.030 + 3 × 0.046 | **≈ 0.17** | 0.24 |

**Qué observar:** las probabilidades del modelo A no son iguales (de 0.15 a 0.35), así que su total queda un poco por debajo del 1.386 de los cuatro iguales; en palabras del video: "porque las barras no son iguales". En el modelo B la palabra segura aporta solo 0.030, y las tres raras aportan 0.138 de su ≈ 0.17.

<!--fig new:ep04-entropy-terms | Izquierda (arriba en un celular): la curva de sorpresa −ln p. Una palabra rara queda arriba (el 0.01 del modelo B, en 4.605), una probable queda abajo (el 0.97 del modelo B, en 0.030). Derecha (abajo): el término p × (−ln p) de cada palabra, puestos uno tras otro; el largo de la barra es la entropía.-->

<details class="deeper"><summary>Para profundizar: la entropía de Shannon y sus unidades</summary>

**La entropía de Shannon y sus unidades.** Shannon (1948) escribió H = −K Σ pᵢ log pᵢ, donde la constante K "solo equivale a elegir una unidad de medida" (en el original: "merely amounts to a choice of a unit of measure"): los logaritmos base 2 dan bits y los naturales dan nats. H nunca es negativa, porque ln p ≤ 0 para p ≤ 1, y se anula solo cuando un resultado es seguro. Un solo término p × (−ln p) es chico para una palabra casi segura y para una muy rara; su valor máximo posible es 1/e ≈ 0.368, en p = 1/e, y el "otro" del modelo A (0.35, término 0.367) queda casi en esa cima.

</details>

**Perplejidad.**

<sub>Mira esta parte: [14:55 A mano: perplejidad de un token](https://youtu.be/eG2uJ_21SJU?t=895) · [16:05 A mano: GPT-2 con "on the"](https://youtu.be/eG2uJ_21SJU?t=965) · [16:47 La frase completa: perplejidad 48](https://youtu.be/eG2uJ_21SJU?t=1007)</sub>

> **En palabras sencillas.** La perplejidad toma el sobresalto promedio de las palabras que de verdad llegaron y lo vuelve a convertir en un número de opciones: 48 significa que el modelo estuvo, en promedio, tan sorprendido como si en cada paso escogiera entre unas 48 palabras igual de probables. Cada fila de abajo aplica la misma receta a otro texto.

| Texto | Sorpresa promedio | Perplejidad |
|---|---|---|
| Un token, "tapete" con el modelo A | −ln 0.30 = 1.204 nats | e^1.204 = **3.33** = 1 ÷ 0.30 |
| Dos tokens, GPT-2 small: "on" 0.22, "the" 0.45 | (1.51 + 0.80) ÷ 2 = 1.16 nats | ≈ **3.2** = 1 ÷ √0.099 |
| Oración completa, GPT-2 small, 10 tokens | 3.88 nats | ≈ **48** |
| "tapete" con el modelo B (0.01) | 4.605 nats | **100** |

Las probabilidades de GPT-2 small se midieron en el [notebook del episodio 1](../Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb).

**Qué observar:** con un solo token, el promedio es simplemente la sorpresa de ese token, así que su perplejidad es 1 ÷ p. Con dos tokens, promedia las sorpresas antes de elevar e: e^1.16 ≈ 3.2 es 1 ÷ √0.099, uno entre la media geométrica de 0.22 y 0.45, no el promedio simple de 1 ÷ 0.22 y 1 ÷ 0.45 (3.38).

<!--fig new:ep04-perplexity-rows | La perplejidad es e elevado a la sorpresa promedio, así que es una curva, PP = eˣ. Las cuatro filas de la tabla quedan sobre ella: 1.204 nats da 3.33, 1.16 da unos 3.2, 3.88 da unos 48, 4.605 da 100. Un pequeño aumento en la sorpresa promedio multiplica la perplejidad: pasar de 3.88 a 4.605 nats, un aumento de 0.73, la duplica más o menos.-->

<details class="deeper"><summary>Para profundizar: la entropía cruzada y la divergencia KL</summary>

**La entropía cruzada y la divergencia KL.** Escribe q para lo que de verdad pasa y p para el modelo. La entropía cruzada H(q, p) = −Σ qᵢ ln pᵢ se separa en H(q) + D_KL(q ‖ p), y D_KL nunca es negativa y es cero solo cuando p = q (Goodfellow, Bengio y Courville, §3.13; MacKay, ec. 2.46). Así que un modelo puede empatar la entropía del objetivo, pero no superarla. El [episodio 7](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) arma la pérdida de entrenamiento a partir de esta entropía cruzada. La perplejidad sobre un texto es e elevado a esta entropía cruzada, así que, en esperanza, no puede bajar de e^H(q) (Jurafsky y Martin, ecs. 3.14, 3.42).

</details>

## Términos clave

| Término | Significado |
|---|---|
| Distribución de probabilidad | Un número de 0 a 1 para cada resultado; juntos suman 1 |
| Probabilidad condicional, p(xₜ \| x<ₜ) | La distribución del siguiente token, dado el prefijo |
| Regla de la cadena de la probabilidad | P(x₁, …, xₙ) = Π p(xₜ \| x<ₜ) |
| Vector de puntuaciones, h | La salida de la última capa, un número por cada token del vocabulario (la h = Wu + β del episodio 3) |
| Softmax | exp(hᵢ) / Σⱼ exp(hⱼ): convierte cualquier lista de puntuaciones en una distribución |
| Softmax estable | Resta primero la puntuación más grande; misma respuesta, sin desbordamiento |
| Sorpresa (surprisal) | −ln p (nats) o −log₂ p (bits) |
| Entropía, H(p) | −Σ pᵢ ln pᵢ: la sorpresa promedio de una distribución |
| Entropía cruzada, H(q, p) | −Σ qᵢ ln pᵢ: la sorpresa medida con las probabilidades del modelo, promediada sobre lo que de verdad pasa |
| Divergencia KL, D_KL(q ‖ p) | H(q, p) − H(q); nunca es negativa, y es cero solo cuando p = q |
| Perplejidad | e a la entropía cruzada promedio por token del texto observado; 2^H en bits |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de ejercicios, grafica las distribuciones y comprueba cada valor con un `assert`. No descarga ningún modelo; corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | La distribución suma 1; la regla de la cadena con los factores de GPT-2; el producto que se achica (gráfica) | 1.00 · 0.099 · ≈ 1.5 × 10⁻¹⁷ |
| 2 | `softmax_by_hand` para (0, 1, 2), +5 y −2; softmax ingenuo contra estable en (1000, 1001, 1002); de ln p de vuelta a p | 0.090, 0.245, 0.665 |
| 3 | La sorpresa en nats y bits; `entropy_by_hand` para tres modelos; entropía contra dispersión (gráfica); la cubeta agrupada | 1.386 · 1.335 · 0.17 |
| 4 | Perplejidad de un token; la entropía cruzada ≥ la entropía; dos tokens de GPT-2 y la oración completa (gráfica) | 3.33 · ≈ 3.2 · ≈ 48 |
| 5 | Estar seguro no es estar en lo correcto; la pregunta de comprobación | 0.17 nats, perplejidad 100 |
| 6 | Pruébalo tú: tus propias puntuaciones y tu propia distribución, con autocomprobaciones | tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 04 - Probabilidad, entropía y perplejidad, resueltas a mano/notebook.ipynb"
# PASS  es/Episodio 04 - Probabilidad, entropía y perplejidad, resueltas a mano/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. Escoge tres puntuaciones tuyas y aplícales el softmax a mano. Luego súmale 10 a cada una y hazlo otra vez. Pon tu respuesta en `my_answer` del notebook para comprobarla.
2. En el notebook, vuelve más parejas las cuatro probabilidades de `my_dist` y mira cómo la entropía sube hacia ln 4 = 1.39 nats.
3. Calcula por tu cuenta la perplejidad de 48 de la oración a partir de sus diez probabilidades por token (están en la celda Setup del notebook, en el diccionario llamado `gpt2`).

## Pon a prueba lo aprendido

1. ¿Por qué la probabilidad de una oración completa se vuelve tan pequeña, y qué hacemos al respecto?
2. Softmax (0, 1, 2) y softmax (5, 6, 7): ¿igual o distinto? ¿Por qué?
3. ¿Cuál es la sorpresa de un resultado con probabilidad 1?
4. Un modelo reparte su probabilidad por igual entre cuatro palabras. ¿Cuáles son su entropía (en nats y en bits) y su perplejidad?
5. Un segundo modelo le da 0.97 a "tapete" y 0.01 a cada una de las otras tres. ¿Su entropía es mayor o menor que la del primer modelo?
6. Ese segundo modelo ve que la palabra siguiente es "piso". ¿Cuál es su perplejidad en ese token?

<details><summary>Respuestas</summary>

1. Es un producto de muchas probabilidades, cada una menor que 1, así que se achica con cada token (≈ 1.5 × 10⁻¹⁷ para nuestros diez tokens en GPT-2 small). Sacar logaritmos convierte el producto en una suma.
2. Iguales: 0.090, 0.245, 0.665. Sumar 5 multiplica cada numerador y el denominador por e⁵, que se cancela. Solo importan las diferencias entre puntuaciones.
3. Cero: −ln 1 = 0. Un resultado seguro no trae ninguna sorpresa.
4. ln 4 = 1.39 nats = exactamente 2 bits; perplejidad 4.
5. Menor: unos 0.17 nats contra 1.39. La entropía depende solo de la forma de la distribución, no de qué palabra va arriba.
6. 1 ÷ 0.01 = 100. Muy seguro, y muy equivocado: la entropía baja no es exactitud.

</details>

## Errores comunes

Los tres errores que más detecta el playground, cada uno con la idea correcta.

1. **"Sumar 5 a todas las puntuaciones cambia las probabilidades."** El softmax solo lee las diferencias entre puntuaciones. (0, 1, 2) y (5, 6, 7) dan las dos 0.090, 0.245, 0.665. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#softmax&m=2)
2. **"Un modelo que está 97% seguro debe estar acertando."** Entropía baja no es exactitud. El modelo B tiene una entropía de unos 0.17 nats, pero si la palabra siguiente es "tapete" (0.01), su perplejidad en ese token es 1 ÷ 0.01 = 100. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=2)
3. **"La perplejidad es el número de opciones entre las que el modelo elige."** Eso es exacto solo con opciones iguales (seis resultados iguales dan 6). Para (0.5, 0.25, 0.25) es de unos 2.83, no 3. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=7)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- StatQuest, ["Entropy (for data science) Clearly Explained"](https://www.youtube.com/watch?v=YtebGVx-Fxw) (video).
- StatQuest, ["Neural Networks Part 5: ArgMax and SoftMax"](https://www.youtube.com/watch?v=KpKog-L9veg) (video).

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016): [capítulo 3](https://www.deeplearningbook.org/contents/prob.html), §3.6 y §3.13 (regla de la cadena, teoría de la información), y [capítulo 6](https://www.deeplearningbook.org/contents/mlp.html), §6.2.2.3 (el softmax y su forma estable).
- Jurafsky y Martin, [*Speech and Language Processing*, borrador de la 3.ª edición](https://web.stanford.edu/~jurafsky/slp3/), capítulo 3, [N-gram Language Models](https://web.stanford.edu/~jurafsky/slp3/3.pdf) (perplejidad).
- MacKay, [*Information Theory, Inference, and Learning Algorithms*](http://www.inference.org.uk/itprnn/book.pdf) (2003), capítulo 2.

**Los artículos**

- Shannon, ["A Mathematical Theory of Communication"](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *Bell System Technical Journal* 27 (1948).
- Shannon, ["Prediction and Entropy of Printed English"](https://doi.org/10.1002/j.1538-7305.1951.tb01366.x), *Bell System Technical Journal* 30 (1951).

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 4".

## Correcciones

- El video llama "la distribución del episodio 1" a las probabilidades de juguete después de "El gato se sentó en el" (tapete 0.30, piso 0.20, sofá 0.15, otro 0.35). En realidad son el modelo de juguete de cuatro palabras (modelo A) que se presenta en este episodio; el episodio 1 midió las probabilidades reales de GPT-2 ("floor" 7.6%, "mat" 0.40%), que son distintas. Ningún número del episodio cambia. La [transcripción](transcripcion/Episodio%2004%20-%20transcripcion.txt) lleva notas.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 4: Probabilidad, entropía y perplejidad, resueltas a mano. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/eG2uJ_21SJU

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep04,
  author = {Espinoza, Mark D.},
  title  = {Episodio 4: Probabilidad, entropía y perplejidad, resueltas a mano},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/eG2uJ_21SJU}
}
```

</details>

---

**Anterior:** [Episodio 3, Matrices como máquinas](https://youtu.be/xzxNgb1iA9s) · [página del episodio](../Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/)

**Siguiente:** [Episodio 5, Derivadas y la regla de la cadena, a mano](https://youtu.be/_1gPsO11-Ek) · [página del episodio](../Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/). La sorpresa de tapete fue de 1.204 nats; movemos la puntuación de tapete y vemos cómo baja esa sorpresa.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
