# Episodio 7 en una página: La pérdida, a mano

[Página del episodio](README.md) · [Video (en inglés)](https://youtu.be/ia7aFhn_20k) · [Hoja de ejercicios](worksheet.md)

## La gran idea

Aprender es mover las perillas de un modelo, θ, para que un solo número sea chico: la pérdida. Es la media de un castigo por ejemplo: un error al cuadrado para un número, una sorpresa para una palabra.

## Las reglas

- Números: MSE = (1/N) Σ (yᵢ − ŷᵢ)², con la predicción ŷ = Wu + β.
- Palabras: entropía cruzada H(q, p) = −Σ q ln p. El objetivo q es one-hot, así que sobrevive un solo término: −ln p de la palabra observada, su sorpresa.
- La pérdida para palabras es la sorpresa media, en nats. Perplejidad = e<sup>pérdida</sup>.

## El ejemplo resuelto

Después de "El gato se sentó en el", el modelo le da 0.30 a "tapete" y 0.60 a la siguiente palabra observada. La pérdida es la sorpresa media.

1. La sorpresa de tapete: −ln 0.30 = ln 10 − ln 3 ≈ 2.303 − 1.099 = **1.204 nats**.
2. La de la segunda palabra: −ln 0.60 ≈ **0.511 nats**.
3. La pérdida es la media: (1.204 + 0.511) ÷ 2 ≈ **0.857 nats**.
4. La perplejidad es e<sup>0.857</sup> ≈ **2.36**.

**Números del episodio.** Puntos (1, 2), (2, 4), (3, 5): la recta A (W = 2, β = 0) tiene errores 0, 0, −1, así que MSE = 1/3; la recta B (W = 1.5, β = 2/3) falla por −1/6, 1/3 y −1/6, así que MSE = 1/18, seis veces menos (la recta de mínimos cuadrados).

## El error que debes evitar

Leer la pérdida como un conteo de respuestas equivocadas. Un modelo cuya primera opción es la palabra observada, con 0.45, acierta, y aun así paga −ln 0.45 = 0.799 nats.

## Términos clave

Pérdida, L(θ) · entrenamiento e inferencia · error cuadrático medio (MSE) · objetivo one-hot. Definiciones: [glosario, episodio 7 (en inglés)](../../docs/glossary.md#episode-7).

## A dónde ir después

[Episodio 8: Máxima verosimilitud (en inglés)](../../Episode%2008%20-%20Maximum%20Likelihood/). ¿Por qué estas dos pérdidas? Las dos salen de una misma idea.
