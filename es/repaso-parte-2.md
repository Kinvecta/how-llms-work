# Repaso de la parte II: episodios 7 al 13, mezclados

Nueve problemas, uno de cada tipo de habilidad de la parte II, en orden revuelto. Cada uno trae una pista y una respuesta resuelta. Resuélvelos en unos 35 minutos, con lápiz y calculadora. Si alguno se te complica, la respuesta te dice a qué episodio regresar.

Si todavía no haces la parte I, empieza con el [repaso de la parte I](repaso-parte-1.md) y el [reto de la parte I](interactivo/reto-parte-1.html).

## Problemas

**1. El factor.** El valle es f(z) = 3z² (κ = 3), η = 0.2, y empiezas en z = 1. Encuentra el factor y z después de los pasos 1, 2 y 3. ¿Se asienta?

> **Pista.** El factor es 1 − 2ηκ. La caminata se asienta cuando 0 < η < 1/κ.

**2. ¿Qué conjunto?** Tienes 1,000 oraciones etiquetadas. Apartas 100 como conjunto de prueba y luego divides el resto 80 a 20 entre entrenamiento y validación. ¿Cuántas quedan en cada uno? ¿Con qué conjunto se elige la tasa de aprendizaje, y cuál se lee una sola vez?

> **Pista.** Primero aparta el conjunto de prueba.

**3. La pérdida para números.** Tres puntos (1, 1), (2, 3), (3, 4) y la recta W = 1.5, β = 0. Encuentra el error cuadrático medio.

> **Pista.** Primero los errores (punto menos recta), luego elévalos al cuadrado, luego promedia.

**4. La pelota.** Un tramo plano tiene un empujón constante de 1 (en diezmilésimas) y γ = 3/4. Encuentra v después de los pasos 1, 2 y 3, con fracciones exactas, y la velocidad máxima.

> **Pista.** v ← γ·v + empujón, empezando en 0. La velocidad máxima es empujón ÷ (1 − γ).

**5. ¿Media o suma?** Una pérdida es una media de N = 4 términos, y η = 0.05 funciona. Alguien la reescribe como suma y se queda con η = 0.05. ¿A qué tamaño de paso en la media equivale eso? ¿Qué η en la suma da lo mismo que el original?

> **Pista.** Un tamaño de paso η en la suma actúa como N × η en la media.

**6. Dos caminos.** Un modelo les da a dos palabras las probabilidades 0.5 y 0.2. Encuentra la verosimilitud y luego la pérdida por el camino 1 (logaritmo del producto, dividido entre N). Después encuéntrala por el camino 2 (media de las sorpresas). Luego encuentra la perplejidad. (ln 2 = 0.693, ln 5 = 1.609, ln 10 = 2.303).

> **Pista.** La verosimilitud es el producto. La pérdida es −(1/N) ln de ese producto. La perplejidad es e<sup>pérdida</sup>.

**7. ¿Atorado, o solo lento?** El punto silla es z₁² − 3z₂², así que las pendientes son 2z₁ y −6z₂. Toma η = 0.1 y empieza en (1, 0.01). Encuentra el factor de cada perilla y el primer paso en el que z₂ supera 1. (ln 100 = 4.605 y ln 1.6 = 0.470).

> **Pista.** Cada paso multiplica z₂ por 1 + 6η. Necesitas que 0.01 × (factor)ᵏ sea mayor que 1.

**8. El cargo.** La pérdida de los datos para una perilla es (z − 4)². Súmale el cargo λz² con λ = 3. ¿Dónde está el fondo? Conforme crece λ, ¿es más probable que el modelo se sobreajuste o que se subajuste?

> **Pista.** Suma las dos pendientes, iguala la suma a cero y despeja z.

**9. Encuentra el error.** Sam trabaja en el tazón f = z₁² + 4z₂², empezando en (1, 0.1), con η = 0.3. Después del paso 1, la altura baja de 1.04 a 0.2384, y Sam dice:

> η = 0.3 es una buena tasa de aprendizaje.

Revisa los factores y luego da los pasos 2 y 3. ¿Qué salió mal?

> **Pista.** Los factores son 1 − 2η para z₁ y 1 − 8η para z₂. Revisa el tamaño de cada uno.

## Respuestas

<details>
<summary><strong>Mostrar las respuestas</strong> (primero intenta los problemas)</summary>

**1. El factor.**
1 − 2 × 0.2 × 3 = 1 − 1.2 = **−0.2**. Desde z = 1: **−0.2**, luego **0.04**, luego **−0.008**. Brinca de un lado al otro y se va encogiendo. La regla: 1/κ = 1/3 ≈ 0.333, y 0.2 está entre 0 y 0.333, así que **se asienta**. (Episodio 9).

**2. ¿Qué conjunto?**
Prueba: **100**. Las 900 que quedan se dividen 80 a 20: entrenamiento **720**, validación **180**. Con la validación se elige la tasa de aprendizaje (y el paso en el que te detienes). El conjunto de prueba se lee **una sola vez**, al final. (Episodio 13).

**3. La pérdida para números.**
La recta dice 1.5, 3 y 4.5. Los errores son −0.5, 0 y −0.5. Los cuadrados son 0.25, 0 y 0.25. La media es 0.5 ÷ 3 = **1/6 ≈ 0.167**. (Episodio 7).

**4. La pelota.**
Paso 1: 3/4 × 0 + 1 = **1**. Paso 2: 3/4 × 1 + 1 = **7/4**. Paso 3: 3/4 × 7/4 + 1 = 21/16 + 1 = **37/16**. La velocidad máxima es 1 ÷ (1 − 3/4) = **4**, cuatro veces el paso del caminante. (Episodio 12).

**5. ¿Media o suma?**
Quedarte con 0.05 en la suma equivale a 4 × 0.05 = **0.2** en la media, cuatro veces lo que funcionaba. Para que dé lo mismo que el original, usa η = 0.05 ÷ 4 = **0.0125** en la suma. (Episodio 10).

**6. Dos caminos.**
La verosimilitud es 0.5 × 0.2 = **0.1**. Camino 1: −ln 0.1 = 2.303, que entre 2 da **1.151**. Camino 2: las sorpresas son 0.693 y 1.609, y su media también es **1.151**. La perplejidad es e<sup>1.151</sup> = **3.16**. Comprobación: 1 ÷ √0.1 = 3.16. (Episodios 7 y 8).

**7. ¿Atorado, o solo lento?**
z₁ se multiplica por 1 − 2η = **0.8**. z₂ se multiplica por 1 + 6η = **1.6**. Necesitamos 0.01 × 1.6<sup>k</sup> > 1, así que k > 4.605 ÷ 0.470 ≈ 9.8: el primer paso es el **10**. Hasta entonces z₂ es pequeño y la pérdida se ve casi plana; las perillas se siguen moviendo. (Episodio 11).

**8. El cargo.**
La pendiente es 2(z − 4) + 2 × 3 z = 2z − 8 + 6z = 8z − 8 = 0, así que z = **1**. Coincide con 4 ÷ (1 + λ) = 4 ÷ 4 = 1. Una λ más grande jala el fondo hacia 0, así que, conforme crece λ, es más probable que el modelo se **subajuste**, y que se sobreajuste cuando λ es demasiado chica. (Episodio 13).

**9. Encuentra el error.**
Los factores son 1 − 0.6 = 0.4 para z₁ y 1 − 2.4 = **−1.4** para z₂. Paso 1: (0.4, −0.14), altura 0.2384. Paso 2: (0.16, 0.196), altura 0.1793. Paso 3: (0.064, −0.2744), altura **0.3053**, que es más arriba. La perilla empinada tiene un factor mayor que 1 en tamaño, así que se va a disparar aunque los dos primeros pasos hayan bajado. El límite es 1/κ = 1/4, y 0.3 está por encima. Juzga una tasa de aprendizaje por sus factores, no por un solo paso. (Episodio 9, con la lección del episodio 11: un buen comienzo no quiere decir que ya terminó).

</details>
