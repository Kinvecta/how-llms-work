# Repaso de la parte I: episodios 1 al 6, mezclados

Nueve problemas, uno de cada tipo de habilidad de la parte I, en orden revuelto. Cada uno trae una pista y una respuesta resuelta. Resuélvelos en unos 30 minutos, con lápiz y calculadora. Si alguno se te complica, la respuesta te dice a qué episodio regresar.

Este repaso va de la mano con el [reto de la parte I](interactivo/reto-parte-1.html): las mismas habilidades, con otros números, así que hacer este repaso primero es buena práctica. Para la parte II, ve el [repaso de la parte II](repaso-parte-2.md).

## Problemas

**1. ¿La misma dirección?** Sean u = (3, 0, 4) y v = (0, 0, 2). Encuentra la similitud coseno y el ángulo. Luego cambia v por 10v. ¿Qué le pasa al coseno?

> **Pista.** cos φ = u · v ÷ (‖u‖ ‖v‖). Primero encuentra el producto punto y las dos longitudes.

**2. ¿Qué tanta sorpresa?** Un modelo les da a los tres tokens de un texto corto las probabilidades 1/2, 1/4 y 1/8. Encuentra la sorpresa de cada uno, la sorpresa promedio y la perplejidad del texto. Comprueba la perplejidad de otra forma. (ln 2 = 0.693).

> **Pista.** La sorpresa es −ln p, y 1/4 y 1/8 son potencias de 1/2. La perplejidad es e elevado a la sorpresa promedio.

**3. El orden importa.** Sean A = [[1, 2], [0, 1]] y B = [[2, 0], [1, 3]]. Encuentra AB y BA. Luego di qué forma tiene AB si A es de 4×3 y B es de 3×2, y si existe BA.

> **Pista.** Cada entrada es una fila de la primera matriz en producto punto con una columna de la segunda. Para las formas, los tamaños de en medio tienen que coincidir.

**4. Una frase completa.** Un modelo les da a los cinco tokens de una frase las probabilidades 0.2, 0.5, 0.5, 0.1 y 0.4. ¿Qué probabilidad le da a la frase completa? ¿Por qué mejor sumamos logaritmos?

> **Pista.** La regla de la cadena de la probabilidad: multiplica los factores, uno por uno.

**5. Una pendiente es local.** Para f(z) = z³ en z = 2, encuentra la pendiente de la secante con un paso de 0.1. Luego encuentra la pendiente exacta con la regla de la potencia. ¿Cuál es mayor, y por qué?

> **Pista.** La pendiente de la secante es (f(2.1) − f(2)) ÷ 0.1. La regla de la potencia da n zⁿ⁻¹.

**6. Softmax, desplazado.** Un modelo les da a tres tokens las puntuaciones h = (0, 1, 1). Conviértelas en probabilidades con softmax. Luego súmale 5 a cada puntuación y hazlo otra vez. ¿Qué cambia?

> **Pista.** El softmax es e elevado a cada puntuación, dividido entre la suma de todos esos valores. Los tres números son 1, e y e, con e = 2.718.

**7. La pendiente en una dirección.** En el tazón f = 3z₁² + z₂², párate en (1, 2). Encuentra el gradiente y su longitud. Luego encuentra la pendiente en la dirección (0, 1). Da un paso con η = 0.1 y encuentra la nueva altura.

> **Pista.** El gradiente es (6z₁, 2z₂). La pendiente en una dirección unitaria a es ∇f · a.

**8. Una cadena con curva.** Sean g(z) = z² + 2 y f(u) = u³, así que la cadena es y = (z² + 2)³. Encuentra la pendiente en z = 1 con la regla de la cadena.

> **Pista.** Multiplica la pendiente del eslabón de afuera, evaluada en el valor de adentro, por la pendiente del eslabón de adentro.

**9. ¿Apunta al fondo?** En f = z₁² + 9z₂², párate en (1, 1). El fondo está en (0, 0). Encuentra el ángulo entre la dirección cuesta abajo −∇f y la dirección hacia el fondo. ¿El gradiente apunta al fondo?

> **Pista.** El gradiente es (2z₁, 18z₂). La dirección hacia el fondo desde (1, 1) es (−1, −1). Usa cos φ = a · b ÷ (‖a‖ ‖b‖).

## Respuestas

<details>
<summary><strong>Mostrar las respuestas</strong> (primero intenta los problemas)</summary>

**1. ¿La misma dirección?**
u · v = 3 × 0 + 0 × 0 + 4 × 2 = 8. ‖u‖ = 5 y ‖v‖ = 2. El coseno es 8 ÷ (5 × 2) = **0.8**, así que el ángulo es de **36.9°**. Con 10v, el producto punto es 80 y la longitud es 20, así que el coseno sigue siendo **0.8**. Al coseno no le importa la longitud; al producto punto, por sí solo, sí le importa. (Episodio 2).

**2. ¿Qué tanta sorpresa?**
−ln(1/2) = **0.693**, −ln(1/4) = 2 × 0.693 = **1.386**, −ln(1/8) = 3 × 0.693 = **2.079**. El promedio es (0.693 + 1.386 + 2.079) ÷ 3 = **1.386**. La perplejidad es e<sup>1.386</sup> = **4**. Comprobación: el producto de las probabilidades es 1/64, su raíz cúbica es 1/4, y 1 ÷ (1/4) = 4. (Episodio 4).

**3. El orden importa.**
AB = [[1·2 + 2·1, 1·0 + 2·3], [0·2 + 1·1, 0·0 + 1·3]] = **[[4, 6], [1, 3]]**. BA = [[2·1 + 0·0, 2·2 + 0·1], [1·1 + 3·0, 1·2 + 3·1]] = **[[2, 4], [1, 5]]**. Son distintas, así que el orden importa. Para las formas, (4×3)(3×2) = **4×2**. BA sería (3×2)(4×3): los tamaños de en medio, 2 y 4, no coinciden, así que **no existe**. (Episodio 3).

**4. Una frase completa.**
0.2 × 0.5 × 0.5 × 0.1 × 0.4 = **0.002**. Los productos de muchos números pequeños se vuelven diminutos y es incómodo trabajar con ellos; los logaritmos convierten el producto en una suma, que es fácil y estable. (Episodio 1, con los logaritmos del episodio 4).

**5. Una pendiente es local.**
f(2.1) = 9.261 y f(2) = 8, así que la pendiente de la secante es 1.261 ÷ 0.1 = **12.61**. La regla de la potencia da 3 × 2² = **12**. La secante es mayor porque la curva se dobla hacia arriba: en ese paso pequeño sube más rápido al final que al principio. Entre más chico el paso, más se acercan las dos. (Episodio 5).

**6. Softmax, desplazado.**
e⁰ = 1, e¹ = 2.718 y e¹ = 2.718, que suman 6.436. Las probabilidades son 1 ÷ 6.436 = **0.155**, y 2.718 ÷ 6.436 = **0.422** dos veces (suman 1, salvo por el redondeo). Sumar 5 a cada puntuación multiplica cada e<sup>puntuación</sup> por e⁵, y ese factor se cancela en la división: **no cambia nada**. (Episodio 4).

**7. La pendiente en una dirección.**
∇f = (6 × 1, 2 × 2) = **(6, 4)**, con longitud √52 ≈ **7.21**. La pendiente en la dirección (0, 1) es ∇f · (0, 1) = **4**. El paso: (1 − 0.6, 2 − 0.4) = **(0.4, 1.6)**. La altura pasa de 3 + 4 = 7 a 3 × 0.16 + 2.56 = **3.04**. (Episodio 6).

**8. Una cadena con curva.**
En z = 1, el valor de adentro es u = 1² + 2 = 3. La pendiente de afuera es 3u² = 3 × 9 = 27. La pendiente de adentro es 2z = 2. Multiplica: **54**. (Episodio 5).

**9. ¿Apunta al fondo?**
∇f = (2, 18), así que −∇f = (−2, −18). Producto punto con (−1, −1): 2 + 18 = 20. Longitudes: √328 ≈ 18.11 y √2 ≈ 1.414. cos φ = 20 ÷ 25.61 = 0.781, así que φ ≈ **38.7°**. **No**: la dirección más empinada cuesta abajo no es la dirección hacia el fondo cuando el tazón está alargado. (Episodio 6).

</details>
