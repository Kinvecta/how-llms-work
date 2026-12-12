# Part I review: Episodes 1 to 6, mixed

Nine problems, one from each kind of skill in Part I, in a mixed order. Each one has a hint and a worked answer. Do them in about 30 minutes, with a pencil and a calculator. If one is hard, the answer names the episode to go back to.

This review lines up with the [Part I challenge](interactive/part-1-challenge.html): the same skills, different numbers, so doing this first is good practice. For Part II, see the [Part II review](review-part-2.md).

## Problems

**1. Same direction?** Let u = (3, 0, 4) and v = (0, 0, 2). Find the cosine similarity and the angle. Then replace v by 10v. What happens to the cosine?

> **Hint.** cos φ = u · v ÷ (‖u‖ ‖v‖). Find the dot product and the two lengths first.

**2. How surprised?** A model gives the three tokens of a short text the probabilities 1/2, 1/4 and 1/8. Find each surprisal, the mean surprisal, and the perplexity of the text. Check the perplexity another way. (ln 2 = 0.693.)

> **Hint.** Surprisal is −ln p, and 1/4 and 1/8 are powers of 1/2. Perplexity is e to the mean surprisal.

**3. Order matters.** Let A = [[1, 2], [0, 1]] and B = [[2, 0], [1, 3]]. Find AB and BA. Then say what shape AB has if A is 4×3 and B is 3×2, and whether BA exists.

> **Hint.** Each entry is one row of the first matrix dotted with one column of the second. For shapes, the inner sizes must match.

**4. A whole phrase.** A model gives the five tokens of a phrase the probabilities 0.2, 0.5, 0.5, 0.1 and 0.4. What probability does it give the whole phrase? Why do we add logs instead?

> **Hint.** The chain rule of probability: multiply the factors, one at a time.

**5. A slope is local.** For f(z) = z³ at z = 2, find the secant slope with a step of 0.1. Then find the exact slope with the power rule. Which is bigger, and why?

> **Hint.** The secant slope is (f(2.1) − f(2)) ÷ 0.1. The power rule gives n zⁿ⁻¹.

**6. Softmax, shifted.** A model gives three tokens the scores h = (0, 1, 1). Turn them into probabilities with softmax. Then add 5 to every score and do it again. What changes?

> **Hint.** Softmax is e to each score, divided by the sum of those. The three numbers are 1, e and e, with e = 2.718.

**7. Slope along a direction.** On the bowl f = 3z₁² + z₂², stand at (1, 2). Find the gradient and its length. Then find the slope along (0, 1). Take one step with η = 0.1 and find the new height.

> **Hint.** The gradient is (6z₁, 2z₂). The slope along a unit direction a is ∇f · a.

**8. A chain with a bend.** Let g(z) = z² + 2 and f(u) = u³, so the chain is y = (z² + 2)³. Find the slope at z = 1 with the chain rule.

> **Hint.** Multiply the slope of the outer link, at the inner value, by the slope of the inner link.

**9. Does it point at the bottom?** On f = z₁² + 9z₂², stand at (1, 1). The bottom is at (0, 0). Find the angle between the downhill direction −∇f and the direction to the bottom. Does the gradient point at the bottom?

> **Hint.** The gradient is (2z₁, 18z₂). The direction to the bottom from (1, 1) is (−1, −1). Use cos φ = a · b ÷ (‖a‖ ‖b‖).

## Answers

<details>
<summary><strong>Show the answers</strong> (try the problems first)</summary>

**1. Same direction?**
u · v = 3 × 0 + 0 × 0 + 4 × 2 = 8. ‖u‖ = 5 and ‖v‖ = 2. The cosine is 8 ÷ (5 × 2) = **0.8**, so the angle is **36.9°**. With 10v the dot product is 80 and the length is 20, so the cosine is still **0.8**. Cosine ignores length; the raw dot product does not. (Episode 2.)

**2. How surprised?**
−ln(1/2) = **0.693**, −ln(1/4) = 2 × 0.693 = **1.386**, −ln(1/8) = 3 × 0.693 = **2.079**. The mean is (0.693 + 1.386 + 2.079) ÷ 3 = **1.386**. The perplexity is e<sup>1.386</sup> = **4**. Check: the product of the probabilities is 1/64, its cube root is 1/4, and 1 ÷ (1/4) = 4. (Episode 4.)

**3. Order matters.**
AB = [[1·2 + 2·1, 1·0 + 2·3], [0·2 + 1·1, 0·0 + 1·3]] = **[[4, 6], [1, 3]]**. BA = [[2·1 + 0·0, 2·2 + 0·1], [1·1 + 3·0, 1·2 + 3·1]] = **[[2, 4], [1, 5]]**. They differ, so order matters. For shapes, (4×3)(3×2) = **4×2**. BA would be (3×2)(4×3): the inner sizes 2 and 4 do not match, so **it does not exist**. (Episode 3.)

**4. A whole phrase.**
0.2 × 0.5 × 0.5 × 0.1 × 0.4 = **0.002**. Products of many small numbers become tiny and are awkward to work with; logs turn the product into a sum, which is easy and stable. (Episode 1, with logs from Episode 4.)

**5. A slope is local.**
f(2.1) = 9.261 and f(2) = 8, so the secant slope is 1.261 ÷ 0.1 = **12.61**. The power rule gives 3 × 2² = **12**. The secant is bigger because the curve bends upward: over the small step it climbs faster at the end than at the start. The smaller the step, the closer the two get. (Episode 5.)

**6. Softmax, shifted.**
e⁰ = 1, e¹ = 2.718 and e¹ = 2.718, which add to 6.436. The probabilities are 1 ÷ 6.436 = **0.155**, and 2.718 ÷ 6.436 = **0.422** twice (they add to 1, up to rounding). Adding 5 to every score multiplies every e<sup>score</sup> by e⁵, and the factor cancels in the division: **nothing changes**. (Episode 4.)

**7. Slope along a direction.**
∇f = (6 × 1, 2 × 2) = **(6, 4)**, with length √52 ≈ **7.21**. The slope along (0, 1) is ∇f · (0, 1) = **4**. The step: (1 − 0.6, 2 − 0.4) = **(0.4, 1.6)**. The height goes from 3 + 4 = 7 to 3 × 0.16 + 2.56 = **3.04**. (Episode 6.)

**8. A chain with a bend.**
At z = 1 the inner value is u = 1² + 2 = 3. The outer slope is 3u² = 3 × 9 = 27. The inner slope is 2z = 2. Multiply: **54**. (Episode 5.)

**9. Does it point at the bottom?**
∇f = (2, 18), so −∇f = (−2, −18). Dot with (−1, −1): 2 + 18 = 20. Lengths: √328 ≈ 18.11 and √2 ≈ 1.414. cos φ = 20 ÷ 25.61 = 0.781, so φ ≈ **38.7°**. **No**: steepest downhill is not the direction to the bottom when the bowl is stretched. (Episode 6.)

</details>
