# Episodio 6 · El gradiente y el paso, a mano

[![Ver en YouTube](https://img.shields.io/badge/ver-YouTube%20en%20espa%C3%B1ol-red?logo=youtube&logoColor=white)](https://youtu.be/SQzDj2jtptc) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook%20en%20ingl%C3%A9s-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/slides.pdf) [![Informe de investigación](https://img.shields.io/badge/informe%20de%20investigaci%C3%B3n-en%20ingl%C3%A9s-blue)](../../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/research-brief.md) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20en%20espa%C3%B1ol-lightgrey)](transcripcion/Episodio%2006%20-%20transcripcion.txt)

**Video en español:** [youtu.be/SQzDj2jtptc](https://youtu.be/SQzDj2jtptc) · [Versión en inglés de este episodio](https://youtu.be/5emurxC67Mw) · [Página del episodio en inglés](../../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/)

> Esta es la versión en español (México) de la página del episodio. El video y la transcripción están en español. El notebook, las diapositivas y el informe de investigación están en inglés; los números son los mismos. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 13:31 · **Parte I:** Fundamentos · **Matemáticas:** ∂f/∂z₁, ∇f, ∇f · a = ‖∇f‖ cos φ y z − η∇f · **Código:** NumPy y matplotlib, corre en cualquier lado

Estás en un valle con forma de tazón, a una altura de 3. Das un paso, directo cuesta abajo, y caes a una altura de 19. La misma dirección, solo un paso más grande. El episodio 5 encontró una pendiente, −0.70 para la puntuación de tapete; un modelo real tiene millones de números. Este episodio, el segundo de dos sobre cálculo para el aprendizaje, junta todas sus pendientes en una sola flecha, el gradiente, da un paso en contra de ella y encuentra exactamente cuándo ese paso sale contraproducente. Cada paso se resuelve a mano: el gradiente del softmax de cuatro palabras, un gradiente y tres direcciones sobre un tazón, dos pasos, uno que baja a 1.36 y otro que sube a 19, y la curva 3 − 20η + 36η² deducida línea por línea. Y luego el mito: la bajada más empinada no le atina al fondo por 18.4°.

> **Equivalencias con el notebook.** El notebook está en inglés y usa las palabras de juguete originales: *mat* = tapete, *floor* = piso, *sofa* = sofá, *other* = otro. Los números son exactamente los mismos.

## Capítulos del video

Cada tiempo te lleva a ese momento del video en español.

- [0:00 Intro, y luego: un paso cuesta abajo, ¿y caes más arriba?](https://youtu.be/SQzDj2jtptc?t=0)
- [0:34 De una pendiente a millones](https://youtu.be/SQzDj2jtptc?t=34)
- [1:07 Tres partes](https://youtu.be/SQzDj2jtptc?t=67)
- [1:39 Derivadas parciales y el gradiente](https://youtu.be/SQzDj2jtptc?t=99)
- [2:00 Tu primer gradiente de verdad: las puntuaciones del softmax](https://youtu.be/SQzDj2jtptc?t=120)
- [2:40 Un tazón estirado](https://youtu.be/SQzDj2jtptc?t=160)
- [3:07 A mano: el gradiente en (1, 1)](https://youtu.be/SQzDj2jtptc?t=187)
- [3:43 A mano: pendientes en tres direcciones](https://youtu.be/SQzDj2jtptc?t=223)
- [4:29 Por qué el gradiente apunta cuesta arriba](https://youtu.be/SQzDj2jtptc?t=269)
- [5:14 El paso de gradiente](https://youtu.be/SQzDj2jtptc?t=314)
- [5:34 A mano: un paso pequeño (η = 0.1)](https://youtu.be/SQzDj2jtptc?t=334)
- [6:09 A mano: un paso ambicioso (η = 1)](https://youtu.be/SQzDj2jtptc?t=369)
- [6:34 La curvatura pone el límite](https://youtu.be/SQzDj2jtptc?t=394)
- [7:21 Cómo deducir 3 − 20η + 36η²](https://youtu.be/SQzDj2jtptc?t=441)
- [8:15 A mano: el límite 0.556 y el mejor paso 0.278](https://youtu.be/SQzDj2jtptc?t=495)
- [9:01 La excursionista en la neblina](https://youtu.be/SQzDj2jtptc?t=541)
- [9:32 Mito: ¿el gradiente apunta hacia el fondo?](https://youtu.be/SQzDj2jtptc?t=572)
- [10:21 Por qué no le atina: curvas de nivel estiradas](https://youtu.be/SQzDj2jtptc?t=621)
- [10:46 Resumen](https://youtu.be/SQzDj2jtptc?t=646)
- [11:22 Una pregunta](https://youtu.be/SQzDj2jtptc?t=682)
- [11:47 La respuesta](https://youtu.be/SQzDj2jtptc?t=707)
- [12:20 Inténtalo esta semana](https://youtu.be/SQzDj2jtptc?t=740)
- [12:56 Siguiente episodio: qué significa aprender](https://youtu.be/SQzDj2jtptc?t=776)

## Lo que vas a aprender

- Qué es una derivada parcial, y cómo el gradiente junta todas en un solo vector
- Tu primer gradiente de verdad, a partir del softmax: −0.70, +0.20, +0.15, +0.35, que suman cero
- Cómo calcular un gradiente a mano: ∇f = (2, 4) en (1, 1) sobre el tazón z₁² + 2z₂², con longitud √20 ≈ 4.47
- Cómo probar direcciones a mano (2, 4 y 4.47), y por qué el gradiente apunta hacia la subida más empinada
- El paso de gradiente z − η∇f: por qué un paso pequeño baja a 1.36 y uno grande sube a 19
- Cómo deducir la altura a lo largo del paso, f(η) = 3 − 20η + 36η², y leer sus límites: 0.556, 0.278, 0.222
- Por qué "el gradiente apunta hacia el fondo" es un mito

## Ideas clave

- La derivada parcial ∂f/∂z₁ mide cómo cambia f cuando solo se mueve z₁, con todo lo demás congelado. El gradiente ∇f es el vector de todas las parciales.
- Para la sorpresa de tapete con el softmax, la parcial con respecto a cada puntuación es la probabilidad de esa palabra menos su objetivo: tapete −0.70, piso +0.20, sofá +0.15, otro +0.35. Suman cero.
- La pendiente en una dirección unitaria a es ∇f · a = ‖∇f‖ cos φ, máxima en φ = 0. Así que ∇f apunta hacia la subida más empinada y −∇f hacia la bajada más empinada (para una f suave, un gradiente distinto de cero y la distancia euclidiana ordinaria).
- Un paso de gradiente z → z − η∇f baja f solo si η es lo bastante pequeña, pequeña comparada con la curvatura. Si es demasiado grande, el paso va cuesta arriba.
- A lo largo del paso desde (1, 1), la altura es 3 − 20η + 36η²: el 20 es ∇f · ∇f, el jalón cuesta abajo; el 36η² es el término de curvatura, y crece rápido.
- El gradiente es local: te dice hacia dónde es cuesta abajo desde aquí, no dónde está el fondo.

## Resuelto a mano

**El gradiente del softmax de cuatro palabras** (pendiente de la sorpresa de tapete con respecto a cada puntuación; las probabilidades del episodio 1 son ilustrativas).

| Palabra | Probabilidad | Objetivo | Pendiente |
|---|---|---|---|
| tapete | 0.30 | 1 | 0.30 − 1 = **−0.70** |
| piso | 0.20 | 0 | **+0.20** |
| sofá | 0.15 | 0 | **+0.15** |
| otro | 0.35 | 0 | **+0.35** |
| Suma | | | **0** |

**El tazón f(z₁, z₂) = z₁² + 2z₂² en (1, 1).**

| Paso | Cuenta | Resultado |
|---|---|---|
| Altura | 1² + 2 × 1² = 1 + 2 | **3** |
| Gradiente | ∂f/∂z₁ = 2z₁ = 2 · ∂f/∂z₂ = 4z₂ = 4 | **∇f = (2, 4)** |
| Qué tan empinado | √(2² + 4²) = √(4 + 16) = √20 | **≈ 4.47** |
| Dirección (1, 0) | 2 × 1 + 4 × 0 | **2** |
| Dirección (0, 1) | 2 × 0 + 4 × 1 | **4** |
| Dirección (2, 4)/√20 | (2 × 2 + 4 × 4) ÷ 4.47 = 20 ÷ 4.47 | **4.47**, más empinada que las dos |

**Dos pasos, y la curva detrás de ellos.**

| Paso | Cuenta | Resultado |
|---|---|---|
| η = 0.1 | (1, 1) − (0.2, 0.4) = (0.8, 0.6); 0.64 + 2 × 0.36 = 0.64 + 0.72 | **1.36** (baja) |
| η = 1 | (1, 1) − (2, 4) = (−1, −3); 1 + 2 × 9 = 1 + 18 | **19** (sube) |
| El punto después de η | (1 − 2η, 1 − 4η) | |
| Primer término | (1 − 2η)² = 1 − 4η + 4η² | |
| Segundo término, al doble | 2(1 − 4η)² = 2 − 16η + 32η² | |
| Suma | | **f(η) = 3 − 20η + 36η²** |
| Comprobación | η = 0.1: 3 − 2 + 0.36 · η = 1: 3 − 20 + 36 | **1.36** · **19** |
| De regreso a 3 | 36η² = 20η, así que η = 20/36 | **0.556** |
| Mejor paso | a la mitad: 20/72; 3 − 5.56 + 2.78 | η ≈ **0.278** → f ≈ **0.222** |
| El mito | −∇f = (−2, −4) contra (−1, −1): 6 ÷ (√20 × √2) = 6 ÷ 6.325 = 0.949 | ángulo ≈ **18.4°** |

## Términos clave

| Término | Significado |
|---|---|
| Derivada parcial, ∂f/∂z₁ | Cómo cambia f cuando solo se mueve z₁, con todo lo demás congelado |
| Gradiente, ∇f | El vector de todas las derivadas parciales; apunta hacia la subida más empinada |
| Derivada direccional, D_a f | La pendiente en una dirección unitaria a: ∇f · a = ‖∇f‖ cos φ |
| Curva de nivel | Una curva donde f tiene un solo valor; en este tazón, elipses alrededor de (0, 0) |
| Paso de gradiente | z → z − η∇f |
| Tamaño del paso, η | Cuánto se mueve cada paso en contra del gradiente; el episodio 9 lo llama tasa de aprendizaje |
| Curvatura | Qué tan rápido cambia la propia pendiente; en f(η) = 3 − 20η + 36η² es el término 36η² el que hace que los pasos grandes vayan cuesta arriba |
| Descenso de gradiente | Dar pasos de gradiente una y otra vez |

## Corre el notebook

El [notebook complementario](../../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) (en inglés) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de trabajo, grafica el tazón y las curvas, y comprueba cada valor con un `assert`. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | El gradiente del softmax de cuatro palabras, comprobado moviendo cada puntuación; la altura, el gradiente y la longitud del tazón | −0.70, +0.20, +0.15, +0.35 · 3 · (2, 4) · √20 ≈ 4.47 |
| 2 | Tres direcciones a mano, cada una medida; la más empinada entre 3,600 direcciones unitarias | 2 · 4 · 4.47 |
| 3 | `gradient_step_by_hand` para η = 0.1 y η = 1; la curva 3 − 20η + 36η² desarrollada línea por línea y comprobada contra el tazón; los límites; f(η) con la zona de bajada (gráfica) | 1.36 · 19 · 0.556 · 0.278 → 0.222 |
| 4 | El ángulo del mito; las curvas de nivel del tazón con ∇f, −∇f, el camino al fondo y los dos puntos de llegada (gráfica); la pregunta de comprobación | 18.4° · (4, 4) · 5.66 |
| 5 | Pruébalo tú: η = 0.5 y 0.6, un ciclo de descenso de gradiente con tu propia η (gráfica) y la pendiente a lo largo de (1, 1)/√2 | 2 · 3.96 · 4.24 · tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 06 - The Gradient and the Step/notebook.ipynb"
# PASS  Episode 06 - The Gradient and the Step/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. Desde (1, 1), prueba η = 0.5 y η = 0.6 con la fórmula 3 − 20η + 36η², y fíjate de qué lado de 3 cae cada una.
2. En el notebook, corre el descenso de gradiente con tu propio tamaño del paso y mira cómo se asienta, o cómo se dispara.
3. Encuentra a mano la pendiente en la dirección (1, 1)/√2. Pon tu respuesta en `my_slope` del notebook para comprobarla.

## Pon a prueba lo aprendido

1. La sorpresa de tapete con el softmax tiene pendientes −0.70, +0.20, +0.15 y +0.35 con respecto a las cuatro puntuaciones. ¿A cuánto suman, y por qué no puedes subir una sola probabilidad por sí sola?
2. En el tazón f = z₁² + 2z₂², ¿cuáles son la altura, el gradiente y la longitud del gradiente en (1, 1)?
3. En (1, 1), ¿cuál es la pendiente en las direcciones (1, 0), (0, 1) y (2, 4)/√20? ¿Por qué la última es la más empinada?
4. Desde (1, 1), un paso con η = 1 cae en (−1, −3). ¿Queda f más alta o más baja que donde empezó, y por qué?
5. El mismo tazón, en (2, 1). ¿Cuál es el gradiente, qué dirección unitaria baja f más rápido, y más o menos cuánto baja f por cada unidad de distancia en esa dirección?
6. Verdadero o falso: el gradiente negativo apunta hacia el fondo del tazón.

<details><summary>Respuestas</summary>

1. Cero. Con el softmax las probabilidades siempre suman 1, así que si tapete sube, las demás tienen que bajar. La perilla es la puntuación: subir la puntuación de tapete baja su sorpresa, mientras que subir la de cualquier otra palabra la sube.
2. Altura 1 + 2 = 3. Gradiente (2 × 1, 4 × 1) = (2, 4). Longitud √(4 + 16) = √20 ≈ 4.47.
3. 2, 4 y 20 ÷ 4.47 = 4.47. La pendiente en una dirección unitaria es ∇f · a = ‖∇f‖ cos φ, máxima cuando el ángulo φ con el gradiente es cero.
4. Más alta: 1 + 2 × 9 = 19, desde 3. A lo largo de esa línea f(η) = 3 − 20η + 36η², que queda por debajo de la altura inicial de 3 solo para 0 < η < 0.556. En η = 1 gana el término de curvatura.
5. ∇f = (4, 4). La bajada más rápida: (−1, −1)/√2. f baja a razón de unos ‖∇f‖ = √32 = 4√2 ≈ 5.66 por unidad de distancia.
6. Falso. En (1, 1), −∇f = (−2, −4) y la dirección hacia el fondo es (−1, −1); el ángulo entre las dos es de unos 18.4°. La bajada más empinada es perpendicular a la curva de nivel, y estas curvas son elipses estiradas.

</details>

## Para seguir leyendo

- El [informe de investigación](../../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/research-brief.md) (en inglés) de este episodio, con todas las fuentes
- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), capítulo 4, §4.3 (optimización basada en gradientes) y §4.3.1 (curvatura, y por qué un paso de gradiente puede ir cuesta arriba)
- Guichard, *Calculus: Early Transcendentals*, §14.5 (derivadas direccionales y el gradiente)

---

**Anterior:** [Episodio 5, Derivadas y la regla de la cadena, a mano](https://youtu.be/_1gPsO11-Ek) · [página del episodio](../Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/)

**Siguiente:** [Episodio 7, What Learning Means, Part 1: The Loss, by Hand](https://youtu.be/ia7aFhn_20k) (por ahora solo en inglés) · [página del episodio, en inglés](../../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/). La sorpresa de tapete es un solo término; el entrenamiento promedia miles de ellos en un solo número, la pérdida.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
