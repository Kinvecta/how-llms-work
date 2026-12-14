# Episodio 1, práctica: Qué es realmente un LLM

**Necesitas:** lápiz y papel. Sin calculadora. **Tiempo:** los problemas básicos (1 a 5) toman unos 15 minutos, y los de reto (6 a 8), unos 10 más. El problema 9 es opcional.

**Regresa a:** la [página del episodio](README.md) · [mira el video](https://youtu.be/bCpj4ApGjfk) · [el episodio en una página](summary.md)

En este episodio no se resuelve nada a mano: todos los números se midieron con GPT-2 small. Por eso esta práctica trata de los movimientos que muestra el episodio: leer las probabilidades de un modelo, escoger entre ellas y multiplicar unas cuantas. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

Las dos tablas de abajo están **inventadas para practicar**. No son salidas de GPT-2 ni de ningún modelo real; su único trabajo es ser lo bastante chicas para trabajar con ellas.

**Tabla 1.** Las probabilidades del siguiente token de un modelo de juguete después del prefijo "El perro corrió hacia el":

| Lugar | Siguiente token | Probabilidad |
|:--:|---|:--:|
| 1 | parque | 0.35 |
| 2 | portón | 0.25 |
| 3 | mercado | 0.15 |
| 4 | mar | 0.10 |
| 5 | veterinario | 0.05 |
| | todos los demás tokens juntos | 0.10 |

**Tabla 2.** El mismo modelo de juguete, después de "El perro corrió hacia el parque":

| Siguiente token | Probabilidad |
|---|:--:|
| y | 0.50 |
| . (punto) | 0.30 |
| con | 0.10 |
| todos los demás tokens juntos | 0.10 |

## Problema 0: resuelto para ti

**La pregunta.** GPT-2 small, después de "The cat sat on the", le da al token "floor" (piso) 7.6%. (a) Escríbelo como probabilidad. (b) Si sacas 1,000 sorteos del modelo, ¿más o menos cuántas veces esperas floor? (c) ¿Qué da la decodificación voraz (greedy) en 1,000 corridas?

**Paso 1: de porcentaje a probabilidad.** Un porcentaje es una probabilidad por 100, así que 7.6% es 7.6 ÷ 100 = **0.076**.

**Paso 2: el conteo esperado.** El muestreo saca tokens en proporción a las probabilidades, así que el conteo esperado es 0.076 × 1,000 = **76** veces floor. Una corrida real oscila alrededor de 76, porque 76 es un promedio.

**Paso 3: la decodificación voraz.** La decodificación voraz siempre toma el token más probable. Aquí es floor (7.6% le gana al 6.5% de bed), así que da floor **1,000 veces de 1,000**. El mismo prefijo, el mismo texto, en cada corrida.

## Problemas

### Básicos: problemas 1 a 5 (unos 15 minutos)

**1. Lee la tabla.** Resuelto a la mitad: los primeros pasos ya están hechos. Usa la tabla 1.
- a) Suma las seis probabilidades. ¿Cuánto debería dar el total, y da eso? *Ya resuelto:* 0.35 + 0.25 + 0.15 = 0.75. *Tu turno:* a ese 0.75 súmale las otras tres, 0.10 + 0.05 + 0.10.
- b) ¿Cuál es la probabilidad total de los tres tokens más probables? *Ya resuelto:* los tres primeros son parque, portón y mercado. *Tu turno:* suma sus tres probabilidades.
- c) ¿Qué lugar ocupa "mar"? *Ya resuelto:* parque es el lugar 1 y portón es el lugar 2. *Tu turno:* sigue contando hacia abajo en la tabla.

> **Pista.** Un modelo le da una probabilidad a cada token, así que toda la tabla tiene que sumar un número en particular. Suma los seis números de la columna de la derecha.

En código: [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb).

**2. Voraz, dos veces.** La decodificación voraz siempre escoge el token más probable. Parte de "El perro corrió hacia el". Usa la tabla 1 para escoger el siguiente token y agrégalo. Luego usa la tabla 2 para escoger el que sigue. Escribe el texto con el que terminas.

> **Pista.** Voraz quiere decir: toma el número más grande de la tabla, agrega ese token y luego mira la siguiente tabla.

Compruébalo en vivo: [Misión 1, "¿Qué sigue después de floor?"](https://kinvecta.github.io/how-llms-work/es/01/playground.html#loop&m=1). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb).

**3. Predice primero.** GPT-2 small de verdad, después de "The cat sat on the", dio estos cinco primeros: floor 7.6%, bed 6.5%, couch 5.4%, ground 5.2%, edge 4.8%. En total tiene 50,257 tokens.
- a) **Antes de sumar nada**, adivina: ¿los cinco primeros juntos tienen más de la mitad de la probabilidad, o menos de la mitad?
- b) Ahora súmalos. ¿Cuánta probabilidad queda para los otros 50,252 tokens?

> **Pista.** Adivina antes de sumar. Para comprobarlo, suma los cinco porcentajes y réstale ese total a 100.

Compruébalo en vivo: [Misión 2, "Suma los cinco primeros"](https://kinvecta.github.io/how-llms-work/es/01/playground.html#machine&m=2). En código: [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb).

**4. Muestrear no es lo mismo que ser voraz.** Supón que sacas 100 sorteos de la tabla 1 (sacas un token al azar, en proporción a su probabilidad).
- a) ¿Más o menos cuántas veces esperas "portón"? ¿"parque"? ¿"veterinario"?
- b) ¿La decodificación voraz puede dar "portón" con la tabla 1? ¿Por qué sí o por qué no?

> **Pista.** Conteo esperado = probabilidad × número de sorteos. Para (b), pregúntate qué token escogería la decodificación voraz y si "portón" es ese.

Compruébalo en vivo: [Misión 4, "Cuántos floors esperas"](https://kinvecta.github.io/how-llms-work/es/01/playground.html#loop&m=4). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb).

**5. Una oración completa es un producto.** La regla de la cadena dice que la probabilidad de una oración es el producto de una probabilidad del siguiente token por cada token. En el modelo de juguete, los factores de las palabras después de "El" son:

| Token | Dado el prefijo | Probabilidad |
|---|---|:--:|
| perro | El | 0.10 |
| corrió | El perro | 0.40 |
| hacia | El perro corrió | 0.50 |
| el | El perro corrió hacia | 0.50 |
| parque | El perro corrió hacia el | 0.35 (tabla 1) |

- a) Multiplica los cinco. ¿Cuál es la probabilidad de "perro corrió hacia el parque" después de "El"?
- b) Cada factor se ve razonable, y aun así el producto es mucho más chico que cualquiera de ellos. ¿Por qué?

> **Pista.** Multiplica de izquierda a derecha, un factor a la vez. Para (b), piensa qué le pasa a un número cada vez que lo multiplicas por algo menor que 1.

Compruébalo en vivo: [Misión 5, "Una oración de juguete, a mano"](https://kinvecta.github.io/how-llms-work/es/01/playground.html#sentence&m=5). En código: [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb).

### Reto: problemas 6 a 8 (unos 10 minutos más)

**6. ¿Cuánto pesa el archivo?** En el video, Llama 2 70B tiene 70 mil millones de parámetros de 2 bytes cada uno, que son 140 GB. GPT-2 small tiene 124 millones de parámetros. Si se guardara con los mismos 2 bytes por parámetro, ¿cuántos bytes serían, y cuántos megabytes? (1 MB = 1 millón de bytes.)

> **Pista.** Parámetros × bytes por parámetro = bytes. Luego divide entre un millón para obtener megabytes.

Compruébalo en vivo: [Misión 6, "¿Cuánto pesa el archivo?"](https://kinvecta.github.io/how-llms-work/es/01/playground.html#machine&m=6). En código: [notebook, paso 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb).

**7. Encuentra el error.** Un estudiante escribe:

> "Un LLM es una base de datos de oraciones. Si le das 'The cat sat on the', busca la oración guardada y devuelve la siguiente palabra. Así que tiene que devolver 'mat'."

Usa lo que midió el episodio para mostrar que el estudiante se equivoca. ¿Qué lugar ocupó "mat" en realidad, y con qué probabilidad? ¿Qué esperarías si el modelo de verdad buscara la oración?

> **Pista.** Si el modelo buscara la oración, "mat" saldría hasta arriba de la lista. ¿Dónde quedó en la medición del episodio?

Compruébalo en vivo: [Misión 5, "¿Dónde queda “mat”?"](https://kinvecta.github.io/how-llms-work/es/01/playground.html#machine&m=5). En código: [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb).

**8. Razonamiento, a partir del episodio.**
- a) ¿Dónde vive el "conocimiento" de un modelo: en el código o en los parámetros? Da los números de Llama 2 que lo muestran.
- b) ¿Qué encontró el estudio de Othello y qué encontró el de los taxis? ¿Por qué los dos resultados juntos quieren decir que un texto fluido no prueba que haya comprensión, y tampoco prueba que no la haya?

> **Pista.** Para (a), compara el tamaño del archivo de números con el del código que lo corre. Para (b), un estudio leyó el interior de un modelo que solo vio jugadas; el otro probó el mapa que implicaban sus predicciones.

En código: [notebook, paso 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/notebook.ipynb).

### Para profesionales (opcional)

**9. ¿Va a caber?** Un equipo quiere correr Llama 2 70B en una sola GPU con 80 GB de memoria. Solo los pesos ocupan 70 mil millones de parámetros multiplicados por los bytes con que se guarda cada uno.
- a) Con 2 bytes por parámetro, ¿cuántos GB son, y cabe?
- b) ¿Con 1 byte por parámetro (8 bits)?
- c) ¿Con medio byte por parámetro (4 bits)?
- d) En cada caso, ¿cuánto de los 80 GB queda libre, y qué más tiene que caber ahí?

> **Pista.** Parámetros × bytes = bytes. Divide entre mil millones para obtener GB y luego compara con 80.

## Respuestas

**1. Lee la tabla.**
- a) 0.35 + 0.25 + 0.15 + 0.10 + 0.05 + 0.10 = **1.00**. Un modelo le da una probabilidad a cada token, y juntas tienen que sumar 1. Y así es.
- b) 0.35 + 0.25 + 0.15 = **0.75**.
- c) Cuenta hacia abajo en la lista: parque, portón, mercado, mar. "mar" es el **lugar 4**.

**2. Voraz, dos veces.**
En la tabla 1 el número más grande es 0.35, así que la decodificación voraz escoge "parque". Agrégalo: "El perro corrió hacia el parque". En la tabla 2 el más grande es 0.50, así que escoge "y". Agrégalo. El texto es **"El perro corrió hacia el parque y"**. Ese es el ciclo del video: predecir, escoger, agregar, repetir.

**3. Predice primero.**
- a) Tu intuición. Guárdala y compárala con b). **Intuición equivocada más común:** más de la mitad. **La creencia que hay detrás:** un modelo que escribe texto fluido debe estar bastante seguro de cada siguiente palabra.
- b) 7.6 + 6.5 + 5.4 + 5.2 + 4.8 = **29.5%**, que es menos de la mitad. Los otros 50,252 tokens se reparten 100 − 29.5 = **70.5%**. (Los cinco porcentajes están redondeados, así que estos totales son aproximados.) Hasta los favoritos son chicos: el modelo reparte sus apuestas entre decenas de miles de tokens.

**4. Muestrear no es lo mismo que ser voraz.**
- a) El muestreo sigue las probabilidades, así que espera unas **25** veces "portón" (0.25 × 100), unas **35** veces "parque" (0.35 × 100) y unas **5** veces "veterinario" (0.05 × 100). Son promedios: una corrida real de 100 sorteos oscila alrededor de ellos.
- b) **No.** La decodificación voraz siempre toma el token más probable, que es "parque" (0.35 le gana a 0.25). Así que da el mismo texto cada vez. El muestreo sí puede dar "portón".

**5. Una oración completa es un producto.**
- a) 0.10 × 0.40 = 0.04. Luego 0.04 × 0.50 = 0.02. Luego 0.02 × 0.50 = 0.01. Luego 0.01 × 0.35 = **0.0035**.
- b) Todos los factores son menores que 1, así que cada token nuevo hace más chico el producto. Una oración es una entre un número astronómico de oraciones posibles, y todas comparten el mismo total de 1. La oración real del video muestra hasta dónde llega esto: sus diez tokens después de "The" se multiplican hasta dar alrededor de 1.5 × 10⁻¹⁷ en GPT-2 small. El episodio 4 convierte números así en una puntuación que sí puedes comparar.

**6. ¿Cuánto pesa el archivo?**
124 millones × 2 bytes = 248 millones de bytes = **248 MB**. Compáralo con 70 mil millones × 2 = 140 mil millones de bytes = 140 GB. El tamaño es simplemente el número de parámetros por los bytes que ocupa cada uno.

**7. Encuentra el error.**
El episodio midió GPT-2 small con "The cat sat on the": floor 7.6%, bed 6.5%, couch 5.4% y "mat" apenas **0.40%, en el lugar 31**. Si el modelo buscara la oración, "mat" saldría en el lugar 1. En cambio, el modelo calcula una distribución a partir de patrones que aprendió en el entrenamiento. Un punto a favor del estudiante: los modelos pueden reproducir palabra por palabra parte del texto de entrenamiento, así que la memorización existe (el episodio 34 regresa a ella). Pero adentro no hay un corpus guardado que consultar, y un archivo de 140 GB de números no puede contener internet.

**8. Razonamiento, a partir del episodio.**
- a) En los **parámetros**. Llama 2 70B es un archivo de parámetros de unos 140 GB más unas 500 líneas de C que lo corren. El código es diminuto; los números guardan lo que aprendió el modelo.
- b) Othello: de un modelo entrenado solo con listas de jugadas, sin tablero y sin reglas, se pudo leer el estado del tablero en sus activaciones internas (1.7% de error, contra alrededor de 26% en una red sin entrenar). O sea, construyó algo parecido a un tablero que nunca le mostraron. Taxis: los modelos predijeron la siguiente vuelta casi a la perfección, pero el mapa de calles que implicaban era incoherente y se rompía con pequeños desvíos. Así que una buena predicción puede venir con una estructura interna real, o con una rota. La salida fluida, por sí sola, no te dice cuál. No prueba que haya pensamiento, pero tampoco prueba que no haya nada.

**9. ¿Va a caber?**
- a) 70 mil millones × 2 bytes = 140 mil millones de bytes = **140 GB**. Es más que 80 GB, así que **no cabe**.
- b) 70 mil millones × 1 byte = **70 GB**. Cabe, y quedan **10 GB** libres.
- c) 70 mil millones × 0.5 bytes = **35 GB**. Cabe, y quedan **45 GB** libres.
- d) Lo que queda tiene que alojar todo lo demás que necesita la corrida además de los pesos, como el texto que se está procesando. Con 8 bits quedan solo 10 GB para eso; con 4 bits hay mucho más espacio. Así es como un modelo grande cabe en una sola tarjeta: guardando cada número en menos bytes, a cambio de guardarlo con menos exactitud.
