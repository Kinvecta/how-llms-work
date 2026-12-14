# Episodio 13 en una página: Generalización

[Página del episodio](README.md) · [Video (en inglés)](https://youtu.be/PQ_nZeg30SM) · [Hoja de ejercicios](worksheet.md)

## La gran idea

Una pérdida de entrenamiento baja, por sí sola, prueba muy poco: se mide con datos que el modelo ya vio. Generalizar es rendir bien con datos nuevos.

## Las reglas

- **Pérdida reservada:** la misma pérdida, con ejemplos apartados. Ningún paso los usa.
- **Tres conjuntos:** el de entrenamiento gira las perillas (la tarea), el de validación decide (el examen de práctica), el de prueba se lee una vez, al final (el examen final).
- **Parada temprana:** quédate con las perillas de menor pérdida de validación.
- **Un cargo sobre las perillas grandes:** suma λz² a la pérdida. Con (z − 2)² de los datos, el fondo cae en 2 ÷ (1 + λ). La validación elige λ.

## El ejemplo resuelto

Los datos solos le dan a una perilla la pérdida (z − 2)², con su fondo en 2. Suma el cargo λz² con λ = 1.

1. La pendiente de los datos es 2(z − 2) = 2z − 4. La pendiente del cargo es 2λz = 2z.
2. Suma las pendientes e iguala a cero: 4z − 4 = 0, así que z = **1**. El fondo se movió de 2 a 1.
3. Con cualquier λ: 2z − 4 + 2λz = 0 da z = 2 ÷ (1 + λ). Con λ = 9 es **0.2**: el cargo ahoga a los datos y hay subajuste.

**Números del episodio.** Diez pasos con una oración de "tapete": pérdida de entrenamiento 1.204 → 0.016, pero con veinte oraciones nuevas la pérdida sube de 1.335 a 3.624. Los tres puntos del episodio 7: la curva toca los tres (pérdida de entrenamiento 0; la de la recta B, 1/18); en el punto nuevo, (4, 8), la recta B falla por 4/3 y la curva por 3. Corrida nueva: el entrenamiento baja en cada paso, pero la de validación es la más baja en el paso 3 (1.336): quédate con el paso 3.

## El error que debes evitar

Decidir algo con el conjunto de prueba: una puntuación usada para elegir favorece al ganador. Y creer que una pérdida de entrenamiento de cero es un modelo perfecto.

## Términos clave

Generalización · hiperparámetro · subajuste y sobreajuste · decaimiento de pesos. Definiciones: [glosario, episodio 13 (en inglés)](../../docs/glossary.md#episode-13).

## A dónde ir después

Episodio 14, Convertir texto en ejemplos de entrenamiento (en inglés). El [notebook para adelantarte](../../notebooks/Episode%2014%20-%20Training%20Examples.ipynb) (en inglés) ya está listo.
