# Empieza donde estás

No tienes que empezar en el episodio 1. Cada episodio se apoya en el anterior, así que la pregunta es sencilla: ¿cuál es lo primero que todavía no sabes hacer? Esta página te da trece pruebas cortas, una por episodio, para que encuentres ese punto en unos diez minutos, con lápiz y papel.

## Cómo usarla

1. Recorre la lista en orden. En cada una, resuelve la prueba en papel. No uses calculadora y no veas la respuesta antes.
2. Abre la respuesta. Si te salió, o le atinaste salvo por el redondeo, sigue con la siguiente. Si adivinaste o te atoraste, detente.
3. Lee la regla de abajo.

**La regla: empieza en el primer episodio cuya prueba no pudiste resolver.** Si pudiste con las trece, adelántate: los [notebooks para adelantarte](../notebooks/) de los episodios 14 al 20 ya están listos (en inglés).

Cada prueba usa números de la página de su episodio, así que esa página muestra el mismo trabajo completo. Si quieres todo el curso en orden, o solo una parte, salta a [las tres rutas ya armadas](#las-tres-rutas-ya-armadas).

## Las trece pruebas

### 1. Lo que entrega el modelo (episodio 1)

**La pregunta.** ¿Puedes decir qué te devuelve un modelo de lenguaje en cada paso, y dónde está guardado su "conocimiento"?

**Inténtalo (más o menos un minuto).** GPT-2 small tiene un vocabulario de 50,257 tokens. Después de "The cat sat on the" ("El gato se sentó en el"), ¿cuántos números regresan y cuánto suman? Otro modelo tiene 70 mil millones de parámetros, guardados a 2 bytes cada uno: ¿qué tamaño tiene su archivo?

<details><summary>Respuesta</summary>

50,257 números, una probabilidad por token, que suman 1. El archivo pesa 70 mil millones × 2 bytes = 140 GB. El conocimiento está en esos parámetros, no en las más o menos 500 líneas de código que los corren. (El episodio 1 muestra que "mat" ("tapete") sale en el lugar 31 con 0.40%, así que el modelo calcula una distribución; no busca una oración guardada).

</details>

¿No pudiste? Empieza en el [episodio 1](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/). Enseña lo que te da la única ecuación, p(siguiente token | prefijo).

### 2. Producto punto y coseno (episodio 2)

**La pregunta.** ¿Puedes calcular un producto punto a mano, y decir qué ignora la similitud coseno?

**Inténtalo (más o menos un minuto).** gato = (1, 1, 0) y tapete = (1, 0, 0). Encuentra gato · tapete y el coseno del ángulo entre los dos. Luego triplica gato a (3, 3, 0): ¿cuál de los dos números cambia?

<details><summary>Respuesta</summary>

gato · tapete = 1·1 + 1·0 + 0·0 = **1**. Las longitudes son ‖gato‖ = √2 y ‖tapete‖ = 1, así que el coseno es 1 ÷ (√2 × 1) ≈ **0.71** (45°). Con gato′ = (3, 3, 0), el producto punto se vuelve **3**, pero el coseno se queda en **0.71**: el coseno divide entre las longitudes y solo conserva la dirección.

</details>

¿No pudiste? Empieza en el [episodio 2](Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/). Enseña a multiplicar las entradas que se corresponden y sumar, y qué hace dividir entre las longitudes.

### 3. Matriz por vector (episodio 3)

**La pregunta.** ¿Puedes pasar un vector por una capa h = Wu + β?

**Inténtalo (más o menos un minuto).** W = [[1, 0, 0], [0, 2, 1]], β = (0, 1) y u = gato = (1, 1, 0). Encuentra Wu + β. ¿Qué forma tiene W?

<details><summary>Respuesta</summary>

Cada salida es una fila de W multiplicada en producto punto por u: (1·1 + 0·1 + 0·0, 0·1 + 2·1 + 1·0) = (1, 2). Suma β: **(1, 3)**. W recibe 3 números y entrega 2, así que es de **2×3**.

</details>

¿No pudiste? Empieza en el [episodio 3](Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/). Enseña que cada salida es un producto punto, y la regla de las formas.

### 4. Softmax (episodio 4)

**La pregunta.** ¿Puedes convertir tres puntuaciones en probabilidades con softmax, y decir qué pasa si le sumas 5 a cada puntuación?

**Inténtalo (más o menos un minuto).** El softmax de las puntuaciones (0, 1, 2), a mano (e⁰ = 1, e¹ ≈ 2.718, e² ≈ 7.389). Luego el de (5, 6, 7).

<details><summary>Respuesta</summary>

Suma = 1 + 2.718 + 7.389 ≈ 11.107. Las probabilidades son **0.090, 0.245, 0.665**. Para (5, 6, 7) son **los mismos tres números**: sumar 5 multiplica cada término y el total por e⁵, que se cancela. Solo importan las diferencias entre puntuaciones.

</details>

¿No pudiste? Empieza en el [episodio 4](Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/). Enseña a exponenciar, sumar y dividir, y por qué solo cuentan las diferencias.

### 5. Una pendiente (episodio 5)

**La pregunta.** ¿Puedes encontrar la pendiente de z² en z = 3, por el camino lento y con la regla de la potencia?

**Inténtalo (más o menos un minuto).** Encuentra la pendiente de f(z) = z² entre z = 3 y z = 3 + paso, con pasos de 1, 0.1 y 0.01. ¿A qué número se acercan? ¿Qué dice la regla de la potencia?

<details><summary>Respuesta</summary>

f(3) = 9. Paso 1: (16 − 9) ÷ 1 = **7**. Paso 0.1: (9.61 − 9) ÷ 0.1 = **6.1**. Paso 0.01: (9.0601 − 9) ÷ 0.01 = **6.01**. Se acercan a **6**, que es lo que la regla de la potencia da directo: 2z = 2 × 3. Cada pendiente es 2z más el paso.

</details>

¿No pudiste? Empieza en el [episodio 5](Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/). Enseña la derivada como la pendiente a la que se acercan las pendientes de las secantes.

### 6. El gradiente y un paso (episodio 6)

**La pregunta.** ¿Puedes encontrar un gradiente a mano y dar un paso en contra de él?

**Inténtalo (más o menos un minuto).** En el tazón f(z₁, z₂) = z₁² + 2z₂², encuentra la altura y el gradiente en (1, 1). Luego da el paso a (1, 1) − 0.1 × (gradiente). ¿Cuál es la nueva altura?

<details><summary>Respuesta</summary>

Altura: 1 + 2 = **3**. Gradiente: (2z₁, 4z₂) = **(2, 4)**. El paso cae en (1 − 0.2, 1 − 0.4) = (0.8, 0.6), donde la altura es 0.64 + 2 × 0.36 = **1.36**: más abajo. (Con un paso de 1 en lugar de 0.1 caerías a una altura de 19).

</details>

¿No pudiste? Empieza en el [episodio 6](Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/). Enseña a juntar las derivadas parciales en un solo vector, y por qué un paso pequeño baja.

### 7. La pérdida (episodio 7)

**La pregunta.** ¿Puedes calcular un error cuadrático medio a mano?

**Inténtalo (más o menos un minuto).** Tres puntos: (u, y) = (1, 2), (2, 4), (3, 5). La recta es ŷ = 2u (W = 2, β = 0). Encuentra los errores y el error cuadrático medio.

<details><summary>Respuesta</summary>

Predicciones: 2, 4, 6. Errores y − ŷ: 0, 0, −1. Cuadrados: 0, 0, 1. Suma 1, dividida entre N = 3: **MSE = 1/3 ≈ 0.333**. (La recta B, con W = 1.5 y β = 2/3, falla los tres puntos, pero su MSE es 1/18, seis veces más chico).

</details>

¿No pudiste? Empieza en el [episodio 7](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/). Enseña a predecir, sacar el error, elevar al cuadrado, sumar y dividir entre N.

### 8. La verosimilitud (episodio 8)

**La pregunta.** ¿Puedes sacar la pérdida a partir de la verosimilitud?

**Inténtalo (más o menos un minuto).** Un modelo les da a las dos palabras observadas las probabilidades 0.30 y 0.60. Multiplícalas, saca menos el logaritmo natural y divide entre 2.

<details><summary>Respuesta</summary>

0.30 × 0.60 = **0.18**. −ln 0.18 = **1.715**. Entre 2: **0.857**. Es el mismo número que sale de promediar las dos sorpresas, (1.204 + 0.511) ÷ 2. Maximizar la verosimilitud es minimizar esta pérdida.

</details>

¿No pudiste? Empieza en el [episodio 8](Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/). Enseña los pasos: verosimilitud, logaritmo, dividir entre N, cambiar el signo.

### 9. Por qué rebota una tasa de aprendizaje grande (episodio 9)

**La pregunta.** ¿Sabes por qué rebota una tasa de aprendizaje demasiado grande?

**Inténtalo (más o menos un minuto).** En el valle f(z) = z² (κ = 1), un paso es z ← (1 − 2η) z. Empieza en z = 1 con η = 1.25. ¿Cuánto vale z después de los pasos 1, 2 y 3? ¿Con qué η se asienta?

<details><summary>Respuesta</summary>

El factor es 1 − 2 × 1.25 = −1.5, así que z va **−1.5, 2.25, −3.375**: cada paso cae del otro lado, 1.5 veces más lejos. Se asienta exactamente cuando 0 < η < 1/κ, aquí 0 < η < 1. Con η = 1 el factor es −1 y rebota entre −1 y 1 para siempre.

</details>

¿No pudiste? Empieza en el [episodio 9](Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/). Enseña el factor 1 − 2ηκ y lo que le hace a tu distancia del fondo.

### 10. La media contra la suma (episodio 10)

**La pregunta.** ¿Puedes encontrar las pendientes de un punto y decir en qué se distingue la suma de la media?

**Inténtalo (más o menos un minuto).** En la recta A (W = 2, β = 0), el punto 3 tiene entrada 3 y error −1. Su pendiente para W es −2 × entrada × error, y para β es −2 × error. Encuentra las dos. Los puntos 1 y 2 tienen error 0. ¿Cuánto valen la media y la suma de los gradientes de los tres puntos?

<details><summary>Respuesta</summary>

Punto 3: pendiente para W, −2 × 3 × (−1) = **6**; pendiente para β, −2 × (−1) = **2**. Los puntos 1 y 2 dan (0, 0), porque un error de 0 no jala hacia ningún lado. La media es (6, 2) ÷ 3 = **(2, 2/3)** y la suma es **(6, 2)**: la misma dirección, exactamente N = 3 veces más larga. Así que, con la suma, el mismo tamaño de paso actúa como un paso 3 veces más grande.

</details>

¿No pudiste? Empieza en el [episodio 10](Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/). Enseña que la pendiente de un promedio es el promedio de las pendientes, y lo que le hace al valle sumar en lugar de promediar.

### 11. Una curva de pérdida plana (episodio 11)

**La pregunta.** ¿Sabes por qué una curva de pérdida plana no quiere decir que el entrenamiento terminó?

**Inténtalo (más o menos un minuto).** En el punto silla z₁² − z₂² con η = 0.25, el paso multiplica z₁ por 1 − 2η y z₂ por 1 + 2η. Encuentra los dos factores. Empezando en (1, 0.001), ¿cuántos pasos pasan hasta que z₂ supera 1?

<details><summary>Respuesta</summary>

Factores: **0.5** para z₁ y **1.5** para z₂. z₂ supera 1 en el **paso 18** (0.001 × 1.5¹⁸ ≈ 1.48). Mientras tanto z₁² es casi 0, así que la pérdida se queda cerca de cero más o menos del paso 4 al paso 11, mientras z₂ sigue creciendo sin hacer ruido. Una curva plana dice que los pasos dejaron de ayudar, no por qué. Una η más chica no arregla un factor mayor que 1; solo hace la salida más lenta.

</details>

¿No pudiste? Empieza en el [episodio 11](Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/). Enseña que pendiente cero no siempre es el fondo, y el factor 1 + 2η.

### 12. El momentum (episodio 12)

**La pregunta.** ¿Puedes aplicar la regla del momentum, o impulso, durante tres pasos?

**Inténtalo (más o menos un minuto).** La regla es v ← γ·v + η × pendiente, y luego z ← z − v, con v empezando en 0. En el tramo plano la pendiente es 0.001, η = 0.1 y γ = 0.9. Contando en diezmilésimas, ¿cuánto vale el empujón, y cuánto vale v después de los pasos 1, 2 y 3? ¿En qué valor se estabiliza v?

<details><summary>Respuesta</summary>

El empujón es 0.1 × 0.001 = 0.0001, que es **1** en diezmilésimas. v va 0.9 × 0 + 1 = **1**, luego 0.9 × 1 + 1 = **1.9**, luego 0.9 × 1.9 + 1 = **2.71**. Se estabiliza donde una décima parte de v es igual al empujón: empujón ÷ (1 − γ) = **10**, diez veces el paso del caminante.

</details>

¿No pudiste? Empieza en el [episodio 12](Episodio%2012%20-%20El%20momentum%2C%20a%20mano/). Enseña a conservar parte del último paso, y la velocidad máxima, empujón ÷ (1 − γ).

### 13. La pérdida de entrenamiento contra los datos nuevos (episodio 13)

**La pregunta.** ¿Puedes calcular una pérdida con datos reservados, y decir por qué no basta una pérdida de entrenamiento baja?

**Inténtalo (más o menos un minuto).** La pérdida de entrenamiento del memorizador es 0.016 y la del aprendiz es 1.204. Ahora toma un conjunto reservado de dos oraciones, una que termina en tapete y otra que termina en piso. Las sorpresas del aprendiz en ellas son 1.204 y 1.609; las del memorizador, 0.016 y 5.388. Encuentra las dos pérdidas con datos reservados. ¿Qué modelo usarías con texto nuevo?

<details><summary>Respuesta</summary>

Aprendiz: (1.204 + 1.609) ÷ 2 = 2.813 ÷ 2 ≈ **1.41**. Memorizador: (0.016 + 5.388) ÷ 2 = 5.404 ÷ 2 ≈ **2.70**. Usa **el aprendiz**: la pérdida de entrenamiento diminuta del memorizador se midió en la única oración con la que entrenó, y con texto nuevo le va peor. Una pérdida de entrenamiento baja, por sí sola, prueba muy poco.

</details>

¿No pudiste? Empieza en el [episodio 13](Episodio%2013%20-%20Generalizaci%C3%B3n/). Enseña a medir con datos que el modelo nunca ha visto, y los conjuntos de entrenamiento, validación y prueba.

## Las tres rutas ya armadas

Las duraciones salen de la página de cada episodio y son las de los videos en inglés; los videos en español de los episodios 1 al 6 duran un poco más. No incluyen el tiempo del trabajo con lápiz, que es justo lo que hace que se te quede.

### Desde cero

Empieza en el episodio 1 y ve en orden: toda la parte I (episodios 1 al 6, los fundamentos) antes de la parte II. Los videos de los episodios 1 al 13 suman unas 3 horas 23 minutos. En cada episodio, mira el video, luego haz el **Inténtalo** y el **Pon a prueba lo aprendido** de su página, y después corre el notebook. Avanza unos cuantos episodios a la vez.

| Episodios | Lo que construyes |
|---|---|
| [Episodio 1](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/) | Qué es un LLM: una ecuación y un ciclo |
| [Episodio 2](Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/), [episodio 3](Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/) | Vectores, luego matrices |
| [Episodio 4](Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) | Probabilidad, softmax, entropía, perplejidad |
| [Episodio 5](Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/), [episodio 6](Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) | La derivada, luego el gradiente y el paso |
| [Episodio 7](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/), [episodio 8](Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/) | La pérdida, luego la máxima verosimilitud |
| Del [episodio 9](Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) al [episodio 12](Episodio%2012%20-%20El%20momentum%2C%20a%20mano/) | Descenso de gradiente, minilotes (en inglés, mini-batches), dónde se atora, momentum |
| [Episodio 13](Episodio%2013%20-%20Generalizaci%C3%B3n/) | Generalización: medir con datos que el modelo nunca ha visto |

### Ya sé las matemáticas, enséñame la parte del aprendizaje

Empieza en el [episodio 7](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/). Los episodios 7 al 13 son la parte del aprendizaje: la pérdida, la máxima verosimilitud, la tasa de aprendizaje, la media contra la suma y los minilotes, dónde se atora el descenso de gradiente, el momentum y la generalización. Los videos suman alrededor de 1 hora 59 minutos. Se apoyan en el softmax, el gradiente y la regla de la cadena de los episodios 4 al 6; si un término no te suena, búscalo en el [glosario](glosario.md), o haz las pruebas 4 a 6 de arriba para ver qué se da por sabido.

### Solo tengo una hora

Tres videos y luego trabajo con lápiz: unos 40 minutos de video y 20 de lápiz.

1. Mira el [episodio 1](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/) (12:20 en inglés, 14:01 en español) para saber qué es un LLM. Ahí no se resuelve nada a mano, así que el video es todo el trabajo.
2. Mira el [episodio 7](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) (11:21), luego haz la prueba 7 de arriba y la tabla de los tres puntos de su sección **Resuelto a mano**.
3. Mira el [episodio 9](Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) (16:44), luego resuelve las seis tasas de aprendizaje de su sección **Resuelto a mano** (κ = 1, empezando en z = 1) y la prueba 9 de arriba.

Eso son 40:25 de video en inglés (42:06 si ves el episodio 1 en español). Si tienes un poco más de tiempo, el primer acertijo del [episodio 11](Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/) (una curva de pérdida que se queda plana y no ha terminado) es el que más vale la pena resolver con lápiz. El resto del curso va a seguir aquí.

## Después de las pruebas

Publica tus respuestas resueltas y tus predicciones en las [discusiones de la comunidad](comunidad.md). Mostrar tu trabajo, incluso dónde te atoraste, es justo de lo que se trata.

[← Regresar al curso](README.md)
