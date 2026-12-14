# Episodio 8, práctica: Máxima verosimilitud, a mano

**Necesitas:** lápiz y papel. Sin calculadora: todos los valores de logaritmos que vas a usar están en las tablas de abajo. **Tiempo:** los problemas básicos (1 a 5) toman unos 20 minutos, y los de reto (6 a 8), unos 15 más. Los problemas 9 y 10 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video (en inglés)](https://youtu.be/u1bSbpKfF6g) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Aquí los logaritmos son naturales, así que todo está en nats. Las probabilidades de palabras son inventadas para practicar. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

| p | 0.20 | 0.25 | 0.40 | 0.50 | 0.80 |
|---|:--:|:--:|:--:|:--:|:--:|
| −ln p | 1.609 | 1.386 | 0.916 | 0.693 | 0.223 |

| Número | 2 | 10 | 2π ≈ 6.283 |
|---|:--:|:--:|:--:|
| Su ln | 0.693 | 2.303 | 1.838 |

## Problema 0: resuelto para ti

**La pregunta.** Dos palabras observadas reciben probabilidades 0.30 y 0.60. Encuentra la pérdida por los dos caminos. (Números del episodio. Usa ln 10 = 2.303 y ln 3 = 1.099.)

**Paso 1: la verosimilitud.** Multiplica: 0.30 × 0.60 = **0.18**.

**Paso 2: el camino 1.** −ln 0.18 = 1.715. Divide entre N = 2: **0.857**.

**Paso 3: el camino 2.** Las sorpresas son −ln 0.30 = 1.204 y −ln 0.60 = 0.511. Su media es (1.204 + 0.511) ÷ 2 = **0.857**.

**Paso 4: compara.** Los dos caminos dan **0.857 nats**. La pérdida es la sorpresa media, y es la verosimilitud vista a través de los cuatro movimientos.

## Problemas

### Básicos: problemas 1 a 5 (unos 20 minutos)

**1. Dos caminos hacia un número.** Resuelto a la mitad: el modelo 1 ya está hecho. Dos modelos leen las mismas dos palabras observadas. El modelo 1 les da probabilidades 0.50 y 0.50. El modelo 2 les da 0.80 y 0.50.
- a) Camino 1: multiplica para obtener la verosimilitud, saca −ln y divide entre N = 2. *Ya resuelto (modelo 1):* 0.50 × 0.50 = 0.25, −ln 0.25 = 1.386, y 1.386 ÷ 2 = 0.693. *Tu turno:* el modelo 2.
- b) Camino 2: encuentra la sorpresa de cada palabra y luego promedia. *Ya resuelto (modelo 1):* (0.693 + 0.693) ÷ 2 = 0.693. *Tu turno:* el modelo 2.
- c) ¿Coinciden los caminos? ¿Qué modelo tiene la mayor verosimilitud, y cuál la menor pérdida?

> **Pista.** El camino 1 multiplica primero y saca el logaritmo una sola vez. El camino 2 saca primero el logaritmo de cada palabra. La tabla tiene cada −ln que necesitas.

Compruébalo en vivo: [Misión 2, "Camino 1, terminado"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#roads&m=2), [Misión 3, "Mayor verosimilitud, menor pérdida"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#roads&m=3). En código: [notebook, paso 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb).

**2. Tres palabras, con logaritmos.** Un modelo les da a tres palabras observadas las probabilidades 0.50, 0.25 y 0.50.

- a) ¿Cuál es la verosimilitud (el producto)?
- b) Suma los logaritmos: ln 0.50 + ln 0.25 + ln 0.50.
- c) Cambia el signo y divide entre N = 3. ¿Cuál es la pérdida?

> **Pista.** Suma los tres logaritmos, cambia el signo y luego divide entre N = 3. Compruébalo con el ln del producto.

Compruébalo en vivo: [Misión 1, "Movimiento 1: el logaritmo"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#moves&m=1). En código: [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb).

**3. Predice primero.** El modelo P les da a dos palabras observadas las probabilidades 0.40 y 0.50 (el segundo modelo del video). El modelo Q les da 0.25 y 0.80. Antes de calcular cualquier logaritmo, predice: ¿cuál modelo tiene la menor pérdida? Luego calcula las dos pérdidas y compruébalo.

> **Pista.** Antes de sacar logaritmos, multiplica las dos probabilidades de cada modelo. ¿De qué depende la pérdida?

Compruébalo en vivo: [Misión 4, "¿Disparejas o parejas?"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#roads&m=4). En código: [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb).

**4. Suma o media.** Un texto de N = 4 palabras tiene sorpresas que suman 3.2 nats.

- a) ¿Cuál es la pérdida de la suma, y cuál es la pérdida media?
- b) El gradiente de la pérdida media para una perilla es 0.5. ¿Cuál es el gradiente de la suma para esa perilla?
- c) Para un texto de 1,000,000 de palabras, ¿cuántas veces más grande es el gradiente de la suma que el de la media?

> **Pista.** La suma y la media solo se distinguen por el factor N. Pregúntate qué le hace a su pendiente multiplicar una pérdida por N.

Compruébalo en vivo: [Misión 6, "¿Suma o media?"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#moves&m=6). En código: [notebook, paso 13](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb).

**5. Por qué una computadora usa logaritmos.** Un texto tiene 100 palabras, y el modelo le da a cada palabra observada la probabilidad 0.50.

- a) La verosimilitud es 0.50¹⁰⁰. Vale unos 7.9 × 10⁻³¹, demasiado chica para trabajar con ella. Usa logaritmos: encuentra la log-verosimilitud, la suma de 100 copias de ln 0.50.
- b) Divide entre N y cambia el signo. ¿Cuál es la pérdida? ¿Depende de qué tan largo sea el texto?

> **Pista.** Los logaritmos convierten el producto en una suma, así que escríbelo como 100 × ln 0.50. Luego cambia el signo y divide entre N.

Compruébalo en vivo: [Misión 3, "¿Cuándo se desvanece el producto?"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#moves&m=3), [Misión 5, "¿Importa la longitud?"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#moves&m=5). En código: [notebook, paso 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb).

### Reto: problemas 6 a 8 (unos 15 minutos más)

**6. La curva de campana, τ = 1.** Supón que y = ŷ + ruido gaussiano con dispersión τ = 1. Entonces −ln p(y) = ½ ln(2π) + (y − ŷ)² ÷ 2. Tres puntos (u, y): (1, 1), (2, 2), (3, 6). La recta A es ŷ = 2u − 1. La recta B es ŷ = 2.5u − 2.

- a) Encuentra ½ ln(2π), la constante.
- b) Para cada recta, escribe el error y − ŷ en cada punto, y la log-verosimilitud negativa de cada punto.
- c) Suma los tres. ¿Qué recta tiene la mayor verosimilitud?

> **Pista.** Primero la constante (la mitad de ln 2π). Luego suma la mitad de cada error al cuadrado. Suma los tres puntos.

Compruébalo en vivo: [Misión 1, "La constante"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#bell&m=1), [Misión 3, "Los tres puntos, recta A"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#bell&m=3), [Misión 4, "La recta B, a mano"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#bell&m=4). En código: [notebook, paso 9](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb), [notebook, paso 10](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb).

**7. Otra dispersión, τ = 2.** Ahora τ = 2, así que −ln p(y) = ½ ln(2π · 2²) + (y − ŷ)² ÷ (2 · 2²). Fíjate en que ½ ln(2π · 4) = ½ ln 2π + ln 2.

- a) Encuentra la constante nueva.
- b) ¿Cuánto paga un error de 2?
- c) Total de las rectas A y B en los mismos tres puntos. ¿Cambia la ganadora?

> **Pista.** La constante cambia con τ, y cada error al cuadrado ahora se divide entre 2τ² = 8. ¿La constante compartida cambia quién gana?

Compruébalo en vivo: [Misión 5, "Ruido más ancho: ¿cambia la ganadora?"](https://kinvecta.github.io/how-llms-work/es/08/playground.html#bell&m=5).

**8. Encuentra el error.** Alguien que está aprendiendo dice: "La pérdida de mi modelo con el texto de entrenamiento es 0.05 nats. Es chiquita, así que el modelo es bueno." Con un texto totalmente nuevo, el mismo modelo les da a las palabras observadas una probabilidad de más o menos 0.10. ¿Qué está mal en lo que dice? Encuentra la sorpresa con el texto nuevo.

> **Pista.** Compara el ajuste con el texto con el que se entrenó el modelo y con el texto nuevo. ¿Cuál de los dos describe el número de quien está aprendiendo?

En código: [notebook, parte 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb).

### De episodios anteriores

**9. La pérdida para números (del episodio 7).** Tres puntos (u, y): (1, 2), (2, 3), (3, 7). La recta es ŷ = 2u.
- a) Haz una tabla con la predicción, el error y − ŷ y su cuadrado.
- b) Encuentra el error cuadrático medio.
- c) Suma los tres errores sin elevar al cuadrado. ¿Por qué el MSE no es cero si suman cero?

> **Pista.** Primero las predicciones: 2 × u. Luego error = y − ŷ, luego el cuadrado, luego el promedio.

### Para profesionales (opcional)

**10. Por qué los programas suman logaritmos.** Un documento tiene 2,000 tokens, y la sorpresa media del modelo en él es de 3.0 nats. Un número float64 no puede guardar nada menor que más o menos e<sup>−745</sup>, que son unos 5 × 10⁻³²⁴.
- a) ¿Cuál es la log-verosimilitud del documento?
- b) ¿Qué acabaría guardando como verosimilitud un programa que multiplica las 2,000 probabilidades?
- c) Con 3.0 nats por token, ¿cuántos tokens hacen falta para que el producto simple se redondee a 0 por primera vez?

> **Pista.** La log-verosimilitud es la suma de los logaritmos: 2,000 términos de −3.0. Compárala con −745.

## Respuestas

**1. Dos caminos hacia un número.**
- Modelo 1. Camino 1: 0.50 × 0.50 = **0.25**; −ln 0.25 = 1.386; ÷ 2 = **0.693**. Camino 2: (0.693 + 0.693) ÷ 2 = **0.693**.
- Modelo 2. Camino 1: 0.80 × 0.50 = **0.40**; −ln 0.40 = 0.916; ÷ 2 = **0.458**. Camino 2: (0.223 + 0.693) ÷ 2 = 0.916 ÷ 2 = **0.458**.

Los caminos coinciden. El modelo 2 tiene la mayor verosimilitud (0.40 contra 0.25) y la menor pérdida (0.458 contra 0.693). Mayor verosimilitud, menor pérdida.

**2. Tres palabras, con logaritmos.**
- a) 0.50 × 0.25 × 0.50 = **0.0625**.
- b) ln 0.50 + ln 0.25 + ln 0.50 = −0.693 − 1.386 − 0.693 = **−2.772**. (Comprobación: 0.0625 = 1/16, y ln 16 = 4 × 0.693 = 2.772.)
- c) Cambia el signo: 2.772. Divide entre 3: **0.924 nats**.

**3. Predice primero.**
Predicción: **empate**. **La intuición equivocada más común:** que gana el modelo parejo P (o que gana el disparejo Q). **La creencia que hay detrás:** que una pérdida debería premiar a un modelo por ser bueno de manera constante, o por estar muy seguro de una palabra. Solo ve el producto de las dos probabilidades, y los dos productos son 0.20. Las dos verosimilitudes son 0.40 × 0.50 = 0.20 y 0.25 × 0.80 = 0.20, iguales, y la misma verosimilitud da la misma pérdida. Compruébalo:

- Modelo P: 0.916 + 0.693 = **1.609**, y 1.609 ÷ 2 ≈ **0.805**.
- Modelo Q: 1.386 + 0.223 = **1.609**, y 1.609 ÷ 2 ≈ **0.805**.

Las dos sumas son iguales a −ln 0.20 = 1.609, y 0.805 es la pérdida que da el video para esta verosimilitud. Uno de los modelos es disparejo y el otro parejo, pero la pérdida solo ve el producto.

**4. Suma o media.**
- a) Pérdida de la suma: **3.2 nats**. Pérdida media: 3.2 ÷ 4 = **0.8 nats**.
- b) El gradiente de la suma es N veces el de la media: 4 × 0.5 = **2.0**.
- c) **1,000,000** de veces más grande. Dividir entre N mantiene el tamaño de la pérdida y de su gradiente igual sin importar qué tan largo sea el texto, y por eso el tamaño de paso η se fija con la media.

**5. Por qué una computadora usa logaritmos.**
- a) Log-verosimilitud = 100 × ln 0.50 = 100 × (−0.693) = **−69.3**. Fácil de escribir, y una computadora puede guardarlo.
- b) Cambia el signo: 69.3. Divide entre N = 100: **0.693 nats**. No, no depende de la longitud: cada palabra paga los mismos 0.693, y la media es 0.693 si el texto tiene 100 palabras o un millón.

**6. La curva de campana, τ = 1.**
- a) ½ × 1.838 = **0.919**.
- b) Recta A (ŷ = 2u − 1): predicciones 1, 3, 5. Errores 0, −1, 1. Log-verosimilitud negativa de cada punto: 0.919 + 0 = **0.919**; 0.919 + 1² ÷ 2 = **1.419**; **1.419**. Recta B (ŷ = 2.5u − 2): predicciones 0.5, 3, 5.5. Errores 0.5, −1, 0.5. Log-verosimilitudes negativas: 0.919 + 0.5² ÷ 2 = 0.919 + 0.125 = **1.044**; **1.419**; **1.044**.
- c) Recta A: 0.919 + 1.419 + 1.419 = **3.757**. Recta B: 1.044 + 1.419 + 1.044 = **3.507**. Una log-verosimilitud negativa menor significa una verosimilitud mayor, así que gana la **recta B**. La constante es la misma para las dos rectas, así que solo decide la mitad de la suma de los errores al cuadrado, y la recta B es la recta de mínimos cuadrados para estos puntos (problemas 3-4 de la hoja de ejercicios del episodio 7).

**7. Otra dispersión, τ = 2.**
- a) ½ ln 2π + ln 2 = 0.919 + 0.693 = **1.612**.
- b) Un error de 2 paga 1.612 + 2² ÷ 8 = 1.612 + 0.5 = **2.112**.
- c) Tres constantes: 3 × 1.612 = 4.836. Los errores al cuadrado suman 2 para la recta A y 1.5 para la recta B, y cada suma se divide entre 8. Recta A: 4.836 + 2 ÷ 8 = 4.836 + 0.25 = **5.086**. Recta B: 4.836 + 1.5 ÷ 8 = 4.836 + 0.1875 ≈ **5.024**. La recta B sigue ganando. Con τ fija, la ganadora no se mueve, y sigue siendo la recta de mínimos cuadrados.

**8. Encuentra el error.**
Una pérdida de entrenamiento baja solo dice que el modelo se ajusta al texto que ya vio. Un modelo puede memorizar su texto de entrenamiento y aun así salir mal con un texto que nunca ha visto. Aquí, con el texto nuevo, una probabilidad de 0.10 cuesta −ln 0.10 = ln 10 = **2.303 nats** por palabra, muy por encima de 0.05. Si un modelo lo hace bien con datos nuevos es otra pregunta (generalización, episodio 13).

**9. La pérdida para números (del episodio 7).**
- a) Las predicciones son 2, 4 y 6. Los errores y − ŷ son 0, −1 y +1. Los cuadrados son 0, 1 y 1.
- b) (0 + 1 + 1) ÷ 3 = **2/3 ≈ 0.667**.
- c) Los errores sin elevar suman 0 + (−1) + 1 = **0**: los errores se cancelan. Elevar al cuadrado evita que un error hacia arriba se cancele con uno hacia abajo, y hace que los errores grandes cuesten más.

**10. Por qué los programas suman logaritmos.**
- a) 2,000 × (−3.0) = **−6,000**. Es un número perfectamente normal.
- b) La verosimilitud es e<sup>−6000</sup>, muy por debajo de e<sup>−745</sup>, así que se desborda hacia abajo y el programa guarda **0**. Todos los modelos sacarían 0, y no se podría comparar nada.
- c) 745 ÷ 3.0 ≈ 248.3, así que el producto se redondea a 0 por primera vez con **249 tokens**. Un texto de apenas un párrafo ya lo rebasa. Por eso todos los programas reales suman logaritmos.
