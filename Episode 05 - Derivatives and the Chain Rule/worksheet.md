# Episode 5 practice: Derivatives and the Chain Rule

**You need:** a pencil, paper and about 20 minutes. No calculator needed.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/gYxNFd3bLk8) · [the episode on one page](summary.md)

Same methods as the video, new numbers. The problems start easy and get harder. Write your answer down before you open the answers at the bottom. Logs are natural logs, so surprisal −ln p is in nats.

## Before you start

- Small-change rule: f(z + Δ) ≈ f(z) + Δ · f′(z), good for a small Δ.
- Power rule: d/dz zⁿ = n zⁿ⁻¹, so d/dz z² = 2z. The slope of a plain number on its own is 0.
- Slope of surprisal: d/dp (−ln p) = −1/p.
- Quotient rule: (top ÷ bottom)′ = (top′ · bottom − top · bottom′) ÷ bottom². And d/dz eᶻ = eᶻ.
- Calculus chain rule: d/dz f(g(z)) = f′(g(z)) · g′(z).
- Log values you will need:

| p | 0.50 | 0.52 | 0.90 |
|---|:--:|:--:|:--:|
| −ln p | 0.693 | 0.654 | 0.105 |

## Problems

**1. A slope the slow way (easy).** Let f(z) = z². At z = 4, f(4) = 16. Find the slope with steps of 1, 0.1 and 0.01: for each, compute the new value, the change, and change ÷ step. Then use the power rule. What do the slopes close in on?

**2. Predict a secant slope.** The episode proved that the secant slope of z² at z, with step Δ, is exactly 2z + Δ.
- a) At z = 5 and Δ = 0.5, predict the secant slope with that formula.
- b) Check it the long way: compute 5.5², subtract 5² = 25, divide by 0.5.

**3. The slope of surprisal, and a small nudge.** At p = 0.50, surprisal is 0.693.
- a) Find the slope −1/p.
- b) Use the small-change rule to predict the surprisal at p = 0.52.
- c) Compare with the true value from the table.

**4. A tiny chain.** Let g(z) = 4z and f(u) = u². At z = 1:
- a) Find g, g′, f′(g), and then the chain-rule slope.
- b) Check the long way: write f(g(z)) as one expression, find its slope with the power rule, and put in z = 1.

**5. A chain with a bend in it.** Let g(z) = z² + 1 and f(u) = u². At z = 2:
- a) Use the chain rule: find g(2), g′(2), f′(g(2)), and multiply.
- b) Check the long way. (z² + 1)² = z⁴ + 2z² + 1. Find its slope one term at a time with the power rule, then put in z = 2.

**6. Through a softmax.** The score z for one word gives it probability p = 0.40. The other words together have weight R = 0.60, held fixed. So g(z) = eᶻ ÷ (eᶻ + R), and surprisal is f(p) = −ln p. Start at z = ln 0.40, so eᶻ = 0.40.
- a) Outer link: find f′(p) = −1/p.
- b) Inner link, by the quotient rule: top = eᶻ, bottom = eᶻ + R, and both have slope eᶻ. Cancel what you can, then put in the numbers.
- c) Check the inner link with p(1 − p).
- d) Multiply the links. Check with the shortcut −(1 − p).

**7. Predict first: small step, big step.** Raise the score z from Problem 6 by +0.1, and then by +1.0.
- a) **Before computing**, guess: will the real drop in surprisal be more than, less than, or equal to the straight-line prediction (step × slope)?
- b) Compute the straight-line prediction for each step, using the slope from Problem 6. Compare it with the real values below. (These came from a calculator, not from the slope. The surprisal at the start is −ln 0.40 = 0.916.)

| Raise z by | New p | New surprisal | Real drop from 0.916 |
|:--:|:--:|:--:|:--:|
| +0.1 | 0.424 | 0.857 | 0.059 |
| +1.0 | 0.644 | 0.439 | 0.477 |

**8. Spot the mistake.** A learner says: "At p = 0.50 the slope of surprisal is −2. Moving p from 0.50 up to 0.90 is a step of 0.40. So the surprisal falls by 0.40 × 2 = 0.80, from 0.693 to −0.107." Something is badly wrong. What? Use the table to check.

## Answers

<details>
<summary><strong>Show the answers</strong> (try the problems first)</summary>

**1. A slope the slow way.**

| Step | New value | Change | Slope |
|---|---|---|---|
| 1 | 5² = 25 | 25 − 16 = 9 | 9 ÷ 1 = **9** |
| 0.1 | 4.1² = 16.81 | 16.81 − 16 = 0.81 | 0.81 ÷ 0.1 = **8.1** |
| 0.01 | 4.01² = 16.0801 | 16.0801 − 16 = 0.0801 | 0.0801 ÷ 0.01 = **8.01** |

Each slope is 8 plus the step: 8 + 1, 8 + 0.1, 8 + 0.01. The power rule gives d/dz z² = 2z, and 2 × 4 = **8**. The slopes close in on 8 as the step shrinks.

**2. Predict a secant slope.**
- a) 2z + Δ = 2 × 5 + 0.5 = **10.5**.
- b) 5.5² = 30.25; 30.25 − 25 = 5.25; 5.25 ÷ 0.5 = **10.5**. They agree.

**3. The slope of surprisal, and a small nudge.**
- a) −1 ÷ 0.50 = **−2**. The sign is negative: raise p and surprisal falls.
- b) The nudge is Δ = 0.02. Prediction: 0.693 + 0.02 × (−2) = 0.693 − 0.04 = **0.653**.
- c) The true value is **0.654**. Off by only 0.001, because the step is small.

**4. A tiny chain.**
- a) g(1) = 4 × 1 = **4**. g′(z) = 4, so g′(1) = **4**. f′(u) = 2u, so f′(4) = **8**. Multiply: 8 × 4 = **32**.
- b) f(g(z)) = (4z)² = 16z². Its slope is 32z. At z = 1: **32**. Same answer.

**5. A chain with a bend in it.**
- a) g(2) = 2² + 1 = **5**. g′(z) = 2z, so g′(2) = **4**. f′(u) = 2u, so f′(5) = **10**. Multiply: 10 × 4 = **40**.
- b) Term by term: z⁴ has slope 4z³, 2z² has slope 4z, and the 1 has slope 0. So the slope is 4z³ + 4z. At z = 2: 4 × 8 + 4 × 2 = 32 + 8 = **40**. Same answer.

**6. Through a softmax.**
- a) −1 ÷ 0.40 = **−2.5**.
- b) Quotient rule: [eᶻ(eᶻ + R) − eᶻ · eᶻ] ÷ (eᶻ + R)². The eᶻ · eᶻ terms cancel, leaving R · eᶻ ÷ (eᶻ + R)². With eᶻ = 0.40 and R = 0.60, the bottom is 0.40 + 0.60 = 1, so the inner link is 0.60 × 0.40 ÷ 1² = **0.24**.
- c) p(1 − p) = 0.40 × 0.60 = **0.24**. Same.
- d) Multiply: −2.5 × 0.24 = **−0.60**. Shortcut: −(1 − p) = −(1 − 0.40) = **−0.60**. Same.

**7. Predict first: small step, big step.**
- a) Your guess.
- b) The slope is −0.60, so the straight line predicts a drop of step × 0.60.
  - +0.1: 0.1 × 0.60 = **0.060**. The real drop is **0.059**. Very close.
  - +1.0: 1.0 × 0.60 = **0.60**. The real drop is only **0.477**. The prediction is too big.

  In both cases the real drop is **less** than the straight line predicts. For the small step the gap is tiny; for the big step it is large. The slope is a local guide, and over a big step the curve bends away from the straight line.

**8. Spot the mistake.** The learner treated a slope as a promise for a big step. The answer can't be right: −ln p is never negative for a probability, so a surprisal of −0.107 is impossible. The table gives the true value at p = 0.90: **0.105**. So the real drop is 0.693 − 0.105 = **0.588**, not 0.80. The slope −2 is only a good guide for a small step, like 0.50 to 0.52 in Problem 3.

</details>
