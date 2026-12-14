# Episodio 1, informe de investigación: Qué es realmente un LLM

Los hechos detrás del episodio 1, con sus fuentes. Todas las probabilidades del video se midieron con **GPT-2 small** (124M de parámetros); el [notebook complementario](notebook.ipynb) reproduce cada una.

**Ejemplo de toda la serie:**

> "El gato se sentó en el tapete porque estaba cansado." (En inglés: "The cat sat on the mat because it was tired.")

## Objetivos de aprendizaje

1. Explicar que un LLM es una distribución de probabilidad sobre el siguiente token, más el código que saca muestras de ella.
2. Escribir la predicción del siguiente token como una ecuación y explicar cómo la generación la repite.
3. Describir las etapas de construcción de un LLM moderno: preentrenamiento, postentrenamiento, una etapa más nueva de razonamiento e inferencia.
4. Sopesar la evidencia sobre tres afirmaciones comunes: "es una base de datos", "no entiende nada" y "piensa como una persona".

## Notación nueva en este episodio

| Símbolo | Significado |
|---|---|
| θ | Todos los parámetros aprendidos del modelo (las "perillas") |
| V | El vocabulario: todos los tokens que el modelo puede producir (50,257 en GPT-2) |
| x₁, x₂, … xₜ | Los tokens de una secuencia, numerados |
| x<ₜ | El prefijo: todos los tokens antes de la posición t |
| p<sub>θ</sub>(xₜ \| x<ₜ) | La probabilidad que da el modelo para el siguiente token, dado el prefijo |
| ~ | "se saca de": xₜ ~ p<sub>θ</sub> quiere decir que el siguiente token se muestrea de la distribución |

La temperatura se presenta en el episodio 26.

## 1. Qué hay en tu disco

Un modelo abierto es un archivo de parámetros más un programa pequeño que los corre. Karpathy lo plantea exactamente así en su charla de 2023: para Llama 2 70B, un archivo de parámetros de unos 140 GB (70 mil millones de números de 2 bytes cada uno) y más o menos 500 líneas de C para correrlo, sin otras dependencias. [S1]

## 2. La predicción del siguiente token, medida

GPT-2 small, prompt "The cat sat on the" ("El gato se sentó en el"; se reproduce en el notebook, paso 3):

| Lugar | Siguiente token | Probabilidad |
|---:|---|---:|
| 1 | floor (piso) | 7.6% |
| 2 | bed (cama) | 6.5% |
| 3 | couch (sillón) | 5.4% |
| 4 | ground (suelo) | 5.2% |
| 5 | edge (borde) | 4.8% |
| 31 | **mat** (tapete) | **0.40%** |

El modelo devuelve una probabilidad para cada uno de los 50,257 tokens de V, y suman 1. La palabra esperada, "mat", está muy abajo en la lista: el modelo no está recuperando una oración guardada.

**El prefijo crece y la distribución se calcula de nuevo** (notebook, paso 4):

| Prefijo | Siguiente token en nuestra oración | Probabilidad (lugar) |
|---|---|---:|
| The cat sat | on | 22% (1) |
| The cat sat on | the | 45% (1) |
| The cat sat on the mat because | it | 22% (1) |
| The cat sat on the mat because it | was | 32% (1) |

**La única ecuación:**

> p<sub>θ</sub>(xₜ | x<ₜ)

**La generación es la ecuación en un ciclo:** predice la distribución, escoge un token (xₜ ~ p<sub>θ</sub>), agrégalo, repite. La decodificación voraz (greedy; tomar siempre el token más probable) desde "The cat sat on the" da *"The cat sat on the floor, and the cat was still asleep."* (es decir, "El gato se sentó en el piso, y el gato seguía dormido."). El muestreo aleatorio da una continuación distinta en cada sorteo.

**Probabilidad de una oración completa (regla de la cadena):**

> p(x₁, …, x<sub>T</sub>) = ∏ₜ p<sub>θ</sub>(xₜ | x<ₜ)

Para la oración que nos acompaña, GPT-2 small le asigna alrededor de 1.5 × 10⁻¹⁷ a los diez tokens después de "The". Es diminuta porque toda oración es una entre un número astronómico de oraciones posibles. El episodio 4 convierte números así en una puntuación comparable.

## 3. Por qué predecir es un problema profundo

Shannon (1951) midió qué tan predecible es el inglés pidiéndole a la gente que adivinara la siguiente letra de un texto. Con contexto largo estimó de 0.6 a 1.3 bits por letra, lo que quiere decir que más o menos tres cuartas partes de las letras son predecibles en principio. [S2] Predecir bien exige gramática, hechos, seguirle la pista a quién es "it" (el pronombre en inglés) y saber que a las preguntas suelen seguirles respuestas. La predicción es el objetivo; la capacidad es lo que ese objetivo recompensa.

## 4. Cómo se ajustan las perillas

| Etapa | Qué pasa | Dónde |
|---|---|---|
| **Preentrenamiento** | Predecir el siguiente token en cada posición de un corpus de texto muy grande. El texto trae sus propias respuestas (autosupervisado). | Episodios 7 al 19 y 28 |
| **Postentrenamiento** | Adaptar el modelo para que siga instrucciones. InstructGPT (2022) fijó la plantilla: unas 40 personas escribieron respuestas para unos 13,000 prompts con los que se hizo el ajuste fino; luego esas personas ordenaron de 4 a 9 respuestas por prompt para entrenar un modelo de recompensa; después el modelo se optimizó contra esa recompensa con unos 31,000 prompts más. [S3] | Episodio 31 |
| **RL para razonamiento (más nueva)** | Aprendizaje por refuerzo (reinforcement learning, RL) en problemas con respuestas comprobables, como matemáticas y código. DeepSeek-R1-Zero subió el pass@1 de AIME 2024 de 15.6% a 71.0% solo con esta etapa. Un avance de 2025, no una receta universal. [S8] | Más adelante, en la Parte V |
| **Inferencia** | Usar las perillas ya fijas, un token a la vez. La parte que tú usas. | Episodio 26 (muestreo) |

## 5. Tres afirmaciones, revisadas

**"Es una base de datos que copia texto."** En parte es cierto: los modelos pueden reproducir palabra por palabra parte del texto de entrenamiento, así que la memorización existe (episodio 34). Pero adentro no hay un corpus que consultar: el entrenamiento comprime patrones en los parámetros, y un archivo de 140 GB de números no puede contener internet. Si nuestra oración estuviera guardada, "mat" no saldría en el lugar 31.

**"No entiende nada."** Evidencia de estructura interna: Li et al. entrenaron un modelo tipo GPT con secuencias de jugadas de Othello, sin reglas y sin tablero. Una sonda no lineal recuperó el estado del tablero a partir de sus activaciones con 1.7% de error, contra alrededor de 26% en una red inicializada al azar (en ese artículo las sondas lineales no funcionaron). [S4] Después, Nanda, Lee y Wattenberg encontraron que el tablero está codificado de forma lineal cuando las casillas se etiquetan como *mías* o *tuyas* respecto al jugador al que le toca mover, y que editar esas direcciones cambia las jugadas que predice el modelo. [S5]
Evidencia de límites: Vafa et al. entrenaron transformers con indicaciones de taxi vuelta por vuelta en Manhattan. La predicción de la siguiente vuelta fue casi perfecta, pero el mapa de calles que implicaban los modelos se parecía poco a Manhattan, y unos pequeños desvíos al azar hacían que el desempeño se desplomara. [S6] Una predicción fuerte no garantiza un modelo coherente del mundo.

**"Piensa como una persona."** El artículo de 2021 sobre los "loros estocásticos" (stochastic parrots) sostiene que los modelos de lenguaje hilan formas lingüísticas de sus datos de entrenamiento según información probabilística de cómo se combinan, sin referencia al significado. [S7] Es una postura seria; los resultados de Othello son una respuesta seria. La fluidez no es pensamiento, y si estos sistemas entienden algo todavía se discute.

## Pregunta de comprobación

Si un modelo se entrena solo para predecir el siguiente token, ¿por qué aun así podría aprender a responder preguntas?

<details><summary>Respuesta</summary>

El texto está lleno de preguntas seguidas de respuestas. La forma más barata de predecir lo que viene después de una pregunta, a lo largo de millones de ellas, es aprender la estructura que produce buenas respuestas.

</details>

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S1 | Karpathy, "[1hr Talk] Intro to Large Language Models" (YouTube, November 2023). https://www.youtube.com/watch?v=zjkBMFhNj_g | An LLM as a parameter file plus code |
| S2 | Shannon, "Prediction and Entropy of Printed English," *Bell System Technical Journal* 30(1), 50–64 (1951). https://doi.org/10.1002/j.1538-7305.1951.tb01366.x | Predictability of English |
| S3 | Ouyang et al., "Training language models to follow instructions with human feedback," arXiv:2203.02155 (2022). https://arxiv.org/abs/2203.02155 | Post-training steps and dataset sizes |
| S4 | Li et al., "Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task," ICLR 2023, arXiv:2210.13382. https://arxiv.org/abs/2210.13382 | Othello-GPT probes |
| S5 | Nanda, Lee and Wattenberg, "Emergent Linear Representations in World Models of Self-Supervised Sequence Models," arXiv:2309.00941 (2023). https://arxiv.org/abs/2309.00941 | Linear mine/yours representation |
| S6 | Vafa et al., "Evaluating the World Model Implicit in a Generative Model," NeurIPS 2024, arXiv:2406.03689. https://arxiv.org/abs/2406.03689 | Taxi-map study |
| S7 | Bender, Gebru, McMillan-Major and Shmitchell, "On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?" FAccT 2021, pp. 610–623. https://doi.org/10.1145/3442188.3445922 | The "stochastic parrot" position |
| S8 | DeepSeek-AI, "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning," arXiv:2501.12948 (2025). https://arxiv.org/abs/2501.12948 | Reasoning RL stage |
| S9 | Radford et al., "Language Models are Unsupervised Multitask Learners" (OpenAI, 2019). https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf | GPT-2, the model measured in this episode |
| S10 | Jurafsky and Martin, *Speech and Language Processing*, 3rd edition draft (chapters online). https://web.stanford.edu/~jurafsky/slp3/ | Background reading (n-grams, transformers, post-training) |
| S72 | Polo Club, Transformer Explainer (interactive tool). https://poloclub.github.io/transformer-explainer/ | Further exploration: runs GPT-2 small in your browser and shows the same next-token probabilities |

**Para explorar más:** [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) (Polo Club) [S72] corre GPT-2 small en tu navegador y muestra las mismas probabilidades del siguiente token.
