# Episodio 8 · Máxima verosimilitud, a mano

[![Ver en YouTube, en inglés](https://img.shields.io/badge/ver-YouTube%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/u1bSbpKfF6g) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb) [![Hoja de ejercicios](https://img.shields.io/badge/hoja%20de-ejercicios-2E8B57)](worksheet.md) [![Resumen](https://img.shields.io/badge/resumen-en%20una%20p%C3%A1gina-2E8B57)](summary.md) [![Playground](https://img.shields.io/badge/abrir-playground-FFC400)](https://kinvecta.github.io/how-llms-work/es/08/playground.html) [![Informe de investigación](https://img.shields.io/badge/informe%20de-investigaci%C3%B3n-blue)](research-brief.md) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2008%20-%20Maximum%20Likelihood/slides.pdf) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20traducida-lightgrey)](transcripcion/Episodio%2008%20-%20transcripcion.txt) [![Short](https://img.shields.io/badge/ver-el%20Short%20en%20ingl%C3%A9s-red?logo=youtube&logoColor=white)](https://youtu.be/nXAHA0oHIo4)

**Video en español:** próximamente. Mientras tanto, puedes ver la [versión en inglés](https://youtu.be/u1bSbpKfF6g) · [Página del episodio en inglés](../../Episode%2008%20-%20Maximum%20Likelihood/)

> **Un aviso sobre el inglés.** Por ahora el video y las diapositivas de este episodio solo existen en inglés. Esta página, la hoja de ejercicios, el resumen, el informe de investigación, el notebook y el playground ya están en español. Los números son exactamente los mismos: las probabilidades de este episodio (0.30, 0.60, 0.40 y 0.50) son un ejemplo de juguete, no salidas de un modelo real. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 10:36 (video en inglés) · **Parte II:** Cómo aprenden las máquinas · **Matemáticas:** Lik(θ) = Π p_θ(xₜ | x<ₜ), −(1/N) ln Lik(θ) = L(θ), −ln p(y) = ½ ln(2πτ²) + (y − ŷ)²/(2τ²) · **Código:** NumPy y matplotlib, corre en cualquier lado

Toma dos probabilidades del episodio 7, 0.30 y 0.60. Multiplícalas: 0.18. Saca menos el logaritmo: 1.715. Divide entre dos: 0.857. Es exactamente la pérdida que encontró el episodio 7 al promediar sorpresas, pero por un camino completamente distinto. No es casualidad: es la razón por la que existe la pérdida. El episodio 7 presentó dos pérdidas, el error cuadrático para números y la entropía cruzada para palabras, y parecían dos decisiones separadas. Este episodio, el 2 de 2 sobre qué significa aprender, muestra que son una sola idea con dos disfraces: la máxima verosimilitud. Cada paso se resuelve a mano: la verosimilitud a partir de la regla de la cadena, por qué una computadora no puede simplemente multiplicar (0.5¹⁰⁷⁵ se redondea a cero), los cuatro movimientos de la verosimilitud a la pérdida, la curva de campana que esconde el cuadrado del error al cuadrado (0.919, 1.419, y 3.257 contra 2.840 para las dos rectas del episodio 7) y la letra chica de todo esto.

**Práctica y repaso:** [hoja de ejercicios](worksheet.md) (lápiz y papel, unos 20 minutos) · [El episodio en una página](summary.md)

**Juega con el playground:** [abre el playground interactivo del episodio 8](https://kinvecta.github.io/how-llms-work/es/08/playground.html): tres escenas, *Dos caminos, un número*, *Logaritmos y los cuatro movimientos* y *La curva de campana*. Misiones para predecir y comprobar, las matemáticas resueltas en vivo mientras arrastras, y funciona en el celular.

<a href="https://kinvecta.github.io/how-llms-work/es/08/playground.html"><img src="playground.jpg" width="560" alt="El playground del episodio 8: Dos caminos, un número · Logaritmos y los cuatro movimientos · La curva de campana"></a>

## Antes de ver el video

> **Necesitas:** el [episodio 7](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) (las dos pérdidas y los números 0.30 y 0.60) y el [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) (la regla de la cadena para probabilidades). ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Los tiempos son los del video en inglés. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground](https://kinvecta.github.io/how-llms-work/es/08/playground.html); el enlace abre esa misión.

<details>
<summary>Salta a una parte del video en inglés (23 capítulos)</summary>

- [0:00](https://youtu.be/u1bSbpKfF6g?t=0) Intro, y luego: dos caminos, un número
- [0:38](https://youtu.be/u1bSbpKfF6g?t=38) Dos pérdidas, una idea
- [0:57](https://youtu.be/u1bSbpKfF6g?t=57) Tres partes
- [1:23](https://youtu.be/u1bSbpKfF6g?t=83) La verosimilitud: ¿qué tan probable era lo que pasó?
- [1:43](https://youtu.be/u1bSbpKfF6g?t=103) La regla de la cadena hace el trabajo: 0.18 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#roads&m=1)
- [2:05](https://youtu.be/u1bSbpKfF6g?t=125) Un segundo modelo: mayor verosimilitud, menor pérdida · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#roads&m=3)
- [2:30](https://youtu.be/u1bSbpKfF6g?t=150) Los productos se encogen, los logaritmos suman · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#moves&m=3)
- [3:02](https://youtu.be/u1bSbpKfF6g?t=182) El logaritmo conserva al ganador · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#moves&m=2)
- [3:28](https://youtu.be/u1bSbpKfF6g?t=208) Divide entre N, cambia el signo: 0.857 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#roads&m=2)
- [3:56](https://youtu.be/u1bSbpKfF6g?t=236) La log-verosimilitud negativa es la entropía cruzada
- [4:17](https://youtu.be/u1bSbpKfF6g?t=257) Números: el supuesto del ruido gaussiano
- [4:38](https://youtu.be/u1bSbpKfF6g?t=278) Dónde se esconde el cuadrado en la curva de campana · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#bell&m=1)
- [5:06](https://youtu.be/u1bSbpKfF6g?t=306) τ = 1 a mano: 0.919 y 1.419 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#bell&m=2)
- [5:33](https://youtu.be/u1bSbpKfF6g?t=333) Los tres puntos: 3.257 contra 2.840 · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#bell&m=3)
- [6:06](https://youtu.be/u1bSbpKfF6g?t=366) Un principio, dos pérdidas
- [6:38](https://youtu.be/u1bSbpKfF6g?t=398) La letra chica: cuatro supuestos · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#bell&m=5)
- [7:14](https://youtu.be/u1bSbpKfF6g?t=434) Mito: una pérdida de entrenamiento baja significa un buen modelo
- [7:37](https://youtu.be/u1bSbpKfF6g?t=457) Por qué dividir entre N importa para el gradiente · [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#moves&m=6)
- [8:05](https://youtu.be/u1bSbpKfF6g?t=485) Resumen
- [8:33](https://youtu.be/u1bSbpKfF6g?t=513) Tu turno
- [8:58](https://youtu.be/u1bSbpKfF6g?t=538) La respuesta
- [9:33](https://youtu.be/u1bSbpKfF6g?t=573) Inténtalo esta semana
- [10:07](https://youtu.be/u1bSbpKfF6g?t=607) Siguiente: descenso de gradiente

</details>

<sub>Los tiempos siguen la lista de capítulos del video en inglés.</sub>

## Lo que vas a aprender

- Qué es la verosimilitud: la probabilidad que el modelo le da a los datos que de verdad pasaron, con los datos fijos y las perillas θ girando
- Por qué la verosimilitud de un texto es un producto de las probabilidades que ya hemos usado, exactamente, por la regla de la cadena del episodio 4
- Por qué una computadora no puede simplemente multiplicar las probabilidades, y cómo el logaritmo lo arregla al convertir el producto en una suma
- Los cuatro movimientos de la verosimilitud a la pérdida (el logaritmo, el arg max, dividir entre N y cambiar el signo) y por qué maximizar la verosimilitud es minimizar la pérdida
- De dónde sale el cuadrado del error al cuadrado: ruido gaussiano con una dispersión fija τ
- Por qué un solo principio da las dos pérdidas: el error cuadrático medio para números y la entropía cruzada para palabras
- Los cuatro supuestos que hay detrás, por qué dividir entre N importa para el gradiente y por qué "una pérdida de entrenamiento baja significa un buen modelo" es un mito

## Ideas clave

- La verosimilitud es la probabilidad que el modelo le da a los datos que de verdad pasaron. Los datos se quedan fijos; el entrenamiento gira las perillas θ.
- Para texto, la regla de la cadena hace que la verosimilitud sea exactamente un producto de la probabilidad de cada palabra dadas las palabras anteriores. No hace falta que las palabras sean independientes entre sí.
- Los productos de probabilidades se encogen rápido: 0.5¹⁰⁰⁰ ≈ 10⁻³⁰¹, y 0.5¹⁰⁷⁵ se redondea a cero en una computadora normal. El logaritmo convierte el producto en una suma.
- El logaritmo solo sube, así que no cambia el arg max. Dividir entre N es cambiar la escala. Cambiar el signo vuelve lo más grande en lo más chico. Así, −(1/N) ln Lik(θ) es la sorpresa media, y maximizar la verosimilitud es minimizar la pérdida.
- Goodfellow y sus coautores llaman al costo "the negative log-likelihood, equivalently described as the cross-entropy" (es decir, la log-verosimilitud negativa, que también se describe como la entropía cruzada). La entropía cruzada no fue una elección arbitraria.
- Si y = ŷ + ruido gaussiano con una dispersión fija τ, entonces −ln p(y) = ½ ln(2πτ²) + (y − ŷ)²/(2τ²): una constante más el error al cuadrado. Con τ fija, la mayor verosimilitud es la recta de mínimos cuadrados.
- Un principio, dos pérdidas. Solo cambia la distribución supuesta: gaussiana para un número real, categórica (la salida del softmax) para una palabra.
- Dividir entre N no cambia al ganador, pero fija el tamaño de la pérdida y de su gradiente, y por eso el tamaño de paso η se fija con la media.

> **En palabras sencillas.** Imagina las probabilidades de las dos palabras observadas como los lados de un rectángulo: 0.30 de ancho y 0.60 de alto. Su área, 0.18, es qué tan probable le pareció al modelo que aparecieran las dos palabras. Entrenar gira las perillas θ para que esa área sea más grande, y la pérdida es menos el logaritmo de esa área, dividido entre el número de palabras, así que un área más grande siempre significa una pérdida más chica.

## Resuelto a mano

**Dos caminos, un número** (las dos palabras observadas del episodio 7; las probabilidades son ilustrativas).

<sub>Mira esta parte (en inglés): [1:23 La verosimilitud: ¿qué tan probable era lo que pasó?](https://youtu.be/u1bSbpKfF6g?t=83) · [1:43 La regla de la cadena hace el trabajo: 0.18](https://youtu.be/u1bSbpKfF6g?t=103)</sub>

> **En palabras sencillas.** El camino 1 primero multiplica las dos probabilidades, el área del rectángulo, y saca un solo logaritmo al final. El camino 2 primero encuentra la sorpresa de cada palabra, menos el logaritmo de su probabilidad, y luego promedia. Dos formas de leer el mismo rectángulo, y terminan en un solo número.

| Camino | Cuenta | Resultado |
|---|---|---|
| 1: multiplicar | 0.30 × 0.60 = 0.18; −ln 0.18 = 1.715; ÷ 2 | **0.857** |
| 2: promediar sorpresas | (1.204 + 0.511) / 2 | **0.857** |

**Qué observar:** los caminos solo se distinguen en el orden de los movimientos, y coinciden hasta el último dígito.

<!--fig ep08:roads-worked | Los dos caminos dibujados con los números del episodio: 0.30 y 0.60 se multiplican para dar 0.18, cuyo menos logaritmo, 1.715, a la mitad da 0.857; las sorpresas 1.204 y 0.511 se promedian y dan el mismo 0.857.-->

**La verosimilitud, dos modelos.**

<sub>Mira esta parte (en inglés): [2:05 Un segundo modelo: mayor verosimilitud, menor pérdida](https://youtu.be/u1bSbpKfF6g?t=125)</sub>

> **En palabras sencillas.** La misma imagen del rectángulo, con un segundo modelo. Un rectángulo más grande significa que los datos reales eran más probables, y la pérdida va en sentido contrario.

| Modelo | Probabilidades de las dos palabras | Verosimilitud | Pérdida (episodio 7) |
|:--:|:--:|:--:|:--:|
| 1 | 0.30, 0.60 | 0.30 × 0.60 = **0.18** | 0.857 |
| 2 | 0.40, 0.50 | 0.40 × 0.50 = **0.20** | **0.805** |

Mayor verosimilitud, menor pérdida.

**Qué observar:** el modelo 2 bajó una probabilidad, de 0.60 a 0.50, y aun así salió ganando. La verosimilitud es el producto, así que lo que cuenta es el área del rectángulo, no si cada lado subió.

<!--fig new:ep08-likelihood-area | La verosimilitud como un área, a escala (el cuadrado completo es probabilidad 1 por lado). Modelo 1: 0.30 × 0.60 = 0.18, pérdida 0.857. Modelo 2: 0.40 × 0.50 = 0.20, pérdida 0.805. El área más grande tiene la pérdida más chica.-->

<details class="deeper"><summary>Para profundizar: una verosimilitud no es una probabilidad de θ</summary>

**De los datos, no de θ.** Lik(θ) es la probabilidad de los datos fijos, leída como función de θ. Sobre los datos es una probabilidad. Sobre θ no tiene por qué sumar 1. Toma una palabra con p_θ(tapete) = θ: entonces Lik(θ) = θ, y ∫₀¹ θ dθ = ½. Así que la máxima verosimilitud elige la θ que hace más probables los datos (Goodfellow, Bengio y Courville, §5.5); no dice qué tan probable es esa θ. Encontrarla es el trabajo del descenso de gradiente, que empieza en el [episodio 9](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/).

</details>

**De la verosimilitud a la pérdida.**

<sub>Mira esta parte (en inglés): [2:30 Los productos se encogen, los logaritmos suman](https://youtu.be/u1bSbpKfF6g?t=150) · [3:02 El logaritmo conserva al ganador](https://youtu.be/u1bSbpKfF6g?t=182) · [3:28 Divide entre N, cambia el signo: 0.857](https://youtu.be/u1bSbpKfF6g?t=208) · [3:56 La log-verosimilitud negativa es la entropía cruzada](https://youtu.be/u1bSbpKfF6g?t=236)</sub>

> **En palabras sencillas.** Si sigues multiplicando números menores que 1, el área del rectángulo se encoge hasta que la computadora la redondea a nada. Los logaritmos convierten "por" en "más", así que la suma es fácil de guardar. Los dos últimos movimientos solo cambian la escala y le dan la vuelta a las cosas, así que la mejor θ sigue siendo la mejor θ.

<!--fig new:ep08-underflow | El producto 0.5ⁿ se reduce a la mitad con cada palabra. Con n = 1000 es de unos 10⁻³⁰¹, y todavía se guarda; con n = 1075 un float64 lo redondea a 0. Su logaritmo es una suma, un número normal.-->

| Paso | Cuenta | Resultado |
|---|---|---|
| El problema | 0.5¹⁰⁰⁰ · 0.5¹⁰⁷⁵ en float64 | **≈ 9.33 × 10⁻³⁰²** (unos 10⁻³⁰¹) · **0** |
| Movimiento 1: logaritmo, producto → suma | ln(0.3 × 0.6) = ln 0.3 + ln 0.6 = −1.204 + (−0.511) | **−1.715** |
| Movimiento 2: el arg max no cambia | 0.20 > 0.18, y ln 0.20 = −1.609 > ln 0.18 = −1.715 | el mismo ganador |
| Movimiento 3: dividir entre N = 2 | −1.715 / 2 | **−0.857** |
| Movimiento 4: cambiar el signo | −(−0.857) | **0.857 = la pérdida** |

**Qué observar:** el logaritmo y la división entre N cambian el número, pero nunca al ganador: 0.20 le gana a 0.18 antes del logaritmo y después. Solo el cambio de signo le da la vuelta al orden, así que la mayor verosimilitud se vuelve la menor pérdida.

<!--fig new:ep08-four-moves | Los cuatro movimientos en los dos modelos, paso a paso. El modelo 2 va adelante en la verosimilitud (0.20 contra 0.18), en el logaritmo (−1.609 contra −1.715) y en la división entre N (−0.805 contra −0.857); el cambio de signo lo convierte en la pérdida más chica, 0.805 contra 0.857.-->

<details class="deeper"><summary>Para profundizar: cualquier función creciente conserva al ganador</summary>

**Por qué sobrevive el arg max.** Si g es estrictamente creciente, entonces g(a) > g(b) exactamente cuando a > b, así que arg max g(Lik) = arg max Lik. El logaritmo es una de esas g, y dividir entre una N > 0 fija es otra (Goodfellow, Bengio y Courville, §5.5). El cambio de signo es estrictamente decreciente, así que convierte el arg max en arg min. Condiciones: N no debe depender de θ, y ln necesita Lik > 0. La base del logaritmo no mueve al ganador: log₂ da bits, los nats divididos entre ln 2 ([episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/)).

</details>

**El caso gaussiano, τ = 1** (los puntos (1, 2), (2, 4), (3, 5) del episodio 7).

<sub>Mira esta parte (en inglés): [4:17 Números: el supuesto del ruido gaussiano](https://youtu.be/u1bSbpKfF6g?t=257) · [4:38 Dónde se esconde el cuadrado en la curva de campana](https://youtu.be/u1bSbpKfF6g?t=278) · [5:06 τ = 1 a mano: 0.919 y 1.419](https://youtu.be/u1bSbpKfF6g?t=306) · [5:33 Los tres puntos: 3.257 contra 2.840](https://youtu.be/u1bSbpKfF6g?t=333)</sub>

> **En palabras sencillas.** Para un número en vez de una palabra, la predicción ŷ del modelo queda en el centro de una curva de campana, y la y verdadera cae en algún lugar debajo de ella. Entre más lejos del centro cae y, menos probable era. Con τ = 1, el precio de ese error es una constante fija más la mitad del error al cuadrado, y ahí se esconde el cuadrado del error al cuadrado.

| Paso | Cuenta | Resultado |
|---|---|---|
| La constante | ½ ln 2π: 2π ≈ 6.283, ln 6.283 ≈ 1.838, ½ × 1.838 | **0.919** |
| El error de 1 de la recta A | 0.919 + 1²/2 = 0.919 + 0.5 | **1.419** |
| Un acierto perfecto | solo la constante | **0.919** |
| Tres constantes | 3 × 0.919 | 2.757 |
| Recta A (W = 2, β = 0), los errores al cuadrado suman 1 | 2.757 + ½ × 1 | **3.257** |
| Recta B (W = 1.5, β = 2/3), los errores al cuadrado suman 1/6 | 2.757 + ½ × 1/6 = 2.757 + 0.083 | **2.840** |

La constante es la misma para las dos rectas; solo cambia la mitad de la suma de los errores al cuadrado. Así que, con τ fija, la recta con la mayor verosimilitud es exactamente la recta de mínimos cuadrados, la recta B.

**Qué observar:** los errores de la recta B cuestan una sexta parte de los de la recta A, 1/12 = 0.083 contra 0.5 (los errores al cuadrado son 1/6 y 1, cada uno a la mitad). Esa diferencia es toda la distancia entre 3.257 y 2.840.

<!--fig new:ep08-bell-cost | El precio de un error con τ = 1 es 0.919 más la mitad del error al cuadrado: 0.919 para un acierto perfecto, 1.419 para un error de 1. Sobre los tres puntos, la constante 2.757 es compartida; la recta A suma 0.5 para un total de 3.257, y la recta B suma 0.083 para 2.840.-->

<details class="deeper"><summary>Para profundizar: la gaussiana para N puntos</summary>

**Para N puntos.** Para un punto, −ln p(y) = ½ ln(2πτ²) + (y − ŷ)²/(2τ²), donde ŷ es la predicción del modelo. Si el ruido de cada punto es independiente y tiene la misma τ, los costos se suman: Σ −ln p = N · ½ ln(2πτ²) + (1/(2τ²)) Σ (y − ŷ)². Divide entre N y la segunda parte es el error cuadrático medio del [episodio 7](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/), entre 2τ² (Goodfellow, Bengio y Courville, ecs. 5.63–5.66). Con τ = 1 y N = 3, recta A: 3 × 0.919 + ½ × 1 = 3.257. Condiciones: ruido gaussiano independiente, con una sola τ compartida por todos los puntos y mantenida fija. Si también aprendes τ, el término N ln τ ya no desaparece, y la pérdida deja de ser error cuadrático simple.

</details>

**Dos pérdidas, un principio.**

<sub>Mira esta parte (en inglés): [6:06 Un principio, dos pérdidas](https://youtu.be/u1bSbpKfF6g?t=366)</sub>

| Salida | Distribución supuesta | La máxima verosimilitud da |
|---|---|---|
| Un número real | Ruido gaussiano, τ fija | Error cuadrático medio |
| Una palabra del vocabulario | Categórica (la salida del softmax) | Entropía cruzada |

<details class="deeper"><summary>Para profundizar: verosimilitud y divergencia KL</summary>

**Un punto nuevo.** Escribe p para las probabilidades del modelo sobre el vocabulario y q para el objetivo one-hot del [episodio 7](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/): 1 para la palabra observada y 0 para todas las demás. La entropía cruzada −Σ_w q(w) ln p(w) conserva un solo término, −ln p(palabra observada), el término de esa palabra en la pérdida (Goodfellow, Bengio y Courville, §6.2.1.1, ec. 6.12; Bishop §4.3.4, ec. 4.108). Visto de otra manera, la máxima verosimilitud minimiza D_KL(p̂_data ‖ p_model), la distancia entre la distribución propia de los datos de entrenamiento y la del modelo (Goodfellow, Bengio y Courville §5.5, ecs. 5.59–5.60).

</details>

**Suma o media.** La suma de las dos palabras, 1.715, tiene un gradiente del doble que la media, 0.857 (N = 2). Con millones de palabras, el gradiente de la suma sería millones de veces más grande.

<sub>Mira esta parte (en inglés): [7:37 Por qué dividir entre N importa para el gradiente](https://youtu.be/u1bSbpKfF6g?t=457)</sub>

## Términos clave

| Término | Significado |
|---|---|
| Verosimilitud, Lik(θ) | La probabilidad que el modelo le da a los datos que de verdad pasaron, como función de las perillas θ |
| Máxima verosimilitud | Elegir la θ que hace más probables los datos reales |
| Regla de la cadena | p(secuencia) = el producto de la probabilidad de cada palabra dadas las palabras anteriores (episodio 4); exacta |
| Log-verosimilitud | ln Lik(θ): la suma de los logaritmos de las probabilidades |
| Log-verosimilitud negativa (NLL, por sus siglas en inglés) | −ln Lik(θ); dividida entre N, es la pérdida |
| Subdesbordamiento (underflow) | Un producto tan chico que la computadora lo redondea a cero (0.5¹⁰⁷⁵ en float64) |
| Arg max | La θ que da el valor más grande; el logaritmo no la cambia |
| Gaussiana (curva de campana) | La distribución de ruido que hay detrás del error cuadrático |
| Dispersión, τ (tau) | Qué tan ancha es la curva de campana. Goodfellow y sus coautores usan otra letra; esta serie reserva σ para la sigmoide |
| Distribución categórica | Una probabilidad para cada palabra del vocabulario: la salida del softmax |
| Generalización | Hacerlo bien con datos que el modelo nunca ha visto (episodio 13) |

## Corre el notebook

El [notebook, o cuaderno, complementario](notebook.ipynb) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de ejercicios, grafica las verosimilitudes, el subdesbordamiento, la curva de campana y la búsqueda en cuadrícula, y comprueba cada valor con un `assert`. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | Dos caminos hacia un número; la regla de la cadena comprobada con una distribución conjunta inventada; dos modelos lado a lado (gráfica) | 0.18 → 1.715 → 0.857 · 0.20 · 0.805 |
| 2 | El subdesbordamiento en float64 (gráfica); el logaritmo convierte el producto en suma; el arg max sin cambios; dividir entre N y cambiar el signo | 9.33 × 10⁻³⁰² · 0 · −1.715 · −1.609 · −0.857 → 0.857 |
| 3 | La densidad gaussiana y su log-verosimilitud negativa con dispersión τ, comprobadas numéricamente; τ = 1 a mano; las rectas A y B (gráfica); una búsqueda en cuadrícula sobre W y β donde el MSE más bajo y la mayor verosimilitud caen en la misma recta (gráfica); la tabla de las dos pérdidas | 0.919 · 1.419 · 3.257 · 2.840 · W 1.5, β 2/3 |
| 4 | Los cuatro supuestos; el mito; el gradiente de la suma contra el de la media, con factor N | 1.715 contra 0.857: × 2 |
| 5 | La pregunta de comprobación | tus respuestas, comprobadas |
| 6 | Pruébalo tú: tres probabilidades de dos formas, la búsqueda en cuadrícula con tu propia τ y la log-verosimilitud negativa gaussiana de la recta C, cada una con su autocomprobación | tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "es/Episodio 08 - Máxima verosimilitud/notebook.ipynb"
# PASS  es/Episodio 08 - Máxima verosimilitud/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. Multiplica tres probabilidades, luego suma sus logaritmos, y comprueba que obtienes la misma respuesta de las dos formas (`my_probs`, `my_product`, `my_log_sum`).
2. En el notebook, corre la búsqueda en cuadrícula y mira cómo la pérdida más baja y la mayor verosimilitud caen en la misma recta. Cambia `my_tau` y comprueba que el ganador no se mueve.
3. Calcula la log-verosimilitud negativa gaussiana (τ = 1) de la recta C del episodio 7: W = 1.5, β = 1/2. Pon tu respuesta en `my_nll_C`; el notebook mantiene la respuesta oculta hasta que lo hagas.

El error que debes evitar: tratar una pérdida de entrenamiento baja como prueba de que el modelo es bueno. Solo dice que el modelo se ajusta a lo que ya vio.

## Pon a prueba lo aprendido

1. ¿Qué mide la verosimilitud, y qué se queda fijo mientras el entrenamiento gira las perillas?
2. ¿Por qué la verosimilitud de un texto es un producto de las probabilidades de las palabras, y eso requiere que las palabras sean independientes?
3. El modelo 1 les da a dos palabras observadas 0.30 y 0.60; el modelo 2 les da 0.40 y 0.50. ¿Cuál tiene la mayor verosimilitud y cuál la menor pérdida?
4. ¿Por qué una computadora trabaja con la log-verosimilitud, y por qué sacar el logaritmo no cambia cuál θ gana?
5. Un lote tiene tres palabras, con probabilidades de 0.5, 0.25 y 0.8 en las palabras observadas. ¿Cuál es la verosimilitud, y cuál es la pérdida media L?
6. Con τ = 1, ¿cuánto paga en log-verosimilitud negativa una predicción que falla por dos?
7. ¿De dónde sale el cuadrado del error al cuadrado, y qué tiene que quedarse fijo para que los mínimos cuadrados sean máxima verosimilitud?
8. Verdadero o falso: una pérdida de entrenamiento baja significa un buen modelo.

<details><summary>Respuestas</summary>

1. La probabilidad que el modelo le da a los datos que de verdad pasaron. Los datos se quedan fijos; el entrenamiento gira θ y observa cómo cambia esa probabilidad.
2. La regla de la cadena del episodio 4: la probabilidad de una secuencia es exactamente el producto de la probabilidad de cada palabra dadas las palabras anteriores. No: cada factor ya está condicionado a las palabras anteriores, así que no hace falta que las palabras sean independientes entre sí (solo las secuencias de entrenamiento).
3. El modelo 2: 0.40 × 0.50 = 0.20 le gana a 0.30 × 0.60 = 0.18, y su pérdida, 0.805, queda por debajo de la del modelo 1, 0.857. Mayor verosimilitud, menor pérdida.
4. Los productos de muchas probabilidades se desbordan hacia abajo: 0.5¹⁰⁷⁵ se redondea a cero en float64. El logaritmo convierte el producto en una suma. El logaritmo solo sube, así que la mayor verosimilitud sigue teniendo la mayor log-verosimilitud: ln 0.20 = −1.609 le gana a ln 0.18 = −1.715.
5. 0.5 × 0.25 = 0.125, × 0.8 = 0.1. −ln 0.1 = 2.303, dividido entre tres términos: L = 0.768 nats.
6. La constante ½ ln 2π = 0.919, más 2²/2 = 2: 2.919.
7. De suponer que y = ŷ + ruido gaussiano: menos el logaritmo de la densidad de la curva de campana es una constante, ½ ln(2πτ²), más el error al cuadrado entre 2τ². La dispersión τ debe quedarse fija, para que la constante y el factor 1/(2τ²) no dependan de las perillas.
8. Falso. La pérdida es un promedio sobre los datos de entrenamiento. Un modelo puede memorizarlos y aun así tropezar con un texto que nunca ha visto; si generaliza o no es otra pregunta (episodio 13).

</details>

## Errores comunes

Los tres tropiezos que más detecta el playground, cada uno con la idea correcta.

1. **"Una verosimilitud más alta va con una pérdida más alta."** "Más alta" y "más baja" suenan a un intercambio. Pero pérdida = −ln(verosimilitud) ÷ N, así que la mayor verosimilitud siempre tiene la menor pérdida: 0.40 × 0.50 = 0.20 le gana a 0.30 × 0.60 = 0.18. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#roads&m=3)
2. **"Las probabilidades contundentes le ganan a las parejas (o las parejas le ganan a las contundentes)."** La pérdida solo ve el producto. Las probabilidades disparejas del modelo Q, 0.25 y 0.80, se multiplican para dar 0.20, igual que 0.40 y 0.50 del modelo P, así que los dos tienen la misma pérdida, 0.805 nats. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#roads&m=4)
3. **"Dividir entre N solo cambia la escala de la pérdida, así que no importa."** Cambia la escala del gradiente por el mismo factor, así que una suma y una media dan pasos muy distintos. Con un millón de palabras, el factor es un millón. [Pruébalo](https://kinvecta.github.io/how-llms-work/es/08/playground.html#moves&m=6)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- StatQuest with Josh Starmer, [Maximum Likelihood, clearly explained](https://www.youtube.com/watch?v=XepXtl9YKwc) (video, en inglés).
- 3Blue1Brown, [Gradient descent, how neural networks learn](https://www.3blue1brown.com/lessons/gradient-descent) (*Neural networks*, capítulo 2): por qué una función de costo es un promedio sobre los ejemplos.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016): [capítulo 5](https://www.deeplearningbook.org/contents/ml.html), §5.5 (máxima verosimilitud, el logaritmo y 1/N) y §5.5.1 (log-verosimilitud condicional y error cuadrático medio, ecs. 5.63–5.66); [capítulo 6](https://www.deeplearningbook.org/contents/mlp.html), §6.2.1.1 (la entropía cruzada como log-verosimilitud negativa, ecs. 6.12–6.13) y §6.2.2.1 (unidades lineales para una salida gaussiana, ec. 6.17).
- Bishop, [*Pattern Recognition and Machine Learning*](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/) (Springer, 2006; PDF gratuito de Microsoft Research), §1.2.3 (la log-verosimilitud negativa como "an error function", es decir, una función de error) y §4.3.4 (regresión logística multiclase).
- Jurafsky y Martin, [*Speech and Language Processing*](https://web.stanford.edu/~jurafsky/slp3/7.pdf), borrador de la 3.ª edición, capítulo 7, §7.7 (entrenar con la pérdida de entropía cruzada promedio).

**El artículo**

- Fisher, ["On the mathematical foundations of theoretical statistics"](https://doi.org/10.1098/rsta.1922.0009), *Philosophical Transactions of the Royal Society A* 222 (1922): donde se nombra y se desarrolla la máxima verosimilitud.

Todas las fuentes de este episodio están en el [informe de investigación](research-brief.md).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 8".

## Correcciones

- Numeración: el video (en inglés) llama a la generalización "episode ten", el episodio diez. Ahora es el [episodio 13](../../Episode%2013%20-%20Generalization/) (en inglés): el descenso de gradiente creció a tres episodios, del 9 al 11, y el momentum pasó a ser el episodio 12. La [transcripción traducida](transcripcion/Episodio%2008%20-%20transcripcion.txt) lleva una nota.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 8: Máxima verosimilitud, a mano [edición en español del episodio 8, *What Learning Means, Part 2: Maximum Likelihood, by Hand*]. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/u1bSbpKfF6g

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep08,
  author = {Espinoza, Mark D.},
  title  = {Episodio 8: Máxima verosimilitud, a mano},
  note   = {Edición en español de "Episode 8: What Learning Means, Part 2: Maximum Likelihood, by Hand"},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/u1bSbpKfF6g}
}
```

</details>

---

**Anterior:** [Episodio 7, Qué significa aprender, 1 de 2: la pérdida, a mano](https://youtu.be/ia7aFhn_20k) (video en inglés) · [página del episodio](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/)

**Siguiente:** [Episodio 9, Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano](https://youtu.be/9H0EDfR4wFo) (video en inglés) · [página del episodio](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/). Ya tenemos una pérdida y un gradiente. Ahora el modelo da miles de pasos, y conocemos la tasa de aprendizaje, la única perilla que decide si se asienta o se dispara.

**Nota:** la generalización, que este video llama "episodio diez", ahora es el [episodio 13](../../Episode%2013%20-%20Generalization/) (en inglés): el descenso de gradiente pasó a ser tres episodios, 9, 10 y 11, y el momentum tiene un episodio propio, el 12.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
