# Episodio 11 en una página: Dónde se atora el descenso de gradiente

[Página del episodio](README.md) · [Video (en inglés)](https://youtu.be/eEh0VeqEbX4) · [Hoja de ejercicios](worksheet.md)

## La gran idea

El descenso de gradiente se detiene donde la pendiente es cero, y ese no siempre es el fondo. Un punto silla, un tramo plano y un valle poco profundo pueden parecer terminados sin estarlo.

## Las reglas

- Un paso es η × pendiente: pendiente diminuta, paso diminuto.
- En el punto silla z₁² − z₂², un paso multiplica z₁ por 1 − 2η y z₂ por 1 + 2η. El segundo es mayor que 1 para cualquier η mayor que cero.
- Una pendiente escrita como producto es cero en cuanto una pieza es cero.

## El ejemplo resuelto

El punto silla z₁² − z₂² con η = 0.25, desde (1, 0.001). ¿En cuántos pasos pasa z₂ de 1?

1. Factores: z₁ × (1 − 2η) = **½**; z₂ × (1 + 2η) = **1.5**.
2. Seis pasos: z₂ × 1.5⁶ ≈ 11, digamos 10. Un cero cada 6 pasos.
3. De 0.001 a 1 son tres ceros: 3 × 6 = **18 pasos**. (Exacto: 0.001 × 1.5<sup>17</sup> ≈ 0.985 es menor que 1; el paso 18 da ≈ 1.48.)
4. Mientras, la pérdida parece terminada. Justo sobre la cresta (z₂ = 0), nunca se va.

**Números del episodio 11.** Del paso 4 al 11 la pérdida está a menos de 0.01 de cero, pero en el paso 18 es más o menos −2.2. Un tramo plano con pendiente 0.001 y η = 0.1 toma 10,000 pasos para recorrer 1; con η a la mitad, 20,000. Dos valles: 3z⁴ + 4z³ − 12z² + 32 tiene pendiente 12z (z − 1)(z + 2), cero en −2, 0 y 1, con alturas 0, 32 y 27. Desde z = 0.5 la caminata se asienta en z = 1 (pérdida 27); desde z = −0.5, en z = −2 (pérdida 0).

## El error que debes evitar

Leer una curva de pérdida plana como terminada. Revisa si las perillas todavía se mueven.

## Términos clave

Punto silla · cresta · tramo plano · mínimo global y local. Definiciones: [glosario (en inglés)](../../docs/glossary.md#episode-11).

## A dónde ir después

[Episodio 12: El momentum, a mano](../Episodio%2012%20-%20El%20momentum%2C%20a%20mano/). Una línea más en la regla le da memoria a la caminata.
