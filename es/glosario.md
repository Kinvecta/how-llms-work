# Glosario y notación (episodios 1 al 13)

Los términos y símbolos clave de los episodios 1 al 13, en palabras sencillas. Cada término aparece una sola vez, bajo el episodio donde se introduce, con un enlace a la página de ese episodio. La redacción sigue la sección "Términos clave" de cada página de episodio y la terminología de los videos en español, para que coincida con lo que enseñan. La serie fija cada símbolo una sola vez y lo conserva: una letra que se introduce en el episodio 1 significa lo mismo en el episodio 35 (la tabla de notación señala las dos letras, z y h, que toman un segundo significado).

Los episodios 7 al 13 todavía no tienen video en español; sus términos siguen las páginas de episodio en español. El [glosario en inglés](../docs/glossary.md) tiene la misma lista. Cada página de episodio también tiene su propia tabla de "Términos clave", junto a los ejemplos que los usan.

[Volver al inicio en español](README.md) · [Back to the English README](../README.md)

**Ir a:** [notación](#notación) · [índice de la A a la Z](#índice-de-la-a-a-la-z) · términos por episodio: [1](#episodio-1) · [2](#episodio-2) · [3](#episodio-3) · [4](#episodio-4) · [5](#episodio-5) · [6](#episodio-6) · [7](#episodio-7) · [8](#episodio-8) · [9](#episodio-9) · [10](#episodio-10) · [11](#episodio-11) · [12](#episodio-12) · [13](#episodio-13)

## Notación

Los símbolos en el orden en que aparecen por primera vez. "Primer uso" enlaza con los términos de ese episodio.

| Símbolo | Se lee | Significado | Primer uso |
|---|---|---|---|
| θ | "theta" | Todos los parámetros aprendidos de un modelo, juntos: las perillas | [Ep. 1](#episodio-1) |
| V | "ve mayúscula" | El conjunto de todos los tokens que el modelo puede producir. \|V\| = 50,257 en GPT-2 | [Ep. 1](#episodio-1) |
| x₁, x₂, …, xₜ | "equis uno, equis dos, hasta equis t" | Los tokens de una secuencia, numerados en orden | [Ep. 1](#episodio-1) |
| x<ₜ | "equis menor que t" | El prefijo: todos los tokens antes de la posición t | [Ep. 1](#episodio-1) |
| p<sub>θ</sub>(xₜ \| x<ₜ) | "pe theta de equis t dado equis menor que t" | La probabilidad que da el modelo para el siguiente token, dado el prefijo. La única ecuación del episodio 1 | [Ep. 1](#episodio-1) |
| ~ | "se saca de" | xₜ ~ p<sub>θ</sub> significa que el siguiente token se muestrea de la distribución | [Ep. 1](#episodio-1) |
| ∏ₜ | "producto sobre t" | Multiplica los términos de cada posición t (la regla de la cadena para una oración completa) | [Ep. 1](#episodio-1) |
| a, b | "a", "be" | Vectores: listas ordenadas de números | [Ep. 2](#episodio-2) |
| d | "de" | Dimensión: cuántos números tiene un vector | [Ep. 2](#episodio-2) |
| aᵢ | "a i" | La i-ésima componente del vector a | [Ep. 2](#episodio-2) |
| Σ | "suma" | Suma los términos. Σᵢ aᵢbᵢ significa "multiplica las componentes que se corresponden, y luego suma" | [Ep. 2](#episodio-2) |
| a · b | "a punto be" | Producto punto | [Ep. 2](#episodio-2) |
| ‖a‖ | "la norma de a" | Norma: el largo (la longitud) de a | [Ep. 2](#episodio-2) |
| φ | "fi" | El ángulo entre dos vectores. Se usa φ porque θ está reservada para los parámetros del modelo | [Ep. 2](#episodio-2) |
| cos φ | "coseno de fi" | Similitud coseno | [Ep. 2](#episodio-2) |
| u | "u" | Vector de entrada de una capa lineal, con d números | [Ep. 3](#episodio-3) |
| W | "doble ve" | Matriz de pesos de una capa lineal, de forma d_out × d | [Ep. 3](#episodio-3) |
| β | "beta" | Vector de sesgo, con d_out números (beta, porque b ya es un vector del episodio 2) | [Ep. 3](#episodio-3) |
| h | "hache" | Vector de salida de una capa lineal, h = Wu + β. Desde el episodio 4, también el vector de puntuaciones que entra al softmax | [Ep. 3](#episodio-3) |
| U | "u mayúscula" | Entradas apiladas: un vector de entrada por fila, de forma n × d | [Ep. 3](#episodio-3) |
| n | "ene" | Número de filas de U (la longitud de la secuencia en el ejemplo que seguimos) | [Ep. 3](#episodio-3) |
| A, B | "a", "be" | Matrices genéricas en la definición del producto | [Ep. 3](#episodio-3) |
| (AB)ᵢⱼ | "a be, fila i, columna j" | La entrada en la fila i, columna j del producto AB | [Ep. 3](#episodio-3) |
| Aᵀ | "a transpuesta" | Transpuesta: las filas se vuelven columnas, (Aᵀ)ᵢⱼ = Aⱼᵢ | [Ep. 3](#episodio-3) |
| p | "pe" | Una distribución de probabilidad sobre resultados. Para el modelo, la distribución del siguiente token del episodio 1 | [Ep. 4](#episodio-4) |
| q | "cu" | Una segunda distribución: la distribución objetivo (de los datos) en la entropía cruzada | [Ep. 4](#episodio-4) |
| ln | "logaritmo natural" | Logaritmo natural, base e. Los bits usan log₂ | [Ep. 4](#episodio-4) |
| exp(x) | "e a la equis" | eˣ | [Ep. 4](#episodio-4) |
| softmax(h)ᵢ | "softmax de hache, entrada i" | exp(hᵢ) / Σⱼ exp(hⱼ) | [Ep. 4](#episodio-4) |
| H(p) | "hache de pe" | Entropía: −Σᵢ pᵢ ln pᵢ, en nats | [Ep. 4](#episodio-4) |
| H(q, p) | "hache de cu y pe" | Entropía cruzada de q bajo el modelo p | [Ep. 4](#episodio-4) |
| D_KL(q ‖ p) | "divergencia KL de q respecto a p" | H(q, p) − H(q); nunca es negativa | [Ep. 4](#episodio-4) |
| PP | "perplejidad" | Perplejidad | [Ep. 4](#episodio-4) |
| z | "zeta" | La variable del cálculo: un número, o z = (z₁, z₂) para dos entradas. En el ejemplo que seguimos, la puntuación de "tapete". Desde el episodio 9, la posición: la perilla que se está girando | [Ep. 5](#episodio-5) |
| f, g | "efe", "ge" | Funciones genéricas. f(g(z)) es una composición | [Ep. 5](#episodio-5) |
| f′(z) | "efe prima de zeta" | La derivada: la pendiente de f en z | [Ep. 5](#episodio-5) |
| Δ | "delta" | Un cambio pequeño en una entrada | [Ep. 5](#episodio-5) |
| R | "erre" | El peso total de las otras palabras candidatas (0.70 en el ejemplo), que se mantiene fijo mientras z cambia | [Ep. 5](#episodio-5) |
| ∂f/∂z₁ | "la parcial de efe con respecto a zeta uno" | Derivada parcial: cómo cambia f cuando solo cambia z₁ | [Ep. 6](#episodio-6) |
| ∇f | "el gradiente de efe" | Gradiente: el vector de todas las derivadas parciales | [Ep. 6](#episodio-6) |
| D_a f | "la pendiente de efe en la dirección a" | Derivada direccional: la pendiente de f en la dirección unitaria a | [Ep. 6](#episodio-6) |
| η | "eta" | Tamaño del paso: cuánto se mueve cada paso en contra del gradiente. El episodio 9 lo llama tasa de aprendizaje | [Ep. 6](#episodio-6) |
| N | "ene" | Número de términos de la pérdida. La media se divide entre N. Un término por cada token predicho, o por cada ejemplo | [Ep. 7](#episodio-7) |
| L(θ) | "ele de theta" | La pérdida: la media de las pérdidas de cada término, como función de los parámetros θ | [Ep. 7](#episodio-7) |
| y | "ye" | Etiqueta: la respuesta correcta de un ejemplo | [Ep. 7](#episodio-7) |
| ŷ | "ye con gorrito" | Predicción de un ejemplo: ŷ = Wu + β | [Ep. 7](#episodio-7) |
| Lik(θ) | "la verosimilitud de theta" | La verosimilitud: la probabilidad que el modelo le da a los datos que de verdad pasaron, como función de θ | [Ep. 8](#episodio-8) |
| τ | "tau" | Dispersión (desviación estándar) de la curva de campana. Esta serie reserva σ para la sigmoide | [Ep. 8](#episodio-8) |
| ∇_θ L(θ) | "el gradiente de la pérdida" | Gradiente de la pérdida con respecto a todas las perillas | [Ep. 9](#episodio-9) |
| ← | "pasa a ser" | Una actualización: el valor nuevo de la izquierda se calcula con los valores viejos de la derecha, como en θ ← θ − η ∇_θ L(θ) | [Ep. 9](#episodio-9) |
| κ | "kappa" | Inclinación del valle f(z) = κz²; κ > 0 | [Ep. 9](#episodio-9) |
| 1 − 2ηκ | "el factor" | Por lo que un paso multiplica a z, la distancia al fondo | [Ep. 9](#episodio-9) |
| c_max | "ce máx" | La mayor curvatura de la pérdida. El límite seguro para el paso es η < 2 ÷ c_max. Solo en el notebook | [Ep. 10](#episodio-10) |
| v | "ve" | Velocidad: el paso que la pelota de verdad da. Empieza en 0 | [Ep. 12](#episodio-12) |
| γ | "gamma" | Un número entre cero y uno que dice cuánta velocidad conserva la pelota | [Ep. 12](#episodio-12) |
| λ | "lambda" | Qué tan fuerte es el cargo: el cargo sobre una perilla z es λz². Un hiperparámetro, que se elige con el conjunto de validación | [Ep. 13](#episodio-13) |

Tres que se parecen y hay que mantener separadas: θ siempre son los parámetros del modelo y φ siempre es un ángulo; β es el vector de sesgo, mientras que b es un vector cualquiera; y "la regla de la cadena" significa la regla de la cadena de la probabilidad en los episodios 1 y 4, y la regla de la cadena del cálculo desde el episodio 5. Y λ es solo el cargo del episodio 13: la mayor curvatura del episodio 10 es c_max, no λ.

## Índice de la A a la Z

<details>
<summary><b>Todos los términos, en orden alfabético, con el episodio que los introduce</b></summary>

**A** · [Afín](#episodio-3) (3) · [Ajuste de mínimos cuadrados](#episodio-7) (7) · [Amortigua las oscilaciones](#episodio-12) (12) · [Ángulo, φ](#episodio-2) (2) · [Aprendizaje por refuerzo para razonamiento](#episodio-1) (1) · [Arg max](#episodio-8) (8) · Autorregresiva: véase [Generación (autorregresiva)](#episodio-1) (1)

**B** · Bias: véase [Sesgo (bias), β](#episodio-3) (3) · Bit: véase [Nat, bit](#episodio-4) (4)

**C** · [El caminante](#episodio-12) (12) · [Capa en lote](#episodio-3) (3) · [Capa lineal](#episodio-3) (3) · [El cargo, λz²](#episodio-13) (13) · [c_max, la mayor curvatura](#episodio-10) (10) · [Componente (entrada), aᵢ](#episodio-2) (2) · [Composición](#episodio-3) (3) · [Conjunto de entrenamiento, pérdida de entrenamiento](#episodio-13) (13) · [Conjunto de prueba](#episodio-13) (13) · [Conjunto de validación](#episodio-13) (13) · [Converger (en inglés, settle)](#episodio-9) (9) · [Convexa](#episodio-11) (11) · [Costo](#episodio-11) (11) · [Cresta](#episodio-11) (11) · Curva de campana: véase [Gaussiana (curva de campana)](#episodio-8) (8) · [Curva de nivel](#episodio-6) (6) · [Curvatura](#episodio-6) (6)

**D** · [Decaimiento de pesos](#episodio-13) (13) · [Decodificación voraz (greedy)](#episodio-1) (1) · [Derivada direccional, D_a f](#episodio-6) (6) · [Derivada, f′(z)](#episodio-5) (5) · [Derivada parcial, ∂f/∂z₁](#episodio-6) (6) · [Descenso de gradiente](#episodio-6) (6) · [Descenso de gradiente estocástico (SGD)](#episodio-10) (10) · [Desplazamiento vectorial (vector offset)](#episodio-2) (2) · Desviación estándar: véase [Falla típica](#episodio-10) (10) · [Dimensión, d](#episodio-2) (2) · [Dimensiones rebeldes](#episodio-2) (2) · [Dispersión, τ (tau)](#episodio-8) (8) · [Distribución categórica](#episodio-8) (8) · [Distribución de probabilidad](#episodio-4) (4) · [Divergencia KL, D_KL(q ‖ p)](#episodio-4) (4) · [Divergir](#episodio-9) (9)

**E** · ECM: véase [Error cuadrático medio (ECM, en inglés MSE)](#episodio-7) (7) · [El empujón](#episodio-12) (12) · Entrada: véase [Componente (entrada), aᵢ](#episodio-2) (2) · [Entrenamiento](#episodio-7) (7) · [Entropía cruzada, H(q, p)](#episodio-4) (4) · [Entropía, H(p)](#episodio-4) (4) · [Error](#episodio-10) (10) · [Error cuadrático medio (ECM, en inglés MSE)](#episodio-7) (7) · Error de generalización: véase [Error de prueba, error de generalización](#episodio-13) (13) · [Error de prueba, error de generalización](#episodio-13) (13) · Eta, η: véase [Tasa de aprendizaje, η (eta)](#episodio-9) (9) · [Etiqueta, y](#episodio-7) (7)

**F** · [El factor, 1 − 2ηκ](#episodio-9) (9) · [Falla típica](#episodio-10) (10)

**G** · [Gaussiana (curva de campana)](#episodio-8) (8) · [Generación (autorregresiva)](#episodio-1) (1) · [Generalización](#episodio-13) (8, 13) · [Gradiente, ∇f](#episodio-6) (6) · Greedy: véase [Decodificación voraz (greedy)](#episodio-1) (1) · [γ (gamma)](#episodio-12) (12)

**H** · [Hiperparámetro](#episodio-13) (13) · [Hipótesis distribucional](#episodio-2) (2)

**I** · [Imagen de las columnas](#episodio-3) (3) · Impulso: véase [Momentum (o impulso)](#episodio-12) (12) · [Inclinación, κ (kappa)](#episodio-9) (9) · [Inferencia](#episodio-1) (1) · [Insesgado](#episodio-10) (10)

**K** · Kappa, κ: véase [Inclinación, κ (kappa)](#episodio-9) (9)

**L** · Lambda, λ: véase [El cargo, λz²](#episodio-13) (13) · Largo (longitud): véase [Norma, ‖a‖](#episodio-2) (2) · [Log-verosimilitud](#episodio-8) (8) · [Log-verosimilitud negativa (NLL, por sus siglas en inglés)](#episodio-8) (8) · [Loro estocástico](#episodio-1) (1) · [Lote completo](#episodio-10) (10)

**M** · Mal condicionado: véase [Tazón alargado (mal condicionado)](#episodio-9) (9) · Mapa lineal: véase [Transformación lineal](#episodio-3) (3) · [Matriz](#episodio-3) (3) · [Matriz de pesos, W](#episodio-3) (3) · [Máxima verosimilitud](#episodio-8) (8) · [Media](#episodio-10) (10) · [Memorización](#episodio-1) (1) · Mini-batch: véase [Minilote (en inglés, mini-batch)](#episodio-10) (10) · [Minilote (en inglés, mini-batch)](#episodio-10) (10) · [Mínimo global](#episodio-11) (11) · [Mínimo local](#episodio-11) (11) · [Modelo de lenguaje grande (LLM)](#episodio-1) (1) · [Modelo de recompensa](#episodio-1) (1) · [Modelo del mundo](#episodio-1) (1) · [Momentum (o impulso)](#episodio-12) (12) · MSE: véase [Error cuadrático medio (ECM, en inglés MSE)](#episodio-7) (7) · [Muestreo](#episodio-1) (1)

**N** · [Nat, bit](#episodio-4) (4) · NLL: véase [Log-verosimilitud negativa (NLL, por sus siglas en inglés)](#episodio-8) (8) · [Norma, ‖a‖](#episodio-2) (2)

**O** · [Objetivo one-hot, q](#episodio-7) (7)

**P** · [Parada temprana](#episodio-13) (13) · [Parámetros (pesos), θ](#episodio-1) (1) · [Paso de gradiente](#episodio-6) (6) · [La pelota](#episodio-12) (12) · [Pendiente](#episodio-5) (5) · [Pendiente de la sorpresa](#episodio-5) (5) · [Pendiente del softmax, p(1 − p)](#episodio-5) (5) · [Pendiente secante](#episodio-5) (5) · [Pérdida, L(θ)](#episodio-7) (7) · Perillas: véase [Parámetros (pesos), θ](#episodio-1) (1) · [Perplejidad](#episodio-4) (4) · Pesos: véase [Parámetros (pesos), θ](#episodio-1) (1) · [Postentrenamiento](#episodio-1) (1) · [Predicción del siguiente token](#episodio-1) (1) · [Predicción, ŷ](#episodio-7) (7) · [Preentrenamiento](#episodio-1) (1) · [Prefijo, x<ₜ](#episodio-1) (1) · [Probabilidad condicional, p(xₜ \| x<ₜ)](#episodio-4) (4) · Probe: véase [Sonda (probe)](#episodio-1) (1) · [Producto de matrices, AB](#episodio-3) (3) · [Producto punto, a · b](#episodio-2) (2) · [Proyección](#episodio-2) (2) · [Punto silla](#episodio-11) (11)

**R** · [Regla de la cadena de la probabilidad](#episodio-1) (1) · [Regla de la cadena del cálculo](#episodio-5) (5) · [Regla de la potencia](#episodio-5) (5) · [Regla de las formas](#episodio-3) (3) · [Regla del cambio pequeño](#episodio-5) (5) · [Regla del cociente](#episodio-5) (5) · [Regularización](#episodio-13) (13) · [Reservado, pérdida reservada](#episodio-13) (13)

**S** · [Sesgo (bias), β](#episodio-3) (3) · Settle: véase [Converger (en inglés, settle)](#episodio-9) (9) · SGD: véase [Descenso de gradiente estocástico (SGD)](#episodio-10) (10) · [Similitud coseno, cos φ](#episodio-2) (2) · [Sobreajuste](#episodio-13) (13) · [Softmax](#episodio-4) (4) · [Softmax estable](#episodio-4) (4) · [Sonda (probe)](#episodio-1) (1) · [Sorpresa (surprisal)](#episodio-4) (4) · Sorteo: véase [Muestreo](#episodio-1) (1) · [Subajuste](#episodio-13) (13) · [Subdesbordamiento (underflow)](#episodio-8) (8) · Surprisal: véase [Sorpresa (surprisal)](#episodio-4) (4)

**T** · [Tamaño del lote](#episodio-10) (10) · [Tamaño del paso, η](#episodio-6) (6) · [Tasa de aprendizaje, η (eta)](#episodio-9) (9) · Tau, τ: véase [Dispersión, τ (tau)](#episodio-8) (8) · [Tazón alargado (mal condicionado)](#episodio-9) (9) · [Token](#episodio-1) (1) · [Tramo plano](#episodio-11) (11) · [Transformación lineal](#episodio-3) (3) · [Transpuesta, Aᵀ](#episodio-3) (3)

**U** · Underflow: véase [Subdesbordamiento (underflow)](#episodio-8) (8)

**V** · [Varianza](#episodio-10) (10) · [Vector, a](#episodio-2) (2) · [Vector de puntuaciones, h](#episodio-4) (4) · Vector offset: véase [Desplazamiento vectorial (vector offset)](#episodio-2) (2) · [Velocidad máxima](#episodio-12) (12) · [Velocidad, v](#episodio-12) (12) · [Verosimilitud, Lik(θ)](#episodio-8) (8) · [Vocabulario, V](#episodio-1) (1)

</details>

## Términos por episodio

### Episodio 1

**[Qué es realmente un LLM](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/)** · Parte I: Fundamentos · [video](https://youtu.be/bCpj4ApGjfk) · [informe de investigación](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/research-brief.md)

| Término | Significado |
|---|---|
| Modelo de lenguaje grande (LLM) | Una función aprendida que va del texto que llevamos a una probabilidad para cada posible siguiente token, más el programa pequeño que la corre |
| Parámetros (pesos), θ | Los números aprendidos dentro de un modelo: las perillas. Los fija el entrenamiento y quedan fijos mientras usas el modelo. Llama 2 70B tiene 70 mil millones; GPT-2 small tiene 124 millones. "Parámetro" es la palabra formal para una perilla |
| Token | Un pedazo de texto que el modelo lee y escribe: normalmente una palabra o parte de una palabra, muchas veces con el espacio pegado al principio |
| Vocabulario, V | La lista fija de todos los tokens que conoce un modelo. 50,257 en GPT-2 |
| Prefijo, x<ₜ | Los tokens hasta ahora, antes de la posición que se va a predecir |
| Predicción del siguiente token | Calcular una probabilidad para cada token del vocabulario como el siguiente |
| Generación (autorregresiva) | Predecir, escoger, agregar, repetir: un token a la vez, y cada uno se agrega al prefijo |
| Decodificación voraz (greedy) | Escoger siempre el único token siguiente más probable |
| Muestreo | Sacar el siguiente token al azar, en proporción a su probabilidad (un "sorteo") |
| Regla de la cadena de la probabilidad | La probabilidad de una secuencia completa es el producto de la probabilidad de cada token dados los tokens anteriores: P(x₁, …, xₙ) = Π p(xₜ \| x<ₜ). Se resuelve a mano en el episodio 4. No es la regla de la cadena del cálculo del episodio 5 |
| Preentrenamiento | Entrenar sobre un corpus muy grande para predecir el siguiente token en cada posición. El propio texto trae sus respuestas (autosupervisado). A fondo: episodios 7–19 y 28 |
| Postentrenamiento | Adaptar un modelo preentrenado para que siga instrucciones, por ejemplo afinándolo con respuestas escritas por personas y optimizándolo contra un modelo que aprendió cómo ordenan las respuestas las personas. A fondo: episodio 31 |
| Modelo de recompensa | Un modelo entrenado para predecir cuál de varias respuestas pondrían más arriba las personas |
| Aprendizaje por refuerzo para razonamiento | Entrenamiento adicional con problemas de respuestas verificables, como matemáticas y código |
| Inferencia | Correr un modelo ya entrenado para producir resultados. Los parámetros se leen, no se cambian |
| Sonda (probe) | Un modelo pequeño entrenado para leer una propiedad (como un tablero de Othello) a partir de las activaciones internas de otro modelo. A fondo: episodio 19 |
| Memorización | Reproducir palabra por palabra el texto de entrenamiento. Es real, pero no es lo mismo que buscar el texto en una base de datos. A fondo: episodio 34 |
| Modelo del mundo | Una representación interna del estado del mundo que generó los datos (un tablero, un mapa de calles) |
| Loro estocástico | El argumento de 2021 de que los modelos de lenguaje cosen al azar formas que ya vieron, según la probabilidad, sin referencia al significado. Una postura dentro de un debate abierto |

### Episodio 2

**[Vectores: cómo decide un modelo que dos palabras se parecen](Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/)** · Parte I: Fundamentos · [video](https://youtu.be/-x8oTuH07MQ) · [informe de investigación](Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/research-brief.md)

| Término | Significado |
|---|---|
| Vector, a | Una lista ordenada de números; también un punto, o una flecha desde el origen |
| Dimensión, d | Cuántos números tiene el vector (3 en los vectores de juguete del episodio; 768 en BERT y GPT-2) |
| Componente (entrada), aᵢ | El i-ésimo número de la lista |
| Producto punto, a · b | Σᵢ aᵢbᵢ: multiplica las entradas que se corresponden, y luego suma. Es igual a ‖a‖ ‖b‖ cos φ |
| Norma, ‖a‖ | El largo (o la longitud) del vector, √(a · a) |
| Ángulo, φ | El ángulo entre dos vectores (θ se reserva para los parámetros del modelo) |
| Similitud coseno, cos φ | a · b / (‖a‖ ‖b‖): entre −1 y 1, no depende del largo. Conserva la dirección y quita el largo |
| Proyección | Hasta dónde llega un vector a lo largo de otro; la "sombra" en la imagen del sol |
| Hipótesis distribucional | Las palabras que aparecen en contextos parecidos tienden a tener significados parecidos (formulación de Turney y Pantel de la idea que Harris propuso en 1954) |
| Desplazamiento vectorial (vector offset) | El método de la analogía: mujer − hombre + rey, y luego la palabra con el coseno más alto |
| Dimensiones rebeldes | Unas cuantas coordenadas tan grandes que dominan la similitud coseno (Timkey y van Schijndel, 2021) |

### Episodio 3

**[Matrices como máquinas](Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/)** · Parte I: Fundamentos · [video](https://youtu.be/xzxNgb1iA9s) · [informe de investigación](Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/research-brief.md)

| Término | Significado |
|---|---|
| Matriz | Una cuadrícula de números que se lee como una regla que mueve vectores; forma = filas × columnas |
| Transformación lineal | Una regla que mueve vectores de manera que las rectas siguen siendo rectas y el origen se queda fijo. También se le llama mapa lineal |
| Imagen de las columnas | La columna j de una matriz es el lugar donde cae la j-ésima flecha de la base |
| Producto de matrices, AB | (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ: la fila i de A · la columna j de B; solo está definido cuando las columnas de A = las filas de B |
| Regla de las formas | (m×k)(k×r) = m×r: los tamaños de adentro deben coincidir, y el resultado se queda con los tamaños de afuera |
| Composición | ABu = A(Bu): la matriz de la derecha actúa primero |
| Capa lineal | h = Wu + β; u tiene d números, W es d_out × d, β y h tienen d_out números |
| Matriz de pesos, W | La matriz de una capa lineal, de forma d_out × d |
| Sesgo (bias), β | El vector que se suma a cada salida; desplaza, lo que un mapa lineal por sí solo no puede |
| Afín | Lineal más un desplazamiento; la palabra honesta para una capa con sesgo |
| Transpuesta, Aᵀ | Las filas se vuelven columnas: (Aᵀ)ᵢⱼ = Aⱼᵢ |
| Capa en lote | U Wᵀ + β, una fila por token; forma (n×d)(d×d_out) = n×d_out |

### Episodio 4

**[Probabilidad, entropía y perplejidad, resueltas a mano](Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/)** · Parte I: Fundamentos · [video](https://youtu.be/eG2uJ_21SJU) · [informe de investigación](Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/research-brief.md)

| Término | Significado |
|---|---|
| Distribución de probabilidad | Un número de 0 a 1 para cada resultado; juntos suman 1 |
| Probabilidad condicional, p(xₜ \| x<ₜ) | La distribución del siguiente token, dado el prefijo |
| Vector de puntuaciones, h | La salida de la última capa, un número por cada token del vocabulario (la h = Wu + β del episodio 3) |
| Softmax | exp(hᵢ) / Σⱼ exp(hⱼ): convierte cualquier lista de puntuaciones en una distribución |
| Softmax estable | Resta primero la puntuación más grande; misma respuesta, sin desbordamiento |
| Sorpresa (surprisal) | −ln p (en nats) o −log₂ p (en bits). Los resultados raros sorprenden más; un resultado seguro no sorprende nada |
| Nat, bit | Las unidades de la sorpresa y la entropía: nats con el logaritmo natural, bits con log₂ |
| Entropía, H(p) | −Σ pᵢ ln pᵢ: la sorpresa promedio de una distribución |
| Entropía cruzada, H(q, p) | −Σ qᵢ ln pᵢ: la sorpresa medida con las probabilidades del modelo, promediada sobre lo que de verdad pasa. Con un objetivo one-hot es simplemente la sorpresa de la palabra observada (episodio 7) |
| Divergencia KL, D_KL(q ‖ p) | H(q, p) − H(q); nunca es negativa, y es cero solo cuando p = q |
| Perplejidad | e a la entropía cruzada promedio por token del texto observado; 2^H en bits. El episodio 7 muestra que es e elevada a la pérdida: la misma medición en otra unidad |

### Episodio 5

**[Derivadas y la regla de la cadena, a mano](Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/)** · Parte I: Fundamentos · [video](https://youtu.be/_1gPsO11-Ek) · [informe de investigación](Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/research-brief.md)

| Término | Significado |
|---|---|
| Derivada, f′(z) | La pendiente de f en z: qué tan rápido cambia la salida, por cada unidad de entrada, en un punto |
| Pendiente | Mueve un poquito una perilla: ¿qué tan rápido cambia la salida? Positiva significa cuesta arriba en esa dirección |
| Regla del cambio pequeño | f(z + Δ) ≈ f(z) + Δ · f′(z), buena para una Δ pequeña |
| Pendiente secante | (f(z + Δ) − f(z)) ÷ Δ: la pendiente medida con un paso finito; se acerca a f′(z) cuando Δ se encoge |
| Regla de la potencia | d/dz zⁿ = n zⁿ⁻¹; para z², 2z |
| Regla del cociente | (arriba ÷ abajo)′ = (arriba′ · abajo − arriba · abajo′) ÷ abajo² |
| Regla de la cadena del cálculo | d/dz f(g(z)) = f′(g(z)) · g′(z): multiplica los efectos a lo largo de una cadena. No es la regla de la cadena de la probabilidad |
| Pendiente de la sorpresa | d/dp (−ln p) = −1/p |
| Pendiente del softmax, p(1 − p) | La pendiente de una probabilidad del softmax con respecto a su propia puntuación |

### Episodio 6

**[El gradiente y el paso, a mano](Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/)** · Parte I: Fundamentos · [video](https://youtu.be/SQzDj2jtptc) · [informe de investigación](Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/research-brief.md)

| Término | Significado |
|---|---|
| Derivada parcial, ∂f/∂z₁ | Cómo cambia f cuando solo se mueve z₁, con todo lo demás congelado |
| Gradiente, ∇f | El vector de todas las derivadas parciales; apunta hacia la subida más empinada |
| Derivada direccional, D_a f | La pendiente en una dirección unitaria a: ∇f · a = ‖∇f‖ cos φ |
| Curva de nivel | Una curva donde f tiene un solo valor; en el tazón del episodio, elipses alrededor de (0, 0) |
| Paso de gradiente | z ← z − η∇f: un movimiento en contra del gradiente |
| Tamaño del paso, η | Cuánto se mueve cada paso en contra del gradiente; el episodio 9 lo llama tasa de aprendizaje |
| Curvatura | Qué tan rápido cambia la propia pendiente; es lo que hace que los pasos grandes vayan cuesta arriba |
| Descenso de gradiente | Dar pasos de gradiente una y otra vez. El episodio 9 escribe la regla como θ ← θ − η ∇_θ L(θ), repetida hasta que el gradiente sea cero o casi cero |

### Episodio 7

**[La pérdida, a mano](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/)** · Parte II: Cómo aprenden las máquinas · video en español: próximamente (mientras tanto, [la versión en inglés](https://youtu.be/ia7aFhn_20k)) · [informe de investigación](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/research-brief.md)

| Término | Significado |
|---|---|
| Entrenamiento | Cambiar θ para que la pérdida sea chica |
| Etiqueta, y | La respuesta correcta de un ejemplo |
| Predicción, ŷ | Lo que da el modelo: ŷ = Wu + β |
| Pérdida, L(θ) | Un solo número, la media de N castigos (uno por término), que el entrenamiento empuja hacia abajo. En palabras sencillas: qué tan mal está el modelo. Imagínala como tu altura en un terreno (episodio 11) |
| Error cuadrático medio (ECM, en inglés MSE) | La pérdida para números: (1/N) Σ (yᵢ − ŷᵢ)² |
| Ajuste de mínimos cuadrados | Los W y β con el ECM más chico |
| Objetivo one-hot, q | 1 para la palabra observada, 0 para todas las demás |

### Episodio 8

**[Máxima verosimilitud](Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/)** · Parte II: Cómo aprenden las máquinas · video en español: próximamente (mientras tanto, [la versión en inglés](https://youtu.be/u1bSbpKfF6g)) · [informe de investigación](Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/research-brief.md)

| Término | Significado |
|---|---|
| Verosimilitud, Lik(θ) | La probabilidad que el modelo le da a los datos que de verdad pasaron, como función de las perillas θ |
| Máxima verosimilitud | Elegir la θ que hace más probables los datos reales |
| Log-verosimilitud | ln Lik(θ): la suma de los logaritmos de las probabilidades |
| Log-verosimilitud negativa (NLL, por sus siglas en inglés) | −ln Lik(θ); dividida entre N, es la pérdida |
| Subdesbordamiento (underflow) | Un producto tan chico que la computadora lo redondea a cero (0.5¹⁰⁷⁵ en float64) |
| Arg max | La θ que da el valor más grande; el logaritmo no la cambia |
| Gaussiana (curva de campana) | La distribución de ruido que hay detrás del error cuadrático |
| Dispersión, τ (tau) | Qué tan ancha es la curva de campana. Esta serie reserva σ para la sigmoide |
| Distribución categórica | Una probabilidad para cada palabra del vocabulario: la salida del softmax |
| Generalización | Hacerlo bien con datos que el modelo nunca ha visto. A fondo: [episodio 13](#episodio-13) |

### Episodio 9

**[Descenso de gradiente, 1 de 2](Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/)** · Parte II: Cómo aprenden las máquinas · video en español: próximamente (mientras tanto, [la versión en inglés](https://youtu.be/9H0EDfR4wFo)) · [informe de investigación](Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/research-brief.md)

| Término | Significado |
|---|---|
| Tasa de aprendizaje, η (eta) | El tamaño del paso: qué tan lejos llega cada paso |
| Inclinación, κ (kappa) | Qué tan empinado es el valle f(z) = κz²; κ > 0 |
| El factor, 1 − 2ηκ | Por lo que cada paso multiplica la distancia al fondo |
| Converger (en inglés, settle) | Los pasos se acercan al fondo: el factor es menor que 1 en tamaño |
| Divergir | Los números se escapan y crecen sin fin: el factor es mayor que 1 en tamaño |
| Tazón alargado (mal condicionado) | Un tazón mucho más empinado en una dirección que en otra; la dirección empinada pone el límite y la suave paga por ello |

### Episodio 10

**[Descenso de gradiente, 2 de 2](Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/)** · Parte II: Cómo aprenden las máquinas · video en español: próximamente (mientras tanto, [la versión en inglés](https://youtu.be/775cpR2pelw)) · [informe de investigación](Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/research-brief.md)

| Término | Significado |
|---|---|
| Media | Otra palabra para promedio. La pérdida como media: el promedio de las N penalizaciones |
| Error | La altura del punto menos la altura de la recta, y − ŷ. Negativo quiere decir que la recta queda demasiado alta |
| Lote completo | Los N términos de la pérdida, usados juntos para un paso |
| Minilote (en inglés, mini-batch) | Un puñado pequeño y al azar de los términos, usado para un paso |
| Tamaño del lote | Cuántos términos tiene un minilote |
| Descenso de gradiente estocástico (SGD) | Descenso de gradiente donde cada paso usa un minilote al azar. Estocástico solo quiere decir aleatorio |
| Insesgado | Casi siempre se equivoca en una extracción, pero acierta en promedio |
| Varianza | La distancia promedio al cuadrado a la media. Al cuadrado, para que las fallas hacia arriba y hacia abajo no se cancelen |
| Falla típica | La raíz cuadrada de la varianza (la desviación estándar; para un promedio de extracciones, también se llama error estándar) |
| c_max | La mayor curvatura de la pérdida (el mayor valor propio de su matriz de curvatura). El límite seguro es η < 2 ÷ c_max. Solo en el notebook. No es λ: esa letra es solo el cargo del episodio 13 |

### Episodio 11

**[Dónde se atora el descenso de gradiente](Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/)** · Parte II: Cómo aprenden las máquinas · video en español: próximamente (mientras tanto, [la versión en inglés](https://youtu.be/eEh0VeqEbX4)) · [informe de investigación](Episodio%2011%20-%20D%C3%B3nde%20se%20atora%20el%20descenso%20de%20gradiente/research-brief.md)

| Término | Significado |
|---|---|
| Punto silla | Terreno que se curva hacia arriba en una dirección y hacia abajo en otra, como una papa frita. Plano en el centro, pero no es un valle |
| Cresta | La línea a lo largo de lo alto de la colina del punto silla (z₂ = 0) |
| Tramo plano | Un tramo largo de terreno con una pendiente diminuta, donde cada paso es diminuto |
| Mínimo global | El punto más bajo de todos |
| Mínimo local | Un valle que solo es el más bajo de su propio vecindario |
| Convexa | La palabra matemática para un solo tazón, sin otras hondonadas |
| Costo | Otra palabra para pérdida (la palabra de Goodfellow, Bengio y Courville) |

### Episodio 12

**[El momentum, a mano](Episodio%2012%20-%20El%20momentum%2C%20a%20mano/)** · Parte II: Cómo aprenden las máquinas · video en español: próximamente (mientras tanto, [la versión en inglés](https://youtu.be/NdmZ15SWEsU)) · [informe de investigación](Episodio%2012%20-%20El%20momentum%2C%20a%20mano/research-brief.md)

| Término | Significado |
|---|---|
| El caminante | El descenso de gradiente simple: se detiene, siente la pendiente, da un paso y se olvida (el nombre viene del episodio 11) |
| La pelota | El caminante con memoria: lleva su velocidad de un paso al siguiente |
| El empujón | η × pendiente, el paso completo del caminante |
| Velocidad, v | Rapidez con dirección: el paso que la pelota de verdad da. Empieza en 0 |
| γ (gamma) | Un número entre cero y uno que dice cuánta velocidad conservamos |
| Momentum (o impulso) | El nombre de la regla de la pelota: v ← γ·v + η × pendiente, y luego z ← z − v |
| Velocidad máxima | Donde v se estabiliza con un empujón constante: el empujón ÷ (1 − γ) |
| Amortigua las oscilaciones (en inglés, dampens oscillations) | Calma el vaivén |

### Episodio 13

**[Generalización](Episodio%2013%20-%20Generalizaci%C3%B3n/)** · Parte II: Cómo aprenden las máquinas · video en español: próximamente (mientras tanto, [la versión en inglés](https://youtu.be/PQ_nZeg30SM)) · [informe de investigación](Episodio%2013%20-%20Generalizaci%C3%B3n/research-brief.md)

| Término | Significado |
|---|---|
| Generalización | Rendir bien con datos que el modelo nunca ha visto: "the ability to perform well on previously unobserved inputs" (es decir, la capacidad de rendir bien con entradas que no se habían observado antes), según Goodfellow, Bengio y Courville. Se nombró por primera vez en el episodio 8 |
| Conjunto de entrenamiento, pérdida de entrenamiento | Los ejemplos que se usan para girar las perillas, y la pérdida con ellos. La tarea |
| Reservado, pérdida reservada | Ejemplos que se apartan, y la misma pérdida calculada con ellos. Nunca se da un paso con ellos; sirven solo para medir |
| Conjunto de validación | Datos reservados que se usan para tomar decisiones: qué modelo, qué tasa de aprendizaje, cuándo parar. El examen de práctica |
| Conjunto de prueba | Datos reservados que se leen una sola vez, hasta el final, para una calificación final justa. El examen final. Nunca se usa para tomar una decisión |
| Hiperparámetro | Un ajuste que el entrenamiento mismo no aprende: qué modelo, la tasa de aprendizaje, cuándo parar, λ. Se elige con el conjunto de validación |
| Subajuste | El modelo ni siquiera puede ajustarse a lo que entrena: su pérdida de entrenamiento se queda alta (la recta plana) |
| Sobreajuste | Una brecha demasiado grande entre el error de entrenamiento y el error con datos nuevos (la curva: 0 en los puntos que vio, 9 en uno nuevo) |
| Error de prueba, error de generalización | El error con datos nuevos |
| Parada temprana | Revisa la pérdida de validación cada cierto tiempo, guarda una copia de las perillas en cada nuevo mínimo y entrega la mejor copia, no la última |
| Regularización | Cualquier cambio en cómo aprende un modelo que busca bajar su error con datos nuevos, pero no su error de entrenamiento. La parada temprana y el cargo son dos tipos |
| El cargo, λz² | Un término extra en la pérdida que crece con el tamaño de una perilla. A menudo se le llama penalización, pero solo mira la perilla, nunca un ejemplo |
| λ (lambda) | Qué tan fuerte es el cargo. Una λ demasiado grande hace que el modelo se subajuste |
| Decaimiento de pesos | El cargo durante el entrenamiento: encoge un poco las perillas antes de cada paso de siempre |

---

[Volver al inicio en español](README.md) · [Back to the English README](../README.md) · [Glosario en inglés](../docs/glossary.md)
