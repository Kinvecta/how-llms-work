# Episodio 5 en una página: Derivadas y la regla de la cadena, a mano

[Página del episodio](README.md) · [Video](https://youtu.be/_1gPsO11-Ek) · [Hoja de ejercicios](worksheet.md)

## La gran idea

Una derivada es la pendiente de una curva en un punto, como la lectura de un velocímetro: qué tan rápido cambia la salida ahorita. Un modelo aprende sintiendo esa pendiente. La regla de la cadena del cálculo multiplica las pendientes de los pasos encadenados y da la pendiente de toda la cadena.

## Las reglas

- Cambio pequeño: f(z + Δ) ≈ f(z) + Δ · f′(z), si Δ es pequeña.
- Potencia: d/dz zⁿ = n zⁿ⁻¹, así que d/dz z² = 2z. Logaritmo: d/dz ln z = 1/z, así que la pendiente de la sorpresa −ln p es −1/p.
- Cociente: (arriba ÷ abajo)′ = (arriba′ · abajo − arriba · abajo′) ÷ abajo².
- Cadena del cálculo: d/dz f(g(z)) = f′(g(z)) · g′(z). No es la regla de la cadena de la probabilidad (episodio 4).

## El ejemplo resuelto

- z² en z = 3: los pasos 1, 0.1 y 0.01 dan pendientes 7, 6.1 y 6.01. La regla de la potencia da exactamente 6.
- Sorpresa de tapete en p = 0.30: 1.204 nats, con pendiente −1 ÷ 0.30 = −3.33.
- En el softmax, con el peso R = 0.70 de las otras palabras fijo: eslabón externo −3.33, interno p(1 − p) = 0.30 × 0.70 = 0.21.
- Multiplica: −3.33 × 0.21 = −0.70, que es −(1 − p).
- Sube la puntuación de tapete 0.1: bajada predicha 0.070, real 0.069. Sube 1.0: predicha 0.70, real 0.584.

## El error que debes evitar

Tratar una pendiente como una promesa para un paso grande. Es una guía local: predice casi exacto un empujoncito, y mal un paso grande, porque la curva se aparta de la recta.

## Términos clave

Derivada · secante · potencia · cociente · cadena · sorpresa. Definiciones: [glosario, episodio 5](../glosario.md#episodio-5).

## A dónde ir después

[Episodio 6: El gradiente y el paso, a mano](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/). Las pendientes de muchos números se vuelven una flecha, el gradiente, y damos un paso cuesta abajo.
