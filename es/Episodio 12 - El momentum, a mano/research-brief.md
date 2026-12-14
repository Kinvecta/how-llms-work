# Episodio 12: El momentum, a mano

**Serie:** Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers
**Duración:** 20:04 (video en inglés)
**Complemento:** notebook de Colab "Episodio 12 - El momentum, a mano" (la regla, con γ = 0 comprobada contra el caminante; el tramo plano a mano, donde v se estabiliza y los 1,009 pasos; el valle con γ = 0.5 y γ = 0.9; Pon a prueba lo aprendido 1; el tazón alargado: la perilla empinada, la perilla suave y las cuentas; el punto silla y la cresta exacta; los dos valles desde los dos inicios; Pon a prueba lo aprendido 2; los tres ejercicios de "inténtalo" con respuestas ocultas; cada número comprobado con un `assert`).

> **Nota.** El momentum, o impulso, se planeó primero como la última parte del episodio 11. Resuelto a mano necesitaba espacio, así que tiene su propio episodio. Recorre a propósito el mismo terreno de los episodios 9 y 11: el tramo plano, el tazón alargado, el punto silla y los dos valles regresan con los mismos números, así que lo único nuevo es la regla. El curso tiene 35 episodios; este episodio no renumera ninguno.
>
> **Formato.** Predecir y luego revelar, como en los episodios 10 y 11: ocho preguntas terminan cada una con unos segundos de silencio antes de la respuesta (siete predicciones y un paso de "tu turno"), y dos momentos de Pon a prueba lo aprendido, más largos, le piden a quien ve el video que lo pause (un tramo plano nuevo; tres afirmaciones de verdadero o falso).

---

## Objetivos de aprendizaje

Al terminar este episodio, quien lo vea debe poder:

1. Escribir la regla del momentum en dos líneas, decir qué son v y γ, y mostrar que γ = 0 da el descenso de gradiente simple.
2. Resolver a mano los primeros pasos de la pelota en un tramo plano, y explicar dónde se estabiliza la velocidad: el empujón ÷ (1 − γ).
3. Explicar por qué la pelota cruza el fondo de un valle, y qué cuesta eso.
4. Explicar, con un solo tazón, cómo la misma regla calma una dirección empinada y acelera una suave.
5. Decir qué hace el momentum en un punto silla, y por qué no puede dejar una cresta exacta.
6. Explicar por qué que te lleven por encima de una cima no es una forma de encontrar el mejor valle.
7. Poner a prueba contra los números el error "más momentum siempre es mejor".

## Ejemplos de todo el episodio

Cinco paisajes de juguete, todos de episodios anteriores y con los mismos ajustes (ver "Qué es ilustrativo").

- **El tramo plano (episodio 11):** pendiente 0.001 en todos lados, η = 0.1. Aquí γ = 0.9.
- **El valle (el del episodio 9, con κ = 1):** pérdida z², pendiente 2z, η = 0.25, inicio en z = 1. γ = 0.5 y luego γ = 0.9.
- **El tazón alargado (episodio 9):** pérdida z₁² + 50 z₂², pendientes 2z₁ y 100 z₂, inicio en (1, 1). γ = 0.5, η = 0.02.
- **El punto silla (episodio 11):** pérdida z₁² − z₂², η = 0.25, inicio en (1, 0.001). γ = 0.9.
- **Dos valles (episodio 11):** pérdida 3z⁴ + 4z³ − 12z² + 32, pendiente 12z (z − 1)(z + 2), η = 0.01. γ = 0.8.

La oración de toda la serie, "The cat sat on the mat because it was tired" (en español, "El gato se sentó en el tapete porque estaba cansado"), no se usa para ningún cálculo en este episodio.

## Notación y palabras

| Símbolo o palabra | Significado |
|---|---|
| pérdida | Qué tan mal está el modelo; aquí, la altura en el paisaje |
| pendiente | Hacia dónde es cuesta arriba, y qué tan empinada (episodio 5) |
| η (eta) | La tasa de aprendizaje |
| z | La posición: la perilla que estamos girando |
| el caminante | El descenso de gradiente simple: se detiene, siente la pendiente, da un paso y se olvida (el nombre viene del episodio 11) |
| la pelota | El momentum: el caminante con memoria |
| el empujón | η × pendiente, el paso completo del caminante. El nombre es de este episodio |
| v | Velocidad, "rapidez con dirección": el paso que de verdad damos. Empieza en 0 |
| γ (gamma) | El número del momentum: "un número entre cero y uno que dice cuánta velocidad conservamos" |
| factor | El número por el que cada paso multiplica tu distancia al fondo (episodio 9) |
| SGD | Descenso de gradiente estocástico: el descenso con minilotes (en inglés, mini-batch) del episodio 10 |
| parámetro | La palabra formal para una perilla |

Se reutiliza: la regla del paso, z nueva = z vieja − η × pendiente (episodio 6); el factor, el tazón alargado y los excursionistas en la niebla (episodio 9); los minilotes y el ruido (episodio 10); el tramo plano, el punto silla, los dos valles y el caminante sin memoria (episodio 11).

## Sección 1: Apertura

El tramo plano del episodio 11: pendiente 0.001 en todos lados, η = 0.1. El empujón es 0.1 × 0.001 = 0.0001, una diezmilésima, así que el caminante necesita 10,000 pasos para una distancia de 1 [derivado, episodio 11]. Con una línea más en la regla y γ = 0.9, la misma distancia toma 1,009 pasos: "unos mil, una décima parte del arrastre" [derivado]. Las predicciones que se ofrecen en pantalla: unos 5,000, unos 1,000, unos 100. "La línea extra es memoria."

## Sección 2: La regla (primera parte)

**La imagen.** Una pelota que rueda por el mismo terreno. La imagen es de Ruder: su artículo de revisión describe el momentum como empujar una pelota cuesta abajo [S58, §4.1]. El episodio le da el crédito por la imagen y no cita la oración. La idea en sí es más antigua: el método de la "bola pesada" (*heavy ball*) de Polyak, de 1964 [S74]; Ruder cita a Qian (1999) para la actualización que escribe [S58, §4.1].

**La regla.** v ← γ·v + η × pendiente, y luego z ← z − v. v empieza en 0. En palabras: conserva parte del último paso, suma encima el paso del caminante y luego muévete v. Esta es la actualización de momentum de Ruder [S58, §4.1, ecuación 4], con su θ escrita como z y su gradiente escrito como "pendiente".

**El caminante es un caso especial.** Con γ = 0, v es solo el empujón, y la regla es exactamente la del episodio 6: z nueva = z vieja − η × pendiente [derivado; el notebook lo comprueba paso por paso].

## Sección 3: El tramo plano, a mano

Pendiente 0.001, η = 0.1, γ = 0.9. Contando en diezmilésimas, el empujón es 1 [derivado; fracciones exactas en el notebook]:

| Paso | Operaciones | v | En decimales |
|---|---|---|---|
| 1 | 0.9 × 0 + 1 | 1 | 0.0001 |
| 2 | 0.9 × 1 = 0.9; + 1 | 1.9 | 0.00019 |
| 3 | 0.9 × 1.9 = 1.71; + 1 | 2.71 | 0.000271 |

- Las ganancias: +0.9 y luego +0.81. Crece, pero cada vez menos. Las predicciones que se ofrecen en pantalla para dónde se estabiliza: 2×, 10×, 100×.
- **Estabilizarse.** En cada paso se pierde una décima parte de v y se suma 1. Las dos cosas se equilibran cuando v ÷ 10 = 1, así que v = 10 (comprobación: 0.9 × 10 + 1 = 10). En decimales: v = 0.9v + 0.0001, así que 0.1v = 0.0001, así que v = 0.001, diez veces el paso del caminante [derivado].
- **Velocidad máxima = empujón ÷ (1 − γ).** 1 ÷ (1 − 0.9) = 10 [derivado]. La fórmula es nuestra, sale del equilibrio de arriba; Ruder no la enuncia.
- **La cuenta.** A velocidad máxima una distancia de 1 toma 1,000 pasos; otros 9 se van en agarrar velocidad: 1,009, contra 10,000 [derivado].
- **Una γ más chica.** Con γ = 0.5 la velocidad máxima es 2 × el paso del caminante [derivado].
- **El ajuste usual.** Ruder: el término de momentum γ "is usually set to 0.9 or a similar value" (es decir, "suele fijarse en 0.9 o un valor parecido") [S58, §4.1].

## Sección 4: Un valle

Pérdida z², pendiente 2z, fondo en z = 0, η = 0.25, inicio en z = 1.

**El caminante.** 1/2, 1/4, 1/8, …: se reduce a la mitad en cada paso y nunca cruza el fondo (1/64 después de seis pasos) [derivado].

**La pelota, γ = 0.5.** El empujón es ¼ × 2z = ½ z [derivado; fracciones exactas en el notebook]:

| Paso | v | z |
|---|---|---|
| 1 | 0 + 1/2 = 1/2 | 1/2 |
| 2 | 1/4 + 1/4 = 1/2 | 0 |
| 3 | 1/4 + 0 = 1/4 | −1/4 |
| 4 | 1/8 − 1/8 = 0 | −1/4 |
| 5 | −1/8 | −1/8 |
| 6 | −1/8 | 0 |
| 7 | | +1/16 |

- Llega al fondo en el paso 2 y sigue de largo. Tamaños de los vaivenes: 1, 1/4, 1/16 (luego 1/64).
- "El momentum cambia suavidad por velocidad."
- Dicho en el guion final, y comprobado en el notebook, aunque no está en la hoja de datos del episodio: para quedar a menos de 0.01 del fondo, el caminante necesita 7 pasos y la pelota necesita 13 [derivado].

**El error fácil.** "Más momentum siempre es mejor." El mismo valle con γ = 0.9: z = 0.5, −0.2, −0.73, −0.842 (dicho como "menos cero punto ocho cuatro dos") [derivado]. "La γ correcta depende del terreno." El error y su redacción son nuestros, no una cita de una fuente.

## Pon a prueba lo aprendido 1

Pendiente constante 0.002, η = 0.1, γ = 0.5. El empujón es 0.1 × 0.002 = 0.0002 (2 diezmilésimas). v = 2; luego ½ × 2 + 2 = 3; luego ½ × 3 + 2 = 3.5 (0.0002, 0.0003, 0.00035). Velocidad máxima: v ÷ 2 = 2, así que v = 4 (0.0004, el doble del paso del caminante) [derivado].

## Sección 5: El tazón alargado (segunda parte)

Pérdida z₁² + 50 z₂², pendientes 2z₁ y 100 z₂, inicio en (1, 1). La meta: las dos perillas a menos de 0.01 del fondo.

**El mejor caso del caminante (episodio 9).** η = 1/51, factor 49/51 ≈ 0.961, 116 pasos [derivado, episodio 9].

**La pelota.** γ = 0.5, η = 0.02. Cada perilla tiene su propia v.

Perilla empinada, empujón = 0.02 × 100 z₂ = 2 z₂ [derivado]:

| Paso | v | z₂ |
|---|---|---|
| 1 | 0 + 2 = 2 | 1 − 2 = −1 |
| 2 | 1 + (−2) = −1 | −1 − (−1) = 0 |
| 3 (el turno de quien ve) | −0.5 + 0 = −0.5 | 0 − (−0.5) = 0.5 |
| 4 | 0.75 | −0.25 |
| 5 | −0.125 | −0.125 |
| 6 | −0.3125 | 0.1875 (dicho como "casi cero punto diecinueve") |

El camino de z₂: 1, −1, 0, 0.5, −0.25, −0.125, 0.1875. Los vaivenes se achican porque cada vez que el empujón cambia de dirección, la mitad conservada trabaja en su contra. El caminante con η = 0.02 tiene el factor 1 − 0.02 × 100 = −1, y rebota +1, −1 para siempre.

Perilla suave, empujón = 0.02 × 2 z₁ = 0.04 z₁ [derivado]:

| Paso | v | z₁ |
|---|---|---|
| 1 | 0.04 | 0.96 |
| 2 | 0.02 + 0.0384 = 0.0584 | 0.9016 |
| 3 | 0.0653 | 0.8363 |
| 4 | 0.0661 | 0.7703 |

El empujón sigue apuntando hacia el mismo lado, así que la velocidad crece.

**La cuenta.** Las predicciones que se ofrecen en pantalla: unos 100, unos 50, unos 10. La pelota necesita 51 pasos (la cuenta del notebook), contra los 116 del mejor caso del caminante [derivado].

**La fuente.** Ruder: el momentum "helps accelerate SGD in the relevant direction and dampens oscillations" (es decir, "ayuda a acelerar el SGD en la dirección relevante y amortigua las oscilaciones") [S58, §4.1]. El episodio explica SGD como descenso de gradiente estocástico (el descenso con minilotes del episodio 10) y "dampens" como calma.

**Dos notas honestas** [derivado]:

- La comparación es con el mejor caso del caminante porque con η = 0.02 el caminante nunca se asienta.
- γ = 0.9 en este tazón toma unos 90 pasos (88 para asentarse con η = 0.02). Así que el ajuste común no es el mejor aquí.

## Sección 6: El punto silla (tercera parte)

Pérdida z₁² − z₂², η = 0.25, inicio en (1, 0.001). El caminante multiplica z₂ por 1.5 en cada paso, y z₂ pasa de 1 en el paso 18 [derivado, episodio 11]. La pelota, con γ = 0.9, necesita 11 pasos [derivado]. Las predicciones que se ofrecen en pantalla: unos 15, unos 10, unos 2.

A mano, con z₂ contada en milésimas. La pendiente es −2z₂, así que el empujón es ¼ × (−2z₂) = −½ z₂ [derivado]:

| Paso | v | z₂ | En decimales |
|---|---|---|---|
| 1 | −0.5 | 1 + 0.5 = 1.5 | 0.0015 |
| 2 | 0.9 × (−0.5) + (−0.75) = −0.45 − 0.75 = −1.2 | 2.7 (el caminante lleva 2.25) | 0.0027 |
| 3 | −2.43 | 5.13 | 0.00513 |

En una cuesta el empujón crece en cada paso, y la pelota conserva casi todo de cada uno.

**La cresta exacta.** z₂ = 0: pendiente 0, empujón 0, v = 0, y 0.9 × 0 = 0. "Pendiente cero, velocidad cero, nada que conservar." z₂ se queda en 0 para siempre, con momentum o sin él. Para darle un empujoncito todavía hace falta el ruido del episodio 10 [derivado].

## Sección 7: Dos valles

Pérdida 3z⁴ + 4z³ − 12z² + 32, pendiente 12z (z − 1)(z + 2). Valle profundo en z = −2 (pérdida 0), cima en z = 0 (pérdida 32), valle poco profundo en z = 1 (pérdida 27). η = 0.01 [derivado, episodio 11].

**El caminante desde z = 2.** Pendiente 96, cae en 1.04, se asienta en z = 1, pérdida 27 [derivado, Pon a prueba lo aprendido 2 del episodio 11].

**La pelota, γ = 0.8, desde z = 2** [derivado]:

| Paso | Operaciones | v | z |
|---|---|---|---|
| 1 | el paso del caminante | 0.96 | 1.04 |
| 2 | conserva 0.8 × 0.96 = 0.768 (≈ 0.77); pendiente en 1.04 ≈ 1.52, empujón ≈ 0.0152 | 0.7832 (≈ 0.78, "casi toda memoria") | 0.2568 (≈ 0.26) |
| 3 | | | −0.318 (≈ −0.32): sobre la cima |

Se asienta en z = −2, pérdida 0.

**El giro: la misma pelota desde z = −3.** El caminante desde −3 termina en −2, pérdida 0. El primer paso de la pelota tiene v = −1.44 y cae en −1.56, que ya pasó el fondo del valle en −2. Luego −0.619, −0.032, +0.43: sobre la cima en el paso 4. Se asienta en z = 1, pérdida 27 [derivado]. "El momentum no sabe cuál valle es mejor." "¿Que te lleven por encima de una cima lleva al valle correcto? A veces."

## Pon a prueba lo aprendido 2

Verdadero o falso, con una razón [derivado]:

1. "El momentum siempre encuentra el valle más profundo." Falso: desde −3 la pelota salió rodando del valle profundo y terminó en 27.
2. "El momentum saca un punto de una cresta exacta." Falso: pendiente 0 y v 0, así que z₂ nunca se mueve.
3. "Una γ más grande siempre es más rápida." Falso: en el tazón alargado γ = 0.5 tomó 51 pasos, y γ = 0.9 unos 90.

## Lo que el momentum no puede hacer

- No puede dejar una cresta exacta: no hay nada que conservar.
- No puede elegir el mejor valle: solo te lleva más allá del primer lugar plano.
- Demasiada γ rebota: más memoria, más te pasas del fondo.
- La γ correcta depende de un terreno que no vemos (los excursionistas en la niebla).

Lo que sí hace: acelera las pendientes largas y suaves, y calma un vaivén empinado. Esta lista es nuestro resumen de los ejemplos resueltos de arriba. La segunda mitad coincide con la oración citada de Ruder en la sección 5.

## Cierre: una pista hacia Adam

Ruder: Adam "computes adaptive learning rates for each parameter" (es decir, "calcula tasas de aprendizaje adaptativas para cada parámetro") [S58, §4.6]. Parámetro es la palabra formal para una perilla. El episodio agrega, con sus propias palabras, que Adam guarda una memoria corrida para cada perilla y suma una idea más; la sección de Ruder dice que Adam también guarda un promedio decreciente de los gradientes pasados, parecido al momentum [S58, §4.6]. Adam es el método de Kingma y Ba [S75]. Adam viene más adelante en la serie; el episodio no da un número de episodio.

## Qué es ilustrativo

- **Los cinco paisajes son de juguete.** Se eligieron para que cada paso se pueda hacer a mano. Ninguno es la pérdida de un modelo.
- **Las cuentas de pasos pertenecen a estos juguetes.** 1,009, 51, 116, 11 y 18 salen de las pendientes, los inicios, η y γ elegidos. Lo que se conserva es el patrón: un empujón constante acumula velocidad hasta el empujón ÷ (1 − γ); un empujón que cambia de dirección todo el tiempo se calma; un lugar plano sin pendiente y sin velocidad igual detiene a la pelota.
- **La "velocidad máxima" necesita un empujón constante.** La fórmula es exacta en el tramo plano, donde la pendiente nunca cambia. En un terreno real la pendiente cambia de un paso al siguiente, así que es una guía, no una promesa.
- **La "pérdida" del punto silla baja de cero, algo que una pérdida real no puede hacer.** Como en el episodio 11, léela como altura.
- **El resultado de los dos valles corta para los dos lados a propósito.** Un inicio donde el momentum ayuda y uno donde perjudica, con la misma γ, para que nadie tome el primero como regla.
- **"La γ correcta depende del terreno" es una afirmación sobre estos ejemplos.** El tramo plano pedía una γ grande, el valle una chica, y el tazón alargado le fue mejor con γ = 0.5 que con γ = 0.9. El "usually set to 0.9" de Ruder es un reporte de la práctica común, no un resultado sobre estos juguetes.
- **El entrenamiento real agrega ruido.** Todas las corridas de aquí usan la pendiente exacta. Con minilotes (episodio 10) las pendientes tienen ruido, y v promedia parte de ese ruido; el episodio no resuelve ese caso.

## Números derivados (todos comprobados en el notebook)

| Cantidad | Operaciones | Valor |
|---|---|---|
| El empujón, tramo plano | 0.1 × 0.001 | 0.0001; el caminante necesita 10,000 pasos |
| Primeras tres v, γ = 0.9 | 0.9 × 0 + 1; 0.9 × 1 + 1; 0.9 × 1.9 + 1 | 1, 1.9, 2.71 diezmilésimas (0.0001, 0.00019, 0.000271) |
| Ganancias | 1.9 − 1; 2.71 − 1.9 | +0.9, +0.81 |
| Velocidad máxima | empujón ÷ (1 − γ); 1 ÷ (1 − 0.9) = 10 | 0.001, diez veces el paso del caminante |
| Pasos para una distancia de 1 | 1,000 + 9 | 1,009 |
| Velocidad máxima, γ = 0.5 | empujón ÷ 0.5 | 2 × el paso del caminante |
| Valle, el caminante | se reduce a la mitad en cada paso | 1/2, 1/4, 1/8; 1/64 después de seis pasos |
| Valle, la pelota, γ = 0.5 | empujón = ½ z | z = 1/2, 0, −1/4, −1/4, −1/8, 0, +1/16; vaivenes 1, 1/4, 1/16 |
| Valle, pasos para quedar a menos de 0.01 | cuenta del notebook | el caminante 7, la pelota 13 |
| Valle, γ = 0.9 | empujón = ½ z | z = 0.5, −0.2, −0.73, −0.842 |
| Pon a prueba lo aprendido 1 | 0.1 × 0.002; ½ × 2 + 2; ½ × 3 + 2; v ÷ 2 = 2 | 0.0002; 0.0002, 0.0003, 0.00035; máxima 0.0004 |
| Tazón, el mejor caso del caminante | η = 1/51; factor 49/51 | 0.961; 116 pasos |
| Tazón, perilla empinada, γ = 0.5, η = 0.02 | empujón = 2 z₂ | z₂ = 1, −1, 0, 0.5, −0.25, −0.125, 0.1875 |
| Tazón, el caminante con η = 0.02 | 1 − 0.02 × 100 | factor −1: +1, −1 para siempre |
| Tazón, perilla suave | empujón = 0.04 z₁ | v = 0.04, 0.0584, 0.0653, 0.0661; z₁ = 0.96, 0.9016, 0.8363, 0.7703 |
| Tazón, la pelota | cuenta del notebook | 51 pasos |
| Tazón, γ = 0.9, η = 0.02 | cuenta del notebook | unos 90 (88 para asentarse) |
| Punto silla | el caminante; la pelota, γ = 0.9 | 18 pasos; 11 pasos |
| Punto silla, primeros tres pasos | empujón = −½ z₂ | v = −0.5, −1.2, −2.43; z₂ = 1.5, 2.7, 5.13 milésimas (0.0015, 0.0027, 0.00513); el caminante lleva 2.25 después de dos |
| Cresta exacta | 0.9 × 0 = 0 | z₂ se queda en 0 para siempre |
| Dos valles, el caminante desde 2 | pendiente 96 | cae en 1.04; termina en 1, pérdida 27 |
| Dos valles, la pelota desde 2, γ = 0.8 | 0.8 × 0.96 = 0.768; pendiente ≈ 1.52; empujón ≈ 0.0152 | v = 0.96, 0.7832; z = 1.04, 0.2568, −0.318; termina en −2, pérdida 0 |
| Dos valles, la pelota desde −3 | primera v = −1.44 | −1.56, −0.619, −0.032, +0.43; sobre la cima en el paso 4; termina en 1, pérdida 27 |
| Inténtalo esta semana, ejercicio 3 | el valle con γ = 0.9 | 0.5, −0.2, −0.73 |

Las respuestas a los dos primeros ejercicios de "inténtalo esta semana" (las velocidades máximas para γ = 0.5, 0.9 y 0.99, que son 2×, 10× y 100×, y la cuenta para γ = 0.7 en el tazón alargado) no se dicen en el video. Están en el notebook, detrás de la celda marcada Respuestas.

## Fuentes (en inglés)

Los ID de las fuentes son los mismos en todo el curso: cada ID corresponde a la misma fuente en todos los episodios. El [registro de fuentes](../../docs/sources.md) (en inglés) tiene la entrada completa y un enlace estable para cada ID. La tabla se queda en su idioma original.

| ID | Citation and link | Used for |
|---|---|---|
| S58 | Ruder, "An overview of gradient descent optimization algorithms," arXiv:1609.04747 (v1 2016; v2 Jun 15, 2017). https://arxiv.org/abs/1609.04747 | §4.1: the ball picture; the momentum update (equation 4); momentum "helps accelerate SGD in the relevant direction and dampens oscillations"; the momentum term γ "is usually set to 0.9 or a similar value". §4.6: Adam "computes adaptive learning rates for each parameter" |
| S74 | Polyak, "Some methods of speeding up the convergence of iteration methods," *USSR Computational Mathematics and Mathematical Physics* 4(5), 1–17 (1964). https://doi.org/10.1016/0041-5553(64)90137-5 | The origin of the momentum idea (the "heavy ball" method). Named, not quoted; Ruder (§4.1) cites Qian (1999) for the update |
| S75 | Kingma and Ba, "Adam: A Method for Stochastic Optimization," arXiv:1412.6980 (2014). https://arxiv.org/abs/1412.6980 | Adam, the method Ruder describes in §4.6. Named, not quoted |

Cada frase citada es corta y se comparó palabra por palabra con la fuente. Se dan números de sección porque los números de página cambian entre versiones. Todo lo demás en el episodio es aritmética sobre los paisajes de juguete, marcada como [derivado] arriba y comprobada en el notebook.

Referencias a episodios: episodio 6 (la regla del paso), episodio 9 (el factor; el tazón alargado, 0.961 y 116 pasos; los excursionistas en la niebla), episodio 10 (minilotes y ruido), episodio 11 (el tramo plano y sus 10,000 pasos; el punto silla y sus 18 pasos; los dos valles, 0, 32 y 27; el caminante sin memoria, y la pelota).

**Siguiente.** Episodio 13, Generalización: por qué una pérdida de entrenamiento baja, por sí sola, prueba poco. Ya está disponible: [página del episodio](../Episodio%2013%20-%20Generalizaci%C3%B3n/) · [notebook](../Episodio%2013%20-%20Generalizaci%C3%B3n/notebook.ipynb).
