# Episodio 4, práctica: Probabilidad, entropía y perplejidad, resueltas a mano

**Necesitas:** lápiz, papel y una calculadora con las teclas ln y eˣ. **Tiempo:** los problemas básicos (1 a 5) toman unos 25 minutos, y los de reto (6 a 8), unos 15 más. Los problemas 9 y 10 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video](https://youtu.be/eG2uJ_21SJU) · [el episodio en una página](summary.md)

Los mismos pasos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Los logaritmos son naturales (ln), así que la sorpresa se mide en nats. Quédate con 3 decimales; tu último dígito puede diferir del nuestro por 1 a causa del redondeo. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

- e = 2.718, e² = 7.389, e⁻² = 1 ÷ e² = 0.135
- ln 2 = 0.693, ln 3 = 1.099, ln 5 = 1.609, ln 10 = 2.303
- Logaritmos de fracciones: ln(1/x) = −ln x, así que ln 0.5 = −ln 2 = −0.693. Logaritmos de productos: ln(ab) = ln a + ln b, así que ln 8 = 3 × ln 2 = 2.079.
- Softmax: softmax(h)ᵢ = exp(hᵢ) ÷ (la suma de todos los exp(hⱼ))
- Sorpresa de p: −ln p. Entropía: H = −Σ pᵢ ln pᵢ. Perplejidad de un texto observado: e elevado a la sorpresa promedio.
- Bits en lugar de nats: divide los nats entre ln 2 = 0.693.

## Problema 0: resuelto para ti

**La pregunta.** Las puntuaciones son h = (0, 1, 2). Conviértelas en probabilidades con el softmax.

**Paso 1: eleva e a cada puntuación.** e⁰ = 1, e¹ = 2.718, e² = 7.389.

**Paso 2: súmalas.** 1 + 2.718 + 7.389 = 11.107.

**Paso 3: divide cada una entre la suma.** 1 ÷ 11.107 = **0.090**, 2.718 ÷ 11.107 = **0.245**, 7.389 ÷ 11.107 = **0.665**.

**Paso 4: comprueba.** 0.090 + 0.245 + 0.665 = 1.000. La puntuación más grande se lleva la porción más grande.

## Problemas

### Básicos: problemas 1 a 5 (unos 25 minutos)

**1. La regla de la cadena y los logaritmos.** Resuelto a la mitad. Un modelo lee un texto corto de tres tokens y les da estas probabilidades del siguiente token: 0.5, luego 0.2 y luego 0.1.
- a) ¿Cuál es la probabilidad del texto completo? *Ya resuelto:* 0.5 × 0.2 = 0.1. *Tu turno:* multiplica por el último factor, 0.1.
- b) Suma los tres logaritmos naturales ln 0.5 + ln 0.2 + ln 0.1. *Ya resuelto:* ln 0.5 = −0.693 y ln 0.2 = −1.609. *Tu turno:* usa ln 0.1 = −2.303 y suma los tres. ¿Qué notas al compararlo con ln de tu respuesta de (a)?

> **Pista.** Multiplica las tres probabilidades. Luego toma cada logaritmo de la lista de arriba y súmalos.

En código: [notebook, paso 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb).

**2. El softmax a mano.** Las puntuaciones son h = (0, 0, 1).
- a) Escribe e elevado a cada puntuación.
- b) Súmalas.
- c) Divide cada una entre la suma. Comprueba que tus tres respuestas suman 1.

> **Pista.** Primero eleva e a cada puntuación, luego suma esos resultados y luego divide cada uno entre el total. Las tres respuestas deben sumar 1.

Compruébalo en vivo: [Misión 1, "El softmax a mano"](https://kinvecta.github.io/how-llms-work/es/04/playground.html#softmax&m=1).

**3. Predice primero: la prueba del desplazamiento.** Toma las puntuaciones h = (2, 0). Ahora suma 10 a cada puntuación, así que h = (12, 10).
- a) **Antes de calcular**, predice: ¿cambian las probabilidades del softmax?
- b) Compruébalo. Primero encuentra el softmax de (2, 0). Luego usa la forma estable: resta la puntuación más grande, 12, a cada una de (12, 10) y saca el softmax del resultado.

> **Pista.** Piensa en qué le hace sumar 10 a cada exponencial, arriba y abajo de cada fracción. Luego haz la forma estable con (0, −2).

Compruébalo en vivo: [Misión 2, "La prueba del desplazamiento"](https://kinvecta.github.io/how-llms-work/es/04/playground.html#softmax&m=2), [Misión 6, "¿Por qué restar la más grande?"](https://kinvecta.github.io/how-llms-work/es/04/playground.html#softmax&m=6). En código: [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb).

**4. Sorpresa.** Para cada probabilidad, encuentra la sorpresa en nats. Luego da los bits de (a), (b) y (d).
- a) p = 0.5
- b) p = 0.25
- c) p = 1
- d) p = 0.1

> **Pista.** La sorpresa es −ln p. Para pasar a bits, divide los nats entre ln 2 = 0.693.

Compruébalo en vivo: [Misión 5, "Sorpresa en bits"](https://kinvecta.github.io/how-llms-work/es/04/playground.html#entropy&m=5). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb).

**5. Entropía, término por término.** El modelo C tiene tres resultados con probabilidades 0.5, 0.25, 0.25.
- a) Para cada resultado escribe p × (−ln p) y súmalos para obtener H en nats.
- b) Conviértelo a bits.
- c) Un modelo que repartiera su probabilidad parejo entre esos mismos tres resultados tendría entropía ln 3. ¿Cuál modelo tiene la entropía más baja?

> **Pista.** Cada término es p × (−ln p). Suma los tres términos. Para (c), compara con ln 3.

Compruébalo en vivo: [Misión 1, "Entropía del modelo A"](https://kinvecta.github.io/how-llms-work/es/04/playground.html#entropy&m=1). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb).

### Reto: problemas 6 a 8 (unos 15 minutos más)

**6. Perplejidad.**
- a) Un token observado tiene probabilidad 0.25. ¿Cuál es su perplejidad?
- b) Dos tokens observados tienen probabilidades 0.5 y 0.125. Encuentra la sorpresa promedio y luego la perplejidad.
- c) Usa los tres tokens del problema 1 (0.5, 0.2, 0.1). Encuentra la sorpresa promedio y luego la perplejidad. (Tu respuesta de 1b te ayuda.)

> **Pista.** Encuentra la sorpresa de cada token, promédialas y luego eleva e a ese promedio. Para un token, la perplejidad es 1 ÷ p.

Compruébalo en vivo: [Misión 1, "Perplejidad de un token"](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=1), [Misión 4, "Dos tokens de GPT-2"](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=4). En código: [notebook, paso 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb), [notebook, paso 9](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb).

**7. La perplejidad y el "número de opciones".** Para una distribución, e<sup>H</sup> (e elevado a su entropía) es el número de opciones igual de probables que darían la misma entropía.
- a) Un modelo reparte su probabilidad parejo entre 6 resultados. Encuentra su entropía en nats y luego e<sup>H</sup>.
- b) Encuentra e<sup>H</sup> para el modelo C del problema 5. ¿Es exactamente 3? ¿Por qué sí o por qué no?

> **Pista.** Con seis resultados iguales, cada p es 1/6. Para (b), eleva e a la entropía que encontraste en el problema 5.

Compruébalo en vivo: [Misión 7, "¿Es “el número de opciones”?"](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=7). En código: [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb).

**8. Encuentra el error.** Un modelo está 94% seguro de que la palabra siguiente es "lluvia". Les da 0.02 a cada una de las otras tres palabras ("nieve", "granizo", "aguanieve"). Su entropía resulta de 0.293 nats. Un estudiante dice: "La palabra siguiente resultó ser 'nieve'. La perplejidad de este modelo en esa palabra es e<sup>0.293</sup> = 1.34, así que le fue muy bien."
- a) Comprueba la entropía: suma los cuatro términos p × (−ln p). Vas a necesitar −ln 0.94 = 0.062 y −ln 0.02 = 3.912.
- b) ¿Cuál es la perplejidad real del modelo en la palabra "nieve"?
- c) ¿Qué hizo mal el estudiante?

> **Pista.** Suma los cuatro términos p × (−ln p). Luego pregúntate qué probabilidad debe usar la perplejidad sobre la palabra que de verdad llegó.

Compruébalo en vivo: [Misión 2, "Muy seguro, muy equivocado"](https://kinvecta.github.io/how-llms-work/es/04/playground.html#perplexity&m=2). En código: [notebook, parte 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/notebook.ipynb).

### De episodios anteriores

**9. De una capa a probabilidades (del episodio 3).** Una capa W = [[1, 0], [0, 1], [1, 1]] (3×2) convierte u = (1, 2) en tres puntuaciones.
- a) Encuentra h = Wu.
- b) Aplica el softmax a h. (e¹ = 2.718, e² = 7.389, e³ = 20.086.)
- c) ¿Con qué ejemplo de este episodio coinciden estas tres probabilidades, y por qué?

> **Pista.** Wu es una fila de W por u, para cada una de las tres filas. Luego el softmax: exponencia, suma y divide.

### Para profesionales (opcional)

**10. Bits, nats y perplejidad.** Una evaluación de la oración de GPT-2 del episodio reporta una sorpresa promedio de 3.88 nats por token.
- a) Conviértela a bits por token.
- b) ¿Cuál es la perplejidad?
- c) El reporte de un colega dice "5.6 bits por token" para el mismo modelo sobre el mismo texto. ¿Los dos reportes coinciden?

> **Pista.** Bits = nats ÷ ln 2. La perplejidad es e elevado a los nats, o 2 elevado a los bits.

## Respuestas

**1. La regla de la cadena y los logaritmos.**
- a) Multiplica los factores: 0.5 × 0.2 = 0.1 y luego 0.1 × 0.1 = **0.01**.
- b) ln 0.5 = −0.693, ln 0.2 = −1.609, ln 0.1 = −2.303. Suma = **−4.605**. Y ln 0.01 = −ln 100 = −2 × 2.303 = **−4.605**. Coinciden: el logaritmo de un producto es la suma de los logaritmos. Por eso pasamos a logaritmos: los productos de probabilidades se achican rápido, y las sumas son más fáciles de manejar.

**2. El softmax a mano.**
- a) e⁰ = 1, e⁰ = 1, e¹ = 2.718.
- b) 1 + 1 + 2.718 = **4.718**.
- c) 1 ÷ 4.718 = **0.212**; 1 ÷ 4.718 = **0.212**; 2.718 ÷ 4.718 = **0.576**. Comprobación: 0.212 + 0.212 + 0.576 = 1.000. Las dos puntuaciones iguales reciben la misma probabilidad, y la puntuación más grande se lleva la porción más grande.

**3. Predice primero: la prueba del desplazamiento.**
- a) Tu predicción. **La intuición equivocada más común:** las probabilidades cambian, porque (12, 10) son números mucho más grandes que (2, 0). **La creencia que hay detrás:** las puntuaciones grandes tienen que dar un resultado grande. El softmax solo mira las diferencias entre puntuaciones, y la diferencia es 2 en los dos casos.
- b) softmax de (2, 0): e² = 7.389 y e⁰ = 1. Suma = 8.389. Probabilidades: 7.389 ÷ 8.389 = **0.881** y 1 ÷ 8.389 = **0.119**.

  Forma estable: resta 12 a (12, 10) para obtener (0, −2). e⁰ = 1 y e⁻² = 0.135. Suma = 1.135. Probabilidades: 1 ÷ 1.135 = **0.881** y 0.135 ÷ 1.135 = **0.119**. La misma respuesta. Sumar 10 multiplica cada exponencial, arriba y abajo, por el mismo e¹⁰, que se cancela. Solo importan las diferencias entre puntuaciones. Por eso el código real resta primero la puntuación más grande: e¹² ya es de unos 160,000, y las puntuaciones grandes hacen que las exponenciales se desborden, mientras que e⁰ = 1 siempre es seguro.

**4. Sorpresa.**
- a) −ln 0.5 = **0.693 nats**. En bits: 0.693 ÷ 0.693 = **1 bit**.
- b) −ln 0.25 = **1.386 nats**. En bits: 1.386 ÷ 0.693 = **2 bits**.
- c) −ln 1 = **0**, en nats y en bits. Un resultado seguro no trae ninguna sorpresa.
- d) −ln 0.1 = **2.303 nats**. En bits: 2.303 ÷ 0.693 ≈ **3.32 bits**.

  Los resultados más raros sorprenden más.

**5. Entropía, término por término.**
- a) 0.5 × 0.693 = 0.3465. 0.25 × 1.386 = 0.3465. 0.25 × 1.386 = 0.3465. Suma: **H = 1.040 nats** (si primero redondeaste cada término a 0.347, sale 1.041; eso es redondeo, no un error).
- b) 1.040 ÷ 0.693 = **1.5 bits**.
- c) ln 3 = 1.099 nats, así que **el modelo C tiene la entropía más baja** (1.040 contra 1.099): sus probabilidades están menos parejas, así que en promedio se sorprende menos. El reparto parejo tiene la entropía más alta posible para tres resultados.

**6. Perplejidad.**
- a) Sorpresa = −ln 0.25 = 1.386 nats. Perplejidad = e<sup>1.386</sup> = **4**. Para un token, la perplejidad es simplemente 1 ÷ p = 1 ÷ 0.25 = 4.
- b) Sorpresas: −ln 0.5 = 0.693 y −ln 0.125 = ln 8 = 2.079. Promedio = (0.693 + 2.079) ÷ 2 = **1.386 nats**. Perplejidad = e<sup>1.386</sup> = **4**. Comprobación por el otro camino: 1 ÷ √(0.5 × 0.125) = 1 ÷ √0.0625 = 1 ÷ 0.25 = 4. ✓
- c) Sorpresas: 0.693 + 1.609 + 2.303 = 4.605. Promedio = 4.605 ÷ 3 = **1.535 nats**. Perplejidad = e<sup>1.535</sup> = **4.64**. Comprobación: la probabilidad del texto es 0.01, y 1 ÷ 0.01<sup>1/3</sup> = 4.64. ✓

**7. La perplejidad y el "número de opciones".**
- a) Seis resultados iguales, cada uno 1/6: H = 6 × (1/6) × ln 6 = ln 6 = ln 2 + ln 3 = **1.792 nats**, y e<sup>1.792</sup> = **6**. Para un reparto parejo, e<sup>H</sup> es exactamente el número de opciones.
- b) e<sup>1.040</sup> = **2.83**, no 3. Los resultados no son iguales, así que se comporta como unas 2.83 opciones igual de probables. El "número de opciones" es exacto solo cuando todas las probabilidades son iguales.

**8. Encuentra el error.**
- a) Para "lluvia": 0.94 × 0.062 = 0.058. Cada una de las otras palabras: 0.02 × (−ln 0.02) = 0.02 × 3.912 = 0.0782, y son tres: 3 × 0.0782 = 0.235. Total: 0.058 + 0.235 = **0.293 nats**. La entropía del estudiante es correcta, y es baja, así que el modelo está muy seguro.
- b) La perplejidad sobre un token observado es 1 ÷ p. El modelo le dio 0.02 a "nieve", así que perplejidad = 1 ÷ 0.02 = **50**.
- c) El estudiante usó e elevado a la entropía del propio modelo, en lugar de la sorpresa de la palabra que de verdad llegó. La entropía solo describe qué tan repartidas están las probabilidades del propio modelo. La perplejidad sobre un texto usa la probabilidad que el modelo le dio a lo que de verdad pasó. Un modelo puede estar muy seguro y muy equivocado: la entropía baja es seguridad, no exactitud.

**9. De una capa a probabilidades (del episodio 3).**
- a) Fila 1 · u = 1·1 + 0·2 = 1. Fila 2 · u = 0·1 + 1·2 = 2. Fila 3 · u = 1·1 + 1·2 = 3. Así que h = **(1, 2, 3)**.
- b) Las exponenciales son 2.718, 7.389 y 20.086. Suman 30.193. Las probabilidades son 2.718 ÷ 30.193 = **0.090**, 7.389 ÷ 30.193 = **0.245** y 20.086 ÷ 30.193 = **0.665**.
- c) Coinciden con el softmax de (0, 1, 2) del episodio y del problema 0. Las puntuaciones (1, 2, 3) son esas mismas puntuaciones con 1 sumado a cada una, y sumar el mismo número a todas las puntuaciones no cambia nada.

**10. Bits, nats y perplejidad.**
- a) 3.88 ÷ 0.693 = **5.60 bits** por token.
- b) e<sup>3.88</sup> = **48.4**, unos 48, el número que da el episodio para la oración completa de diez tokens.
- c) Sí. 2<sup>5.6</sup> = 48.5, la misma perplejidad dentro del redondeo. Los dos reportes solo usan unidades distintas, nats y bits. Revisa siempre la unidad antes de comparar dos puntuaciones.
