# Episodio 12 en una página: El momentum, a mano

[Página del episodio](README.md) · [Video (en inglés)](https://youtu.be/NdmZ15SWEsU) · [Hoja de ejercicios](worksheet.md)

## La gran idea

El descenso de gradiente simple es un caminante: siente la pendiente, da un paso y se olvida. El momentum, o impulso, lo vuelve una pelota que conserva una parte γ de su último paso: acelera con empujón constante y calma uno que cambia de signo.

## Las reglas

- Empujón = η × pendiente: el paso del caminante.
- Pelota: **v ← γ·v + η × pendiente**, luego **z ← z − v**, con v = 0 al inicio. Con γ = 0 es el caminante.
- Con empujón constante, v se estabiliza en la velocidad máxima: empujón ÷ (1 − γ).

## El ejemplo resuelto

Pendiente 0.001, η = 0.1, γ = 0.9, en diezmilésimas.

1. Empujón: 0.1 × 0.001 = 0.0001 = **1**.
2. Paso 1: 0.9 × 0 + 1 = **1**. Paso 2: 0.9 × 1 + 1 = **1.9**. Paso 3: 0.9 × 1.9 + 1 = **2.71**.
3. Se estabiliza en empujón ÷ (1 − γ) = 1 ÷ 0.1 = **10**: diez veces el paso.
4. Distancia 1: unos 1,000 pasos, no 10,000 (1,009).

**Números del episodio.** Valle z², η = 0.25, γ = 0.5, desde z = 1: z va 1/2, 0, −1/4, así que la pelota pasa del fondo; a menos de 0.01, el caminante tarda 7 pasos y la pelota 13. Tazón z₁² + 50z₂², η = 0.02, γ = 0.5: la pelota, 51 pasos; el mejor caso del caminante, 116. Punto silla z₁² − z₂², η = 0.25, γ = 0.9, desde (1, 0.001): z₂ pasa de 1 en el paso 11, contra 18 del caminante.

## El error que debes evitar

Subir γ porque más suena a más rápido. En el valle z², γ = 0.9 da z = 0.5, −0.2, −0.73, −0.84: cuatro pasos después está casi tan lejos, del otro lado. La γ correcta depende del terreno.

## Términos clave

El caminante y la pelota · el empujón · velocidad (v) · γ (gamma) · velocidad máxima. Definiciones: [glosario, episodio 12 (en inglés)](../../docs/glossary.md#episode-12).

## A dónde ir después

[Episodio 13: Generalización](../Episodio%2013%20-%20Generalizaci%C3%B3n/): una pérdida de entrenamiento baja, por sí sola, prueba muy poco. [Míralo (video en inglés)](https://youtu.be/PQ_nZeg30SM).
