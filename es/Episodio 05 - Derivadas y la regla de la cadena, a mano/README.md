# Episodio 5 · Derivadas y la regla de la cadena, a mano

[![Ver en YouTube](https://img.shields.io/badge/ver-YouTube%20en%20espa%C3%B1ol-red?logo=youtube&logoColor=white)](https://youtu.be/_1gPsO11-Ek) [![Abrir en Colab](https://img.shields.io/badge/abrir-Colab%20notebook%20en%20ingl%C3%A9s-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) [![Abrir en Kaggle](https://img.shields.io/badge/abrir-Kaggle%20en%20ingl%C3%A9s-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) [![Descargar notebook](https://img.shields.io/badge/descargar-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) [![Diapositivas](https://img.shields.io/badge/diapositivas-PDF%20en%20ingl%C3%A9s-8A2BE2)](../../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/slides.pdf) [![Informe de investigación](https://img.shields.io/badge/informe%20de%20investigaci%C3%B3n-en%20ingl%C3%A9s-blue)](../../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/research-brief.md) [![Transcripción](https://img.shields.io/badge/leer-transcripci%C3%B3n%20en%20espa%C3%B1ol-lightgrey)](transcripcion/Episodio%2005%20-%20transcripcion.txt)

**Video en español:** [youtu.be/_1gPsO11-Ek](https://youtu.be/_1gPsO11-Ek) · [Versión en inglés de este episodio](https://youtu.be/gYxNFd3bLk8) · [Página del episodio en inglés](../../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/)

> Esta es la versión en español (México) de la página del episodio. El video y la transcripción están en español. El notebook, las diapositivas y el informe de investigación están en inglés; los números son los mismos. Para no perderte lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

**Duración:** 14:43 · **Parte I:** Fundamentos · **Matemáticas:** f′(z), la regla de la potencia, la regla del cociente y la regla de la cadena del cálculo · **Código:** NumPy y matplotlib, corre en cualquier lado

Una excursionista está en la ladera de una montaña, en una neblina espesa. No tiene mapa ni vista del valle, solo la inclinación del suelo bajo sus botas. Esa sola sensación, la inclinación, es como aprende un modelo de lenguaje, y tiene nombre: la derivada. El episodio 4 dejó la sorpresa de tapete en 1.204 nats; este episodio, el primero de dos sobre cálculo para el aprendizaje, encuentra hacia dónde empujar al modelo para que esa sorpresa baje, y cuánto. Cada paso se resuelve a mano: una pendiente por el camino lento, la regla de la potencia demostrada en lugar de memorizada, la regla del cociente escrita completa, y la regla de la cadena del cálculo llevada de punta a punta a través de un softmax real, hasta una pendiente de −0.70.

> **Equivalencias con el notebook.** El notebook está en inglés y usa las palabras de juguete originales: *mat* = tapete, *floor* = piso, *sofa* = sofá, *other* = otro. Los números son exactamente los mismos.

## Antes de ver el video

> **Necesitas:** el [episodio 4](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) (softmax y sorpresa, −ln p) y álgebra de la escuela: desarrollar (z + h)². ¿Tienes dudas? Haz la prueba de diez minutos de [Empieza donde estás](../../docs/start-where-you-are.md) (en inglés).

## Capítulos del video

Cada tiempo te lleva a ese momento del video en español. Los capítulos con un enlace **Pruébalo** corresponden a una misión del [playground interactivo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html) (en inglés); el enlace abre esa misión.

- [0:00 Intro, y luego: una excursionista en la neblina](https://youtu.be/_1gPsO11-Ek?t=0)
- [0:39 La inclinación tiene nombre: la derivada](https://youtu.be/_1gPsO11-Ek?t=39)
- [1:15 Dos partes](https://youtu.be/_1gPsO11-Ek?t=75)
- [1:48 Un velocímetro: razón de cambio ahorita](https://youtu.be/_1gPsO11-Ek?t=108)
- [2:22 Una derivada es una pendiente](https://youtu.be/_1gPsO11-Ek?t=142) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=2)
- [2:50 A mano: una pendiente por el camino lento](https://youtu.be/_1gPsO11-Ek?t=170) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=1)
- [3:41 Demostración en 3 líneas: por qué z² tiene pendiente 2z](https://youtu.be/_1gPsO11-Ek?t=221) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=4)
- [4:35 La regla de la potencia y la regla del logaritmo](https://youtu.be/_1gPsO11-Ek?t=275)
- [4:56 La pendiente de la sorpresa, −ln p](https://youtu.be/_1gPsO11-Ek?t=296) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#surprisal&m=1)
- [5:20 Predice y luego mide](https://youtu.be/_1gPsO11-Ek?t=320) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#surprisal&m=2)
- [5:51 La regla de la cadena del cálculo](https://youtu.be/_1gPsO11-Ek?t=351) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#graph&m=3)
- [6:34 A mano: una cadena chiquita](https://youtu.be/_1gPsO11-Ek?t=394) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=3)
- [7:11 La cadena real: puntuación → probabilidad → sorpresa](https://youtu.be/_1gPsO11-Ek?t=431)
- [7:58 Laboratorio de matemáticas: los eslabones externo e interno](https://youtu.be/_1gPsO11-Ek?t=478) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=1)
- [8:30 De dónde sale p(1 − p): la regla del cociente](https://youtu.be/_1gPsO11-Ek?t=510)
- [9:13 Sustituye, cancela, da 0.21](https://youtu.be/_1gPsO11-Ek?t=553)
- [10:00 Es simplemente p(1 − p)](https://youtu.be/_1gPsO11-Ek?t=600)
- [10:37 Multiplica los eslabones: −0.70](https://youtu.be/_1gPsO11-Ek?t=637) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=2)
- [11:16 Prueba la predicción, en pequeño y en grande](https://youtu.be/_1gPsO11-Ek?t=676) · [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=5)
- [12:02 Resumen](https://youtu.be/_1gPsO11-Ek?t=722)
- [12:35 Una pregunta](https://youtu.be/_1gPsO11-Ek?t=755)
- [12:58 La respuesta](https://youtu.be/_1gPsO11-Ek?t=778)
- [13:27 Inténtalo esta semana](https://youtu.be/_1gPsO11-Ek?t=807)
- [14:07 Siguiente: episodio 6, el gradiente y el paso, a mano](https://youtu.be/_1gPsO11-Ek?t=847)

## Lo que vas a aprender

- Qué es una derivada: una razón de cambio en un punto, como un velocímetro, y la regla del cambio pequeño f(z + Δ) ≈ f(z) + Δ · f′(z)
- Cómo encontrar una pendiente por el camino lento (7, 6.1, 6.01 para z² en 3) y por qué la regla de la potencia da exactamente 6
- Cómo demostrar la regla de la potencia en tres líneas, y por qué el "pedacito extra" de cada pendiente secante es el tamaño del paso
- Por qué la pendiente de la sorpresa, −ln p, es −1/p, y qué tan bien predice un empujoncito pequeño (1.137 contra el valor real de 1.139)
- La regla de la cadena del cálculo, d/dz f(g(z)) = f′(g(z)) · g′(z), y por qué no es la regla de la cadena de la probabilidad del episodio 4
- La regla del cociente, y cómo convierte la pendiente de una probabilidad del softmax en p(1 − p)
- Cómo corre la regla de la cadena a través del softmax: puntuación → probabilidad → sorpresa, con pendiente −(1 − p) = −0.70
- Por qué una pendiente es una guía local, no una promesa para pasos grandes

## Ideas clave

- La derivada f′(z) es la pendiente de f en z: qué tan rápido cambia la salida, por cada unidad de entrada, justo en un punto. Para un empujoncito Δ, f(z + Δ) ≈ f(z) + Δ · f′(z).
- La pendiente secante de z² con paso Δ es exactamente 2z + Δ. Deja que el paso se encoja y lo que queda es 2z: la regla de la potencia, demostrada.
- Las reglas ahorran el trabajo lento: d/dz z² = 2z y d/dz ln z = 1/z. Así que la sorpresa S(p) = −ln p tiene pendiente −1/p.
- La regla de la cadena del cálculo multiplica los efectos a lo largo de una cadena: mueves z, g cambia g′ veces el empujoncito, y f cambia f′ veces ese cambio.
- A través del softmax, con el peso R de las otras palabras fijo, la regla del cociente le da a la probabilidad de tapete una pendiente de R · eᶻ ÷ (eᶻ + R)², que es p(1 − p). Entonces la sorpresa de tapete tiene pendiente (−1/p) · p(1 − p) = −(1 − p).
- La pendiente es local: predice casi exacto un empujoncito pequeño, y predice mal un paso grande, porque la curva se aparta de la línea recta.

## Resuelto a mano

**Una pendiente por el camino lento: f(z) = z² en z = 3** (f(3) = 9).

| Paso | Valor nuevo | Cambio | Pendiente | = 2z + paso |
|---|---|---|---|---|
| 1 | f(4) = 16 | 16 − 9 = 7 | 7 ÷ 1 = **7** | 6 + 1 |
| 0.1 | 3.1² = 9.61 | 0.61 | 0.61 ÷ 0.1 = **6.1** | 6 + 0.1 |
| 0.01 | 3.01² = 9.0601 | 0.0601 | 0.0601 ÷ 0.01 = **6.01** | 6 + 0.01 |
| Regla de la potencia | d/dz z² = 2z | | 2 × 3 = **6** | paso → 0 |

**La regla de la potencia, demostrada.** (z + Δ)² = z² + 2zΔ + Δ². Réstale z²: el cambio es 2zΔ + Δ². Divide entre Δ: **2z + Δ**. Cuando Δ → 0, la pendiente es 2z; en z = 3, 6.

La pendiente de la sorpresa en p = 0.30 es −1 ÷ 0.30 = −3.33. Mueve p a 0.32: la predicción 1.204 − 0.02 × 3.33 ≈ 1.137; el valor real, −ln 0.32 = 1.139. Una diferencia de 0.002.

**La regla de la cadena del cálculo.** Primero un ejemplo chiquito: g(z) = 3z, f(u) = u², en z = 1, así que g = 3, g′ = 3, f′(3) = 6, y 6 × 3 = **18**. Por el camino largo: f(g(z)) = 9z², derivada 18z, en 1: 18.

**Laboratorio de matemáticas: a través del softmax.** z es la puntuación de tapete; R = 0.20 + 0.15 + 0.35 = 0.70 se mantiene fija; g(z) = eᶻ ÷ (eᶻ + R) y f(p) = −ln p. Empieza en z = ln 0.30, así que g = 0.30 (las cuatro probabilidades son el modelo A, la distribución de juguete del episodio 4, no los números medidos de GPT-2 del episodio 1).

| Eslabón | Cuenta | Resultado |
|---|---|---|
| Externo: f′(p) = −1/p | −1 ÷ 0.30 | **−3.33** |
| Interno, regla del cociente | (arriba′ · abajo − arriba · abajo′) ÷ abajo², arriba = eᶻ, abajo = eᶻ + R, las dos pendientes son eᶻ | [eᶻ(eᶻ + R) − eᶻ · eᶻ] ÷ (eᶻ + R)² |
| Cancela eᶻ · eᶻ | R · eᶻ ÷ (eᶻ + R)² | g′(z) |
| Números | eᶻ = 0.30, abajo = 0.30 + 0.70 = 1; 0.70 × 0.30 ÷ 1² | **0.21** |
| Reescribe | eᶻ ÷ abajo = p, R ÷ abajo = 1 − p, así que p(1 − p) = 0.30 × 0.70 | **0.21** |
| Multiplica | (−1 ÷ 0.30) × 0.21 = −(0.21 ÷ 0.30) | **−0.70** |
| Atajo | (1/p) · p(1 − p) = 1 − p, así que −(1 − p) | **−0.70** |
| Sube z en 0.1 | bajada predicha 0.1 × 0.70 = 0.070; p 0.300 → 0.321, S 1.204 → 1.135 | bajada real **0.069** |
| Sube z en 1.0 | bajada predicha 0.70; p → 0.538, S → 0.620 | bajada real **0.584** |

## Términos clave

| Término | Significado |
|---|---|
| Derivada, f′(z) | La pendiente de f en z: qué tan rápido cambia la salida, por cada unidad de entrada, en un punto |
| Regla del cambio pequeño | f(z + Δ) ≈ f(z) + Δ · f′(z), buena para una Δ pequeña |
| Pendiente secante | (f(z + Δ) − f(z)) ÷ Δ: la pendiente medida con un paso finito; se acerca a f′(z) cuando Δ se encoge |
| Regla de la potencia | d/dz zⁿ = n zⁿ⁻¹; para z², 2z |
| Regla del cociente | (arriba ÷ abajo)′ = (arriba′ · abajo − arriba · abajo′) ÷ abajo² |
| Regla de la cadena del cálculo | d/dz f(g(z)) = f′(g(z)) · g′(z): multiplica los efectos a lo largo de una cadena. No es la regla de la cadena de la probabilidad |
| Pendiente de la sorpresa | d/dp (−ln p) = −1/p |
| Pendiente del softmax, p(1 − p) | La pendiente de una probabilidad del softmax con respecto a su propia puntuación |

## Corre el notebook

El [notebook complementario](../../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) (en inglés) resuelve cada cálculo como lo hace el video, imprime cada línea de la hoja de trabajo, grafica las curvas y comprueba cada valor con un `assert`. Corre en segundos. En Colab elige *Runtime → Run all* (en español: *Entorno de ejecución → Ejecutar todo*).

| Parte | Qué muestra | Coincide con el video |
|:--:|---|---|
| 1 | La idea del velocímetro; `slope_by_hand` para z² en 3; la demostración de la regla de la potencia revisada con varios pasos; las reglas; secantes que se acercan a la tangente (gráfica) | 7, 6.1, 6.01 → 6 · 2z + Δ |
| 2 | La pendiente de la sorpresa y la comprobación de 0.30 → 0.32; −ln p con su tangente (gráfica) | −3.33 · 1.137 contra 1.139 |
| 3 | `chain_by_hand` para el ejemplo chiquito; softmax con R fija; la regla del cociente resuelta y comprobada con diferencias finitas y con p(1 − p); multiplica los eslabones | 18 · −3.33 · 0.21 · −0.70 |
| 4 | `nudge_by_hand` para +0.1 y +1.0; la sorpresa contra la puntuación con la diferencia de +1.0 (gráfica) | 0.069 · 0.584 |
| 5 | La pregunta de comprobación, a mano y medida sobre la cadena real | tus respuestas, comprobadas |
| 6 | Pruébalo tú: z³ en 2 con una pista para demostrar 3z², tu propio empujoncito, la regla del cociente en p = 0.50 | tus respuestas, comprobadas · tus números |

O córrelo en tu computadora:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 05 - Derivatives and the Chain Rule/notebook.ipynb"
# PASS  Episode 05 - Derivatives and the Chain Rule/notebook.ipynb
```

## Inténtalo

Unos 15 minutos.

1. Encuentra la pendiente de z³ en 2 por el camino lento, con pasos de 1, 0.1 y 0.01. Luego demuestra la regla como lo hizo el video con z². Pon tu respuesta en `my_answer` del notebook para comprobarla.
2. En el notebook, sube 0.1 la puntuación de tapete y confirma la bajada de unos 0.07. Luego prueba un empujón más grande y mira cómo la predicción en línea recta se va alejando del valor real.
3. Rehaz la regla del cociente con p = 0.50, todo en papel, y comprueba tu eslabón interno en `my_inner` del notebook.

## Pon a prueba lo aprendido

1. Las pendientes secantes de z² en 3 son 7, 6.1 y 6.01 para pasos de 1, 0.1 y 0.01. ¿Cuál es la derivada, y qué regla la da directamente?
2. Demuestra que la pendiente secante de z² con paso Δ es 2z + Δ. ¿Qué dice eso sobre el 7, el 6.1 y el 6.01?
3. ¿Cuál es la pendiente de la sorpresa, −ln p, en p = 0.30, qué te dice su signo, y qué tan buena es la predicción para p = 0.32?
4. Con g(z) = eᶻ ÷ (eᶻ + R), R = 0.70 y z = ln 0.30, usa la regla del cociente para encontrar g′(z). Luego compruébalo con p(1 − p).
5. La sorpresa de tapete tiene pendiente −0.70 con respecto a la puntuación de tapete. Más o menos, ¿cuánto baja la sorpresa si subes la puntuación 0.1? ¿Por qué falla la predicción para un paso de 1.0?
6. Supón que la probabilidad de tapete fuera 0.50 en lugar de 0.30. ¿Cuánto valen el eslabón externo, el eslabón interno y la pendiente de la sorpresa con respecto a la puntuación de tapete?

<details><summary>Respuestas</summary>

1. 6. La regla de la potencia: d/dz z² = 2z, y 2 × 3 = 6. Las pendientes secantes se acercan a ese valor cuando el paso se encoge.
2. (z + Δ)² = z² + 2zΔ + Δ²; réstale z² para obtener 2zΔ + Δ²; divide entre Δ para obtener 2z + Δ. En z = 3: 7 = 6 + 1, 6.1 = 6 + 0.1, 6.01 = 6 + 0.01. El pedacito extra siempre fue el tamaño del paso, y desaparece cuando el paso se encoge.
3. −1 ÷ 0.30 = −3.33. Negativa: si subes la probabilidad de tapete, su sorpresa baja, unas 3.33 veces más rápido. La predicción 1.204 − 0.02 × 3.33 ≈ 1.137 se queda a solo 0.002 del valor real, −ln 0.32 = 1.139.
4. [eᶻ(eᶻ + R) − eᶻ · eᶻ] ÷ (eᶻ + R)² = R · eᶻ ÷ (eᶻ + R)². Con eᶻ = 0.30 y un denominador de 0.30 + 0.70 = 1: 0.70 × 0.30 ÷ 1² = 0.21. Y p(1 − p) = 0.30 × 0.70 = 0.21. La misma respuesta, de dos formas.
5. Más o menos 0.1 × 0.70 = 0.070 (la bajada real es 0.069). Para un paso de 1.0 la predicción dice 0.70, pero la bajada real es 0.584: la pendiente es local, y la curva se aparta de la línea recta.
6. Externo: −1 ÷ 0.50 = −2. Interno: 0.50 × 0.50 = 0.25. Multiplica: −2 × 0.25 = −0.50, y el atajo −(1 − p) coincide.

</details>

## Errores comunes

Los tres errores que más detecta el playground, cada uno con la idea correcta.

1. **"La pendiente de la secante de z² es 2z − h, o solo 2z."** (z + h)² − z² es 2zh + h², así que al dividir entre h la pendiente de la secante es exactamente 2z + h: la h extra se suma, no se resta. Con z = 3 y h = 0.1 vale 6.1; solo cuando h se achica se acerca a 2z = 6. [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=4)
2. **"La predicción en línea recta de la sorpresa falló, así que la pendiente debe estar mal."** La pendiente −1 ÷ 0.50 = −2 es correcta en 0.50. El paso de 0.50 a 0.90 es demasiado grande para ella: la pendiente es un dato local (de 0.30 a 0.32 la predicción da 1.137 contra 1.139 real). [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#surprisal&m=5)
3. **"En una cadena se suman las pendientes."** Cada eslabón escala el empujón, así que las escalas se multiplican. Para g(z) = 3z y f(u) = u² en z = 1 la pendiente es 6 × 3 = 18, no 6 + 3 = 9. [Pruébalo](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#graph&m=3)

## Para seguir leyendo

Los títulos están en inglés.

**Para empezar (principiante)**

- 3Blue1Brown, ["The paradox of the derivative"](https://www.3blue1brown.com/lessons/derivatives) y ["Visualizing the chain rule and product rule"](https://www.3blue1brown.com/lessons/chain-rule-and-product-rule), *Essence of calculus*.

**Para profundizar (intermedio)**

- Goodfellow, Bengio y Courville, *Deep Learning* (MIT Press, 2016), [capítulo 4](https://www.deeplearningbook.org/contents/numerical.html), §4.3 (la derivada y la regla del cambio pequeño).
- OpenStax, [*Calculus Volume 1*](https://openstax.org/books/calculus-volume-1/pages/3-introduction), capítulo 3 (derivadas).

Todas las fuentes de este episodio están en el [informe de investigación](../../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/research-brief.md) (en inglés).

## Para conversar

¿Dudas, tus respuestas a las preguntas o un error que crees haber encontrado? Escribe en las [discusiones del curso](https://github.com/Kinvecta/how-llms-work/discussions), en español o en inglés, y empieza el título con "Episodio 5".

## Correcciones

Por ahora, ninguna.

¿Encontraste un error? [Repórtalo](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cómo citar este episodio

> Espinoza, M. D. (2026). Episodio 5: Derivadas y la regla de la cadena, a mano. *Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers*. Kinvecta. https://youtu.be/_1gPsO11-Ek

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_es_ep05,
  author = {Espinoza, Mark D.},
  title  = {Episodio 5: Derivadas y la regla de la cadena, a mano},
  series = {Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/_1gPsO11-Ek}
}
```

</details>

---

**Anterior:** [Episodio 4, Probabilidad, entropía y perplejidad, resueltas a mano](https://youtu.be/eG2uJ_21SJU) · [página del episodio](../Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/)

**Siguiente:** [Episodio 6, El gradiente y el paso, a mano](https://youtu.be/SQzDj2jtptc) · [página del episodio](../Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/). Un modelo real tiene millones de números, no uno. Juntamos todas sus pendientes en una sola flecha, damos un paso cuesta abajo y vemos cómo un paso demasiado grande nos manda cuesta arriba, de 3 hasta 19.

[← Volver al inicio en español](../README.md) · [Back to the course (English)](../../README.md) · [Glosario](../glosario.md)
