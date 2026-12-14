# Episodio 4 en una página: Probabilidad, entropía y perplejidad, resueltas a mano

[Página del episodio](README.md) · [Video](https://youtu.be/eG2uJ_21SJU) · [Hoja de ejercicios](worksheet.md)

## La gran idea

El softmax convierte las puntuaciones de la última capa en probabilidades. La sorpresa, la entropía y la perplejidad miden qué tan sorprendido está un modelo, y la perplejidad es la calificación estándar de los modelos de lenguaje.

## Las reglas

- Regla de la cadena: la probabilidad de una oración es el producto de las probabilidades de sus tokens siguientes. Los logaritmos lo vuelven una suma.
- Softmax: exp(hᵢ) ÷ Σⱼ exp(hⱼ). Sumar el mismo número a todas las puntuaciones no cambia nada.
- Sorpresa: −ln p, en nats (÷ ln 2 para bits). Entropía: H = −Σ pᵢ ln pᵢ, la sorpresa promedio.
- Perplejidad: e elevado a la sorpresa promedio de los tokens vistos. Para un token es 1 ÷ p.

## El ejemplo resuelto

- Softmax de h = (0, 1, 2): e⁰ = 1, e¹ = 2.718, e² = 7.389; suma 11.107; resultado 0.090, 0.245, 0.665. Sumar 5 da los mismos tres números.
- Entropía: cuatro resultados iguales, 1.386 nats (2 bits). Modelo A (tapete 0.30, piso 0.20, sofá 0.15, otro 0.35): 1.335 nats. Modelo B (sofá 0.97, los demás 0.01): unos 0.17 nats.
- Perplejidad: "tapete" con 0.30 da 1 ÷ 0.30 = 3.33. "on" (0.22) y "the" (0.45) de GPT-2 small dan unos 3.2. La oración completa de diez tokens, unos 48.

## El error que debes evitar

Leer la perplejidad como "el número de opciones", o seguro como correcto. "Número de opciones" es exacto solo si todos los resultados son igual de probables. Y una entropía baja indica seguridad, no acierto: el modelo B está muy seguro de "sofá", pero si llega "tapete" (0.01), su perplejidad es 100.

## Términos clave

Distribución de probabilidad · softmax · sorpresa · entropía · entropía cruzada · perplejidad. Definiciones: [glosario, episodio 4](../glosario.md#episodio-4).

## A dónde ir después

[Episodio 5: Derivadas y la regla de la cadena, a mano](../Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/). La sorpresa de tapete es 1.204 nats; movemos su puntuación y vemos cómo baja ese número.
