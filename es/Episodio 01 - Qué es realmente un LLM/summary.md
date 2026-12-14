# Episodio 1 en una página: Qué es realmente un LLM

[Página del episodio](README.md) · [Video](https://youtu.be/bCpj4ApGjfk) · [Hoja de ejercicios](worksheet.md)

## La gran idea

Un LLM es una función. Entra el texto hasta ahora; sale una probabilidad para cada posible siguiente token. El texto sale de correr esa función en un ciclo: predecir, escoger, agregar, repetir. Todo lo que el modelo "sabe" vive en sus parámetros, los números que fijó el entrenamiento.

## Las reglas

- p<sub>θ</sub>(x<sub>t</sub> | x<sub>&lt;t</sub>): la probabilidad que da el modelo para el siguiente token, dados todos los tokens anteriores.
- La probabilidad de una oración es el producto de un factor así por cada token (la regla de la cadena).
- Escoger un token: la decodificación voraz toma el más probable; el muestreo saca uno al azar, según las probabilidades.

## El ejemplo resuelto

Aquí no se resuelve nada a mano. Todos los números, salvo el tamaño del archivo, se midieron con GPT-2 small (124M de parámetros):

- Después de "The cat sat on the", los 50,257 tokens reciben una probabilidad, y suman 1.
- Los cinco primeros: floor 7.6%, bed 6.5%, couch 5.4%, ground 5.2%, edge 4.8%. "mat" es el lugar 31, con 0.40%.
- Tomar siempre el más probable da "The cat sat on the floor, and the cat was still asleep."
- Los diez tokens después de "The" se multiplican hasta dar alrededor de 1.5 × 10⁻¹⁷.
- Llama 2 70B: 70 mil millones de parámetros × 2 bytes = 140 GB, con unas 500 líneas de C.

## El error que debes evitar

Pensar que un LLM es una base de datos que busca y copia oraciones: entonces "mat" saldría primero, no en el lugar 31. Y la fluidez no prueba comprensión ni su ausencia: Othello-GPT construyó un tablero que nunca vio; los modelos de taxis predijeron las vueltas con un mapa que no existe.

## Términos clave

Modelo de lenguaje grande · parámetros (θ) · token · vocabulario (V) · decodificación voraz · muestreo. Definiciones: [glosario, episodio 1](../glosario.md#episodio-1).

## A dónde ir después

[Episodio 2: Vectores: cómo decide un modelo que dos palabras se parecen](../Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/). La palabra "gato" como lista de números.
