# Episodio 11, práctica: Dónde se atora el descenso de gradiente

**Necesitas:** lápiz y papel. Una calculadora ayuda con los problemas 3 y 8. **Tiempo:** los problemas básicos (1 a 5) toman unos 20 minutos, y los de reto (6 a 8), unos 15 más. Los problemas 9 y 10 son opcionales.

**Regresa a:** la [página del episodio](README.md) · [mira el video (en inglés)](https://youtu.be/eEh0VeqEbX4) · [el episodio en una página](summary.md)

Los mismos métodos del video, con números nuevos. Los problemas empiezan fáciles y se van poniendo más difíciles. Anota tu respuesta antes de revisar las respuestas al final de la página. Lee primero el problema 0: está resuelto completo. El problema 1 está resuelto a la mitad, así que tú lo terminas. ¿Te atoraste? Cada problema tiene una pista abajo.

## Antes de empezar

- El descenso de gradiente se detiene donde la pendiente es cero, y ese no siempre es el fondo.
- Un paso es η × pendiente, y se da cuesta abajo.
- Una pendiente escrita como un producto de piezas es cero en cuanto cualquiera de las piezas es cero.
- El mínimo global es el punto más bajo de todos; un mínimo local es un valle que solo es el más bajo de su propio vecindario.

Esta hoja usa un punto silla más empinado que el del video: la pérdida z₁² − 2z₂², con pendientes 2z₁ y −4z₂.

## Problema 0: resuelto para ti

**La pregunta.** El punto silla del episodio es z₁² − z₂², con pendientes 2z₁ y −2z₂. Toma η = 0.25 y empieza en (1, 0.001). ¿Cómo cambia cada perilla en cada paso, y cuántos pasos hacen falta para que z₂ pase de 1? (Números del episodio.)

**Paso 1: los factores.** Para z₁ restamos 0.25 × 2z₁ = 0.5z₁, así que z₁ se multiplica por 1 − 0.5 = **½**. Para z₂ la pendiente es −2z₂, así que al restar 0.25 × (−2z₂) se suma 0.5z₂, y z₂ se multiplica por 1 + 0.5 = **1.5**.

**Paso 2: los primeros pasos.** (1, 0.001) se vuelve (0.5, 0.0015), y luego (0.25, 0.00225).

**Paso 3: ¿qué tan rápido crece z₂?** Seis pasos multiplican z₂ por 1.5⁶ = 11.4, más o menos un cero más. Así que z₂ gana un cero más o menos cada 6 pasos.

**Paso 4: ¿cuántos ceros?** De 0.001 a 1 son tres ceros, así que 3 × 6 = **18 pasos**. Comprobación: 0.001 × 1.5¹⁷ = 0.985 sigue por debajo de 1, y 0.001 × 1.5¹⁸ = 1.478 está por encima. Así que z₂ pasa de 1 por primera vez en el paso 18.

## Problemas

### Básicos: problemas 1 a 5 (unos 20 minutos)

**1. Lee las pendientes.** Resuelto a la mitad: el primer punto ya está hecho. En el punto silla z₁² − 2z₂², las pendientes son 2z₁ y −4z₂. ¿Cuáles son las dos pendientes en (3, 1)? ¿En (0.5, 0)? ¿En (0, 0)? En (0, 0), ¿esto es un valle?

*Ya resuelto:* en (3, 1) las pendientes son 2 × 3 = 6 y −4 × 1 = −4.

*Tu turno:* haz (0.5, 0) y (0, 0). Luego decide si el terreno plano en (0, 0) es un valle.

> **Pista.** Pon cada punto en las dos pendientes. Para la última parte, pregúntate si el suelo se curva hacia arriba en las dos direcciones.

En código: [notebook, paso 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb).

**2. Dos pasos por el punto silla.** Toma η = 0.25 y empieza en (1, 0.01). ¿Qué hace un paso con z₁, y qué hace con z₂? Escribe los dos factores. Luego encuentra (z₁, z₂) y la pérdida z₁² − 2z₂² en el inicio, después del paso 1 y después del paso 2.

> **Pista.** Cada perilla se multiplica por su propio factor: 1 menos η por el coeficiente de la pendiente. Para z₂ la pendiente tiene un signo menos, así que cuida el signo.

En código: [notebook, paso 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb), [notebook, paso 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb).

**3. Predice primero.** Ahora empieza en (1, 0.0001). En el problema 2, z₂ se multiplicaba por el mismo factor en cada paso. Antes de calcular, adivina: ¿más o menos cuántos pasos hasta que z₂ pase de 1? (Una pista para adivinar: si z₂ se duplica, ¿cuántas duplicaciones la hacen diez veces más grande? Usa 2 × 2 × 2 = 8 y 2 × 2 × 2 × 2 = 16.) Luego comprueba duplicando, y di cuántos pasos toma exactamente.

> **Pista.** Cada duplicación es ×2, y ×10 toma más o menos 3 duplicaciones. Cuenta cuántos dieces necesitas para ir de 0.0001 a 1.

Compruébalo en vivo: [Misión 2, "El paso del escape"](https://kinvecta.github.io/how-llms-work/es/11/playground.html#saddle&m=2). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb).

**4. El tramo plano.** En un tramo plano la pendiente es 0.004 en todas partes. Con η = 0.05, ¿qué tan lejos llega un paso? ¿Cuántos pasos toma una distancia de 1? ¿Y si reduces η a la mitad?

> **Pista.** Un paso es η × pendiente. Distancia ÷ paso = número de pasos. Reducir η a la mitad reduce el paso a la mitad.

Compruébalo en vivo: [Misión 3, "Reduce la tasa de aprendizaje a la mitad"](https://kinvecta.github.io/how-llms-work/es/11/playground.html#flat-stretch&m=3). En código: [notebook, paso 9](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb).

**5. Dos valles, los lugares planos.** La pérdida es L(z) = 3z⁴ − 8z³ − 18z² + 135. Su pendiente es 12z³ − 24z² − 36z.

- a) Factoriza la pendiente como 12z (z − 3)(z + 1). ¿Dónde es cero la pendiente?
- b) Encuentra la pérdida en cada uno de esos lugares. ¿Cuál es el valle profundo, cuál es la cima, cuál es el valle poco profundo?

> **Pista.** Un producto es cero cuando cualquier pieza es cero, así que iguala a cero cada pieza de 12z(z − 3)(z + 1). Luego pon cada z en L.

En código: [notebook, paso 11](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb), [notebook, paso 12](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb).

### Reto: problemas 6 a 8 (unos 15 minutos más)

**6. Dos caminatas.** Toma η = 0.01. Para cada inicio, z = 0.5 y z = −0.5, encuentra la pendiente con la forma factorizada, hacia dónde es cuesta abajo y dónde cae un paso. Luego di en qué valle termina cada caminata, y su pérdida.

> **Pista.** Usa la forma factorizada: multiplica las tres piezas en el punto de inicio. Una pendiente positiva quiere decir que cuesta abajo es hacia la izquierda.

Compruébalo en vivo: [Misión 1, "¿Qué valle?"](https://kinvecta.github.io/how-llms-work/es/11/playground.html#two-valleys&m=1). En código: [notebook, paso 13](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb), [notebook, paso 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb).

**7. El valle equivocado.** En la curva del problema 5, L(z) = 3z⁴ − 8z³ − 18z² + 135, con η = 0.01, empieza en z = −2. Encuentra la pendiente, dónde cae un paso y en qué valle se asentará la caminata. Nombra una cosa que podrías cambiar para llegar a pérdida 0.

> **Pista.** El mismo método desde z = −2: la pendiente, luego el paso, luego de qué lado de la cima terminas. ¿Qué clase de cambio podría llevar al caminante al otro lado?

Compruébalo en vivo: [Misión 4, "Salta la cima de suerte"](https://kinvecta.github.io/how-llms-work/es/11/playground.html#two-valleys&m=4). En código: [notebook, paso 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb), [notebook, paso 15](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb).

**8. Encuentra el error.** Ravi corre el punto silla z₁² − 2z₂² con η = 0.25 desde (1, 0.0001). Anota la pérdida en algunos pasos:

| Paso | 0 | 1 | 2 | 3 | 4 | 6 | 9 |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Pérdida | 1.0000 | 0.2500 | 0.0625 | 0.0156 | 0.0039 | 0.0002 | −0.0052 |

> Desde el paso 4 la pérdida está a menos de 0.01 de cero y ya casi no cambia. El entrenamiento terminó. Me detengo aquí.

¿Qué se le escapa a Ravi? Encuentra z₂ en el paso 9 y en el paso 14, y la pérdida en el paso 14. ¿Qué debió revisar?

> **Pista.** ¿Qué dice una pérdida plana sobre los pasos, y qué no dice sobre las perillas? Calcula z₂ = 0.0001 × 2ᵏ en los pasos 9 y 14.

Compruébalo en vivo: [Misión 1, "¿Parece terminado?"](https://kinvecta.github.io/how-llms-work/es/11/playground.html#saddle&m=1). En código: [notebook, paso 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb).

### De episodios anteriores

**9. Un valle con κ = 4 (del episodio 9).** El valle es f(z) = 4z² (κ = 4).
- a) ¿Con qué η se asienta la caminata?
- b) ¿η = 0.3 es seguro? Encuentra su factor.
- c) Desde z = 1, encuentra z después de los pasos 1, 2 y 3.

> **Pista.** El factor es 1 − 2ηκ, y la caminata se asienta cuando 0 < η < 1/κ.

### Para profesionales (opcional)

**10. ¿Cuánto tarda un punto silla en soltarte?** En un punto silla, z₂ se multiplica por 1.5 en cada paso (η = 0.25). Una corrida empieza con un empujoncito de 10⁻⁶ fuera de la cresta, y la pérdida parece plana mientras z₂ crece.
- a) ¿Más o menos cuántos pasos son, a unos 6 pasos por cada cero ganado?
- b) Encuentra el primer paso exacto en el que z₂ pasa de 1. (ln 10⁶ = 13.82 y ln 1.5 = 0.405.)
- c) Además de la pérdida, ¿qué registrarías para detectar una corrida así?

> **Pista.** z₂ después de k pasos es 10⁻⁶ × 1.5ᵏ. Necesitas que 1.5ᵏ llegue a 10⁶.

Compruébalo en vivo: [Misión 6, "Un empujoncito de una millonésima"](https://kinvecta.github.io/how-llms-work/es/11/playground.html#saddle&m=6). En código: [notebook, paso 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/notebook.ipynb).

## Respuestas

**1. Lee las pendientes.**
Las pendientes son 2z₁ y −4z₂.

- En (3, 1): 2 × 3 = **6** y −4 × 1 = **−4**.
- En (0.5, 0): 2 × 0.5 = **1** y −4 × 0 = **0**. La pendiente de z₂ es cero porque z₂ = 0 es la cresta.
- En (0, 0): **0** y **0**. El suelo es plano en todas las direcciones, pero no es un valle: z₁² es un valle, y −2z₂² es una colina. Es un punto silla.

**2. Dos pasos por el punto silla.**
Para z₁: se quita η × 2z₁ = 0.25 × 2z₁ = 0.5 z₁, así que z₁ se multiplica por 1 − 0.5 = **½**. Para z₂: la pendiente es −4z₂, así que restamos 0.25 × (−4z₂) = −z₂, lo que suma z₂. z₂ se multiplica por 1 + 1 = **2**. (En general el factor en la colina es 1 + 4η, mayor que 1 para cualquier η por encima de cero.)

- Inicio (1, 0.01): pérdida = 1 − 2 × 0.0001 = **0.9998**.
- Paso 1: (0.5, 0.02). Pérdida = 0.25 − 2 × 0.0004 = 0.25 − 0.0008 = **0.2492**.
- Paso 2: (0.25, 0.04). Pérdida = 0.0625 − 2 × 0.0016 = 0.0625 − 0.0032 = **0.0593**.

**3. Predice primero.**
**La suposición equivocada más común:** miles de pasos, porque 0.0001 es muy chico. **La creencia que hay detrás:** el crecimiento suma una cantidad fija en cada paso. Aquí multiplica, así que un inicio diminuto se pone al corriente rápido. z₂ se duplica en cada paso. Hacerse diez veces más grande toma unas 3.3 duplicaciones (8 no alcanza, 16 es demasiado), así que cada 3 o 4 pasos z₂ gana un cero. De 0.0001 a 1 son cuatro ceros, así que una estimación de 4 × 3.3 ≈ **13**.

Comprueba duplicando: 0.0001 × 2¹³ = 0.8192, que sigue por debajo de 1. 0.0001 × 2¹⁴ = 1.6384, por encima de 1. Así que z₂ pasa de 1 en el paso **14**.

**4. El tramo plano.**
Un paso = 0.05 × 0.004 = **0.0002**. Una distancia de 1 toma 1 ÷ 0.0002 = **5,000** pasos. Con η = 0.025, un paso es 0.0001, así que toma **10,000** pasos. Reducir η a la mitad duplica la espera. Ese es el costo del que advirtió el episodio 9: "una tasa de aprendizaje más chica siempre es más segura" es un mito.

**5. Dos valles, los lugares planos.**
- a) 12z³ − 24z² − 36z = 12z (z² − 2z − 3) = 12z (z − 3)(z + 1). Un producto es cero cuando cualquier pieza es cero: z = **0**, z = **3** o z = **−1**.

(b)

- z = −1: 3 × 1 = 3; −8 × (−1) = +8; −18 × 1 = −18; 3 + 8 − 18 = −7; −7 + 135 = **128**.
- z = 0: todos los términos con z desaparecen, así que la pérdida es **135**.
- z = 3: 3 × 81 = 243; 8 × 27 = 216; 18 × 9 = 162; 243 − 216 − 162 = −135; −135 + 135 = **0**.

La pérdida 0 en z = 3 es el valle profundo (mínimo global). La pérdida 135 en z = 0 es la cima. La pérdida 128 en z = −1 es el valle poco profundo (mínimo local). La pendiente es cero en los tres, así que solo las alturas los distinguen.

**6. Dos caminatas.**
- Inicio z = 0.5: 12z = 6; z − 3 = −2.5; z + 1 = 1.5. 6 × (−2.5) = −15; −15 × 1.5 = **−22.5**. Pendiente negativa, así que cuesta abajo es hacia la derecha. El paso es 0.01 × 22.5 = 0.225, así que cae en 0.5 + 0.225 = **0.725**. La caminata se asienta en z = 3, pérdida **0**.
- Inicio z = −0.5: 12z = −6; z − 3 = −3.5; z + 1 = 0.5. (−6) × (−3.5) = 21; 21 × 0.5 = **10.5**. Pendiente positiva, así que cuesta abajo es hacia la izquierda. El paso es 0.105, así que cae en −0.5 − 0.105 = **−0.605**. La caminata se asienta en z = −1, pérdida **128**.

Los dos inicios están a una distancia de 1, y la cima en 0 queda entre ellos. Nada en la regla sabe que el otro valle existe.

**7. El valle equivocado.**
En z = −2: 12z = −24; z − 3 = −5; z + 1 = −1. (−24) × (−5) = 120; 120 × (−1) = **−120**. Pendiente negativa, así que cuesta abajo es hacia la derecha. El paso es 0.01 × 120 = 1.2, así que cae en −2 + 1.2 = **−0.8**. Eso queda justo a la derecha del valle poco profundo en −1, y la caminata se asienta en z = −1, pérdida **128**. Para llegar a pérdida 0 podrías empezar en algún lugar a la derecha de la cima (como 0.5), o usar un paso más grande que por suerte salte la cima (suerte, no un plan), o usar algo que te lleve por encima de la cima, que es la idea del siguiente episodio. Si te lleva al valle correcto es otra pregunta.

**8. Encuentra el error.**
Ravi lee una curva de pérdida plana como terminada. La pérdida es plana porque z₁² se encogió hasta casi nada y z₂ todavía es diminuta, pero z₂ nunca dejó de duplicarse. En el paso 9, z₂ = 0.0001 × 2⁹ = **0.0512**, y 2 × 0.0512² = 0.0052, así que la pérdida es −0.0052. En el paso 14, z₂ = **1.6384** y la pérdida es más o menos −2 × 1.6384² ≈ **−5.37**, porque z₁² ya es casi nada. Este terreno de juguete no tiene piso, así que lee el número como una altura; una pérdida de verdad no puede bajar de cero. Debió revisar si las perillas todavía se mueven: una curva plana dice que los pasos dejaron de ayudar, no por qué.

**9. Un valle con κ = 4 (del episodio 9).**
- a) 0 < η < 1/κ = **1/4**.
- b) El factor es 1 − 2 × 0.3 × 4 = 1 − 2.4 = **−1.4**. Su tamaño es mayor que 1 (y 0.3 es mayor que 0.25), así que **no** es seguro.
- c) z = **−1.4**, luego **1.96**, luego **−2.744**. Salta de un lado a otro y cada salto es 1.4 veces más grande: se dispara.

**10. ¿Cuánto tarda un punto silla en soltarte?**
- a) Seis ceros por ganar, a unos 6 pasos cada uno: unos **36** pasos.
- b) 1.5ᵏ = 10⁶ da k = 13.82 ÷ 0.405 ≈ 34.1, así que el primer paso entero por encima es **35**. (El punto silla del episodio necesita 18 pasos desde un empujoncito de 10⁻³, y un empujoncito más chico solo retrasa el escape.)
- c) Qué tanto se mueven las perillas en cada paso, o las perillas mismas. Una pérdida plana con perillas que crecen es la señal de alarma.
