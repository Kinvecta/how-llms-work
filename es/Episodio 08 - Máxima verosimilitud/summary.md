# Episodio 8 en una página: Máxima verosimilitud, a mano

[Página del episodio](README.md) · [Video (en inglés)](https://youtu.be/u1bSbpKfF6g) · [Hoja de ejercicios](worksheet.md)

## La gran idea

La verosimilitud es la probabilidad que el modelo le da a los datos reales. Hazla lo más grande posible y, con cuatro movimientos, obtienes las pérdidas del episodio 7: entropía cruzada para palabras, error cuadrático para números.

## Las reglas

- Verosimilitud: Lik(θ) = producto de p(cada palabra | las anteriores).
- Cuatro movimientos: saca el logaritmo (el producto se vuelve suma); el ganador no cambia; divide entre N; cambia el signo. Resultado: −(1/N) ln Lik(θ), la pérdida L(θ), la sorpresa media.
- Números: si y = ŷ + ruido gaussiano con dispersión τ fija, −ln p(y) = ½ ln(2πτ²) + (y − ŷ)² ÷ (2τ²): una constante más el error al cuadrado.

## El ejemplo resuelto

Dos palabras reciben las probabilidades 0.30 y 0.60. Halla la pérdida por los dos caminos.

1. **Camino 1, la verosimilitud.** El producto es 0.30 × 0.60 = **0.18**. Luego −ln 0.18 = **1.715**, y al dividir entre N = 2 sale **0.857**.
2. **Camino 2, la pérdida.** Las sorpresas son 1.204 y 0.511. Su media es **0.857**.
3. Los caminos se encuentran. Los movimientos cambian el número, no cuál θ es la mejor.

**Números del episodio.** Un segundo modelo da 0.40 y 0.50: verosimilitud 0.20 (más que 0.18), pérdida 0.805 (menos que 0.857). Con τ = 1, la constante es ½ ln 2π ≈ 0.919 y un error de 1 paga 0.919 + 0.5 = 1.419. Tres puntos del episodio 7: recta A 3.257, B 2.840; gana la de mínimos cuadrados.

## El error que debes evitar

Creer que una pérdida de entrenamiento baja prueba que el modelo es bueno. Solo dice que se ajusta a lo que ya vio. El texto nuevo es otra pregunta (episodio 13).

## Términos clave

Verosimilitud · máxima verosimilitud · log-verosimilitud negativa · dispersión (τ). Definiciones: [glosario, episodio 8 (en inglés)](../../docs/glossary.md#episode-8).

## A dónde ir después

[Episodio 9: Descenso de gradiente, 1 de 2](../Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/). Miles de pasos: la tasa de aprendizaje.
