# Episodio 9 en una página: Descenso de gradiente, 1 de 2: la tasa de aprendizaje, a mano

[Página del episodio](README.md) · [Video (en inglés)](https://youtu.be/9H0EDfR4wFo) · [Hoja de ejercicios](worksheet.md)

## La gran idea

El descenso de gradiente repite un paso miles de veces. Que la caminata se deslice, llegue, rebote o se dispare depende de un número: la tasa de aprendizaje η. Muy chica es lenta; muy grande te lanza lejos.

## Las reglas

- La actualización: θ ← θ − η ∇L(θ). El signo menos nos hace ir cuesta abajo; η dice qué tan lejos ir.
- En el valle f(z) = κz², la pendiente es 2κz, así que un paso multiplica z por el factor **1 − 2ηκ**.
- La caminata converge exactamente cuando 0 < η < 1/κ, y llega al fondo en un paso con η = 1/(2κ).

## El ejemplo resuelto

El valle f(z) = z² tiene κ = 1. Empieza en z = 1 con η = 0.1.

1. El factor es 1 − 2ηκ = 1 − 0.2 = **0.8**.
2. Paso 1: 1 × 0.8 = **0.8**. Paso 2: 0.8 × 0.8 = **0.64**. Paso 3: 0.64 × 0.8 = **0.512**.
3. La regla: 0 < η < 1/κ = 1, y 0.1 está dentro, así que se desliza hacia el fondo, despacio.

**Números del episodio.** Con κ = 1 y desde 1: η = 0.1 da el factor 0.8 (se desliza); 0.5 da 0 (un paso); 0.75 da −0.5 (salta y se achica); 1 da −1 (rebota); 1.25 da −1.5 (se dispara). Pasos hasta 0.01: 228 con η = 0.01, 7 con 0.25, 1 con 0.5. En el tazón z₁² + 2z₂² los factores son 1 − 2η y 1 − 4η; la dirección más empinada pone el límite, 0.5, y el mejor paso para repetir es η = 1/3.

## El error que debes evitar

Juzgar una tasa de aprendizaje por un solo paso. Un paso puede bajar mientras los siguientes diez suben: en el tazón, η = 0.52 lleva la altura de 3 a 2.334 y luego sube a 2.721.

## Términos clave

Tasa de aprendizaje (η) · el factor, 1 − 2ηκ · converger y divergir · tazón alargado. Definiciones: [glosario, episodio 9 (en inglés)](../../docs/glossary.md#episode-9).

## A dónde ir después

[Episodio 10: Descenso de gradiente, 2 de 2: la media contra la suma, y los minilotes](../Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/). Por qué la misma η es tranquila con un promedio y explota con una suma.
