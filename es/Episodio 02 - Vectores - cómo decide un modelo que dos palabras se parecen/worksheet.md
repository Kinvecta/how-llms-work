# Episodio 2, práctica: Vectores: cómo decide un modelo que dos palabras se parecen

**Necesitas:** lápiz, papel y una calculadora para las raíces cuadradas. **Tiempo:** los problemas básicos (1 a 5) toman unos 20 minutos, y los de reto (6 y 7), unos 10 más. Los problemas 8 y 9 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video](https://youtu.be/-x8oTuH07MQ) · [el episodio en una página](summary.md)

Las mismas tres fórmulas del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

- Producto punto: a · b = a₁b₁ + a₂b₂ + a₃b₃ (multiplica las entradas que se corresponden y suma). Su forma geométrica es a · b = ‖a‖ ‖b‖ cos φ.
- Norma (largo): ‖a‖ = √(a · a)
- Similitud coseno: cos φ = a · b ÷ (‖a‖ × ‖b‖)
- Ángulos útiles: cos 0° = 1, cos 45° ≈ 0.71, cos 60° = 0.5, cos 90° = 0, cos 180° = −1.

## Problema 0: resuelto para ti

**La pregunta.** Los vectores de juguete del episodio son gato = (1, 1, 0) y tapete = (1, 0, 0). ¿Qué tanto se parecen en dirección? Encuentra el producto punto, los dos largos, el coseno y el ángulo.

**Paso 1: producto punto.** Multiplica las entradas que se corresponden y suma: gato · tapete = 1·1 + 1·0 + 0·0 = **1**.

**Paso 2: largos.** ‖gato‖ = √(1·1 + 1·1 + 0·0) = √2 ≈ **1.41**. ‖tapete‖ = √(1·1 + 0·0 + 0·0) = **1**.

**Paso 3: coseno.** cos φ = 1 ÷ (√2 × 1) = 1 ÷ 1.41 ≈ **0.71**.

**Paso 4: ángulo.** El ángulo cuyo coseno es 0.71 es **φ = 45°**. Está en la lista de ángulos útiles de arriba.

## Problemas

### Básicos: problemas 1 a 5 (unos 20 minutos)

**1. Productos punto.** Resuelto a la mitad: los primeros productos ya están hechos. Sean u = (2, 1, 3), v = (1, 4, 0) y w = (0, 0, 5).
- a) u · v. *Ya resuelto:* 2·1 + 1·4 = 2 + 4 = 6. *Tu turno:* el último producto es 3·0. Súmalo.
- b) v · w. *Ya resuelto:* el primer producto es 1·0 = 0. *Tu turno:* haz 4·0 y 0·5, y luego suma los tres.
- c) ¿Qué te dice un producto punto de cero sobre el ángulo entre dos vectores?

> **Pista.** Multiplica las entradas que se corresponden y suma los productos. Para (c), mira a · b = ‖a‖ ‖b‖ cos φ y pregúntate qué factor tiene que ser cero.

En código: [notebook, paso 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/notebook.ipynb).

**2. Signos.** Sean p = (1, 2), q = (−2, 1) y r = (−1, −2).
- a) p · q
- b) p · r
- c) Para cada respuesta, di si las dos flechas se inclinan hacia el mismo lado, son perpendiculares o apuntan en sentidos contrarios.

> **Pista.** Es el mismo multiplicar y sumar del problema 1. Para (c), piensa en el signo de cos φ cuando el ángulo es menor que 90°, exactamente 90° y mayor que 90°.

Compruébalo en vivo: [Misión 2, "Flechas opuestas"](https://kinvecta.github.io/how-llms-work/es/02/playground.html#shadow&m=2), [Misión 3, "¿Qué significa cero?"](https://kinvecta.github.io/how-llms-work/es/02/playground.html#shadow&m=3). En código: [notebook, paso 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/notebook.ipynb).

**3. Normas.** Encuentra el largo de cada vector. Cada respuesta es un número entero.
- a) (3, 4, 0)
- b) (2, 2, 1)
- c) (1, 1, 1, 1). Este tiene cuatro números, así que d = 4.

> **Pista.** Haz el producto punto del vector consigo mismo y luego saca la raíz cuadrada.

Compruébalo en vivo: [Misión 1, "¿Cuánto mide (3, 4)?"](https://kinvecta.github.io/how-llms-work/es/02/playground.html#shadow&m=1). En código: [notebook, paso 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/notebook.ipynb).

**4. Coseno y ángulo.** Sean a = (1, 1, 0) y b = (0, 1, 1).
- a) Encuentra a · b, ‖a‖ y ‖b‖.
- b) Encuentra cos φ y luego el ángulo φ.
- c) Otros dos vectores miden 3 y 4, y el ángulo entre ellos es de 60°. Usa la forma geométrica para encontrar su producto punto.

> **Pista.** Primero el producto punto, luego los dos largos, y luego divide. Para (c), usa la forma geométrica del producto punto.

Compruébalo en vivo: [Misión 6, "La forma geométrica"](https://kinvecta.github.io/how-llms-work/es/02/playground.html#shadow&m=6). En código: [notebook, paso 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/notebook.ipynb).

**5. Predice primero: la prueba de escala.** Deja b = (0, 1, 1) y cambia a por 4a = (4, 4, 0).
- a) **Antes de calcular nada**, adivina: ¿cambia el producto punto? ¿Cambia el coseno?
- b) Ahora calcula los dos y comprueba tu respuesta.

> **Pista.** Pregúntate qué partes de la fórmula del coseno crecen cuando alargas a: el numerador, el denominador, o los dos.

Compruébalo en vivo: [Misión 2, "Cuatro veces el gato"](https://kinvecta.github.io/how-llms-work/es/02/playground.html#bend&m=2). En código: [notebook, paso 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/notebook.ipynb).

### Reto: problemas 6 y 7 (unos 10 minutos más)

**6. ¿Cuál se parece "más"?** Tu consulta es q = (1, 1, 0). Dos candidatos son c₁ = (1, 1, 0) y c₂ = (6, 0, 6). (El playground los llama A y B.)
- a) Calcula q · c₁ y q · c₂. ¿Cuál prefiere el producto punto tal cual?
- b) Calcula cos φ para cada uno. (Dato: ‖c₂‖ = √72 = 6√2.) ¿Cuál prefiere el coseno?
- c) ¿Qué candidato apunta exactamente en la misma dirección que q?

> **Pista.** Haz el producto punto con cada candidato y luego el coseno con cada uno. Compara qué premia cada medida.

Compruébalo en vivo: [Misión 3, "El candidato largo"](https://kinvecta.github.io/how-llms-work/es/02/playground.html#bend&m=3).

**7. Encuentra el error.** En la última capa de GPT-2, unas cuantas coordenadas "rebeldes" pueden ser enormes. Aquí hay una versión de juguete. Dos palabras tienen los vectores x = (100, 1, −1) e y = (100, −1, 1). Un estudiante calcula el coseno y dice: "Es casi exactamente 1, así que estas dos palabras quieren decir casi lo mismo."
- a) Calcula el coseno. ¿El número del estudiante está bien?
- b) Ahora quita la primera coordenada y mira solo (1, −1) y (−1, 1). ¿Cuál es su coseno?
- c) ¿Qué tiene de malo la conclusión del estudiante?

> **Pista.** Calcula x · y, junto con los dos largos. Luego quita la primera coordenada y mira lo que queda.

Compruébalo en vivo: [Misión 4, "El coseno del estudiante"](https://kinvecta.github.io/how-llms-work/es/02/playground.html#bend&m=4), [Misión 6, "¿Qué está mal?"](https://kinvecta.github.io/how-llms-work/es/02/playground.html#bend&m=6).

### De episodios anteriores

**8. Una oración es un producto (del episodio 1).** Un modelo de juguete lee "el perro corrió" un token a la vez y le da a cada token esta probabilidad, dados los tokens anteriores: el 0.20, perro 0.50, corrió 0.25.
- a) ¿Cuál es la probabilidad del texto completo?
- b) ¿Por qué es más chica que cada uno de los tres factores?

> **Pista.** La regla de la cadena: multiplica los tres números, uno a la vez.

### Para profesionales (opcional)

**9. Búsqueda con vectores unitarios.** Una herramienta de búsqueda guarda cada documento como un vector escalado a largo 1, y escala la consulta a largo 1 también. Toma la consulta q = (1, 1, 0) y el documento c₂ = (6, 0, 6) del problema 6.
- a) Escala cada uno a largo 1 (divide cada uno entre su propio largo).
- b) Haz el producto punto de los dos vectores escalados. ¿A qué número anterior es igual?
- c) ¿Para qué haría esto una herramienta de búsqueda?

> **Pista.** Divide cada vector entre su propio largo. Luego haz el producto punto de los dos vectores nuevos.

## Respuestas

**1. Productos punto.**
- a) u · v = 2·1 + 1·4 + 3·0 = 2 + 4 + 0 = **6**.
- b) v · w = 1·0 + 4·0 + 0·5 = **0**.
- c) Cero significa que los vectores son **perpendiculares** (φ = 90°), porque a · b = ‖a‖ ‖b‖ cos φ y cos 90° = 0. (Esto vale cuando ninguno de los dos vectores es todo ceros.)

**2. Signos.**
- a) p · q = 1·(−2) + 2·1 = −2 + 2 = **0**.
- b) p · r = 1·(−1) + 2·(−2) = −1 − 4 = **−5**.
- c) p · q = 0: **perpendiculares**. p · r = −5 es negativo: las flechas apuntan en **sentidos contrarios**. (Aquí r = −p, así que apuntan en direcciones exactamente opuestas.) Una respuesta positiva querría decir que se inclinan hacia el mismo lado.

**3. Normas.**
Haz el producto punto del vector consigo mismo y luego saca la raíz cuadrada.
- a) 3·3 + 4·4 + 0·0 = 9 + 16 + 0 = 25, así que √25 = **5**.
- b) 2·2 + 2·2 + 1·1 = 4 + 4 + 1 = 9, así que √9 = **3**.
- c) 1 + 1 + 1 + 1 = 4, así que √4 = **2**. A la regla no le importa cuántos números haya.

**4. Coseno y ángulo.**
- a) a · b = 1·0 + 1·1 + 0·1 = **1**. ‖a‖ = √(1 + 1 + 0) = **√2 ≈ 1.41**. ‖b‖ = √(0 + 1 + 1) = **√2 ≈ 1.41**.
- b) cos φ = 1 ÷ (√2 × √2) = 1 ÷ 2 = **0.5**. El ángulo con coseno 0.5 es **φ = 60°**.
- c) 3 × 4 × cos 60° = 12 × 0.5 = **6**.

**5. Predice primero: la prueba de escala.**
- a) Tu respuesta. **La intuición equivocada más común:** que cambian los dos, porque el vector cambió. **La creencia que hay detrás:** un vector cuatro veces más largo es otra cosa, así que todo lo que se calcule con él tiene que cambiar también. Solo cambia el producto punto. La dirección no cambió, y el coseno mide solo la dirección.
- b) 4a · b = 4·0 + 4·1 + 0·1 = **4**. Antes, a · b era 1, así que el producto punto es **cuatro veces más grande**. ‖4a‖ = √(16 + 16 + 0) = √32 = 4√2 ≈ 5.66. cos φ = 4 ÷ (4√2 × √2) = 4 ÷ 8 = **0.5**, **igual** que antes. El producto punto crece con el largo; el coseno divide los largos, así que solo queda la dirección. Es la prueba de escala del video, y por eso dividimos entre los largos.

**6. ¿Cuál se parece "más"?**
- a) q · c₁ = 1·1 + 1·1 + 0·0 = **2**. q · c₂ = 1·6 + 1·0 + 0·6 = **6**. El producto punto tal cual prefiere a **c₂**, solo porque c₂ es largo.
- b) ‖q‖ = √2, ‖c₁‖ = √2, ‖c₂‖ = 6√2. cos(q, c₁) = 2 ÷ (√2 × √2) = 2 ÷ 2 = **1**. cos(q, c₂) = 6 ÷ (√2 × 6√2) = 6 ÷ 12 = **0.5**. El coseno prefiere a **c₁**.
- c) **c₁**: su coseno es 1, así que el ángulo es de 0°. c₂ es un vector largo que se aparta 60° de q (coseno 0.5). Cuando quieres "qué tanto se parecen en dirección", usa el coseno, no el producto punto tal cual.

**7. Encuentra el error.**
- a) x · y = 100·100 + 1·(−1) + (−1)·1 = 10,000 − 1 − 1 = 9,998. ‖x‖ = ‖y‖ = √(10,000 + 1 + 1) = √10,002 ≈ 100.01. cos φ = 9,998 ÷ (√10,002 × √10,002) = 9,998 ÷ 10,002 ≈ **0.9996**. El número del estudiante está bien: el coseno es casi 1.
- b) (1, −1) · (−1, 1) = −1 − 1 = −2. Los dos tienen norma √2, así que cos φ = −2 ÷ 2 = **−1**. Sin la primera coordenada enorme, apuntan en direcciones exactamente opuestas.
- c) El número está bien; la conclusión no. Una sola coordenada enorme domina el coseno y esconde todo lo demás. Es el efecto de las dimensiones rebeldes que el episodio reporta para la última capa de GPT-2 (Ethayarajh, 2019; Timkey y van Schijndel, 2021): dos palabras al azar pueden sacar un coseno cercano a 1. Un coseno alto es una pista por revisar, no una prueba de que el significado sea parecido.

**8. Una oración es un producto (del episodio 1).**
- a) 0.20 × 0.50 = 0.10, y luego 0.10 × 0.25 = **0.025**.
- b) Cada factor es menor que 1, así que cada token nuevo hace más chico el producto. Por eso las oraciones largas tienen probabilidades diminutas, y por eso el episodio 4 cambia a logaritmos.

**9. Búsqueda con vectores unitarios.**
- a) ‖q‖ = √2, así que q̂ = (1/√2, 1/√2, 0) ≈ (0.707, 0.707, 0). ‖c₂‖ = 6√2, así que ĉ₂ = (1/√2, 0, 1/√2) ≈ (0.707, 0, 0.707).
- b) q̂ · ĉ₂ = 0.707 × 0.707 + 0 + 0 = **0.5**. Es el cos(q, c₂) del problema 6.
- c) Cuando todos los vectores tienen largo 1, los dos largos de la fórmula del coseno valen 1, así que el producto punto tal cual **es** el coseno. Una búsqueda rápida por producto punto ordena entonces solo por dirección, y un documento largo ya no gana nada más por ser largo.
