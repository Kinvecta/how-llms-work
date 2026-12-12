# Episode 5 practice: Derivatives and the Chain Rule

**You need:** a pencil and paper. No calculator needed. **Time:** the core problems (1 to 5) take about 20 minutes, and the stretch problems (6 to 8) about 15 more. Problems 9 and 10 are optional.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/gYxNFd3bLk8) · [the episode on one page](summary.md)

Same methods as the video, new numbers. The problems start easy and get harder. Write your answer down before you check the answers at the bottom. Logs are natural logs, so surprisal −ln p is in nats. Read Problem 0 first: it is worked in full. Problem 1 is half worked, so you finish it. Stuck? Each problem has a hint under it.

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

## Problem 0: worked for you

**The question.** Find the slope of f(z) = z² at z = 3 the slow way, with steps of 1, 0.1 and 0.01. Then use the power rule. What do the slopes close in on?

**Step 1: the start.** f(3) = 9.

**Step 2: a step of 1.** The new value is 4² = 16. The change is 16 − 9 = 7. Slope: 7 ÷ 1 = **7**.

**Step 3: a step of 0.1.** The new value is 3.1² = 9.61. The change is 0.61. Slope: 0.61 ÷ 0.1 = **6.1**.

**Step 4: a step of 0.01.** The new value is 3.01² = 9.0601. The change is 0.0601. Slope: 0.0601 ÷ 0.01 = **6.01**.

**Step 5: the power rule.** d/dz z² = 2z, and 2 × 3 = **6**. Each slow slope is 6 plus the step (7, 6.1, 6.01), so they close in on 6.

## Problems

### Core: problems 1 to 5 (about 20 minutes)

**1. A slope the slow way.** Half worked: the first row is done for you. Let f(z) = z². At z = 4, f(4) = 16. Find the slope with steps of 1, 0.1 and 0.01: for each, compute the new value, the change, and change ÷ step. Then use the power rule. What do the slopes close in on?

| Step | New value | Change | Slope |
|---|---|---|---|
| 1 | 5² = 25 | 25 − 16 = 9 | 9 ÷ 1 = 9 |
| 0.1 | 4.1² = ? | ? | ? |
| 0.01 | ? | ? | ? |

> **Hint.** Slope = change in f ÷ size of the step. After the three rows, compare your slopes with what the power rule says for 2z.

Check it live: [Mission 1, "One secant, by hand"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=1), [Mission 3, "What are they closing in on?"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=3). In code: [notebook Step 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb).

**2. Predict a secant slope.** The episode proved that the secant slope of z² at z, with step Δ, is exactly 2z + Δ.
- a) At z = 5 and Δ = 0.5, predict the secant slope with that formula.
- b) Check it the long way: compute 5.5², subtract 5² = 25, divide by 0.5.

> **Hint.** Put z = 5 and Δ = 0.5 into 2z + Δ. Then do 5.5², subtract 25, and divide by 0.5.

Check it live: [Mission 5, "Predict with the formula"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=5). In code: [notebook Step 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb).

**3. The slope of surprisal, and a small nudge.** At p = 0.50, surprisal is 0.693.
- a) Find the slope −1/p.
- b) Use the small-change rule to predict the surprisal at p = 0.52.
- c) Compare with the true value from the table.

> **Hint.** The slope of −ln p is −1/p. Then new value ≈ old value + Δ × slope.

Check it live: [Mission 3, "Your turn: 0.50 → 0.52"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#surprisal&m=3). In code: [notebook Step 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb), [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb).

**4. A tiny chain.** Let g(z) = 4z and f(u) = u². At z = 1:
- a) Find g, g′, f′(g), and then the chain-rule slope.
- b) Check the long way: write f(g(z)) as one expression, find its slope with the power rule, and put in z = 1.

> **Hint.** Write down g, then g′, then f′ at the value of g. The slope of the chain is f′(g) times g′.

Check it live: [Mission 3, "A tiny chain"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=3), [Mission 1, "Predict an arrow"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#graph&m=1). In code: [notebook Step 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb).

**5. A chain with a bend in it.** Let g(z) = z² + 1 and f(u) = u². At z = 2:
- a) Use the chain rule: find g(2), g′(2), f′(g(2)), and multiply.
- b) Check the long way. (z² + 1)² = z⁴ + 2z² + 1. Find its slope one term at a time with the power rule, then put in z = 2.

> **Hint.** Find g(2) first. Then f′ is taken at g(2), not at 2.

### Stretch: problems 6 to 8 (about 15 more minutes)

**6. Through a softmax.** The score z for one word gives it probability p = 0.40. The other words together have weight R = 0.60, held fixed. So g(z) = eᶻ ÷ (eᶻ + R), and surprisal is f(p) = −ln p. Start at z = ln 0.40, so eᶻ = 0.40.
- a) Outer link: find f′(p) = −1/p.
- b) Inner link, by the quotient rule: top = eᶻ, bottom = eᶻ + R, and both have slope eᶻ. Cancel what you can, then put in the numbers.
- c) Check the inner link with p(1 − p).
- d) Multiply the links. Check with the shortcut −(1 − p).

> **Hint.** The inner link is the slope of eᶻ ÷ (eᶻ + R). In the quotient rule the two eᶻ · eᶻ terms cancel.

Check it live: [Mission 1, "The inner link"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=1), [Mission 2, "Multiply the links"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=2). In code: [notebook Step 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb), [notebook Step 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb), [notebook Step 9](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb).

**7. Predict first: small step, big step.** Raise the score z from Problem 6 by +0.1, and then by +1.0.
- a) **Before computing**, guess: will the real drop in surprisal be more than, less than, or equal to the straight-line prediction (step × slope)?
- b) Compute the straight-line prediction for each step, using the slope from Problem 6. Compare it with the real values below. (These came from a calculator, not from the slope. The surprisal at the start is −ln 0.40 = 0.916.)

| Raise z by | New p | New surprisal | Real drop from 0.916 |
|:--:|:--:|:--:|:--:|
| +0.1 | 0.424 | 0.857 | 0.059 |
| +1.0 | 0.644 | 0.439 | 0.477 |

> **Hint.** A straight-line prediction is step × slope. Compare it with the real drops in the table: which is bigger?

Check it live: [Mission 4, "A small nudge"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=4), [Mission 5, "Break the guess"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=5). In code: [notebook Part 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb).

**8. Spot the mistake.** A learner says: "At p = 0.50 the slope of surprisal is −2. Moving p from 0.50 up to 0.90 is a step of 0.40. So the surprisal falls by 0.40 × 2 = 0.80, from 0.693 to −0.107." Something is badly wrong. What? Use the table to check.

> **Hint.** Look up −ln 0.90 in the table. Can a surprisal be below 0? Check whether the learner's answer is possible.

Check it live: [Mission 4, "Spot the mistake"](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#surprisal&m=4). In code: [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb).

### From earlier

**9. Softmax, then surprisal (from Episode 4).** Softmax of the scores h = (0, 1, 2) gives 0.090, 0.245 and 0.665 (Episode 4). The observed token is the one with score 0, so p = 0.090.
- a) Find its surprisal −ln p. (ln 9 = 2.197 and ln 100 = 4.605.)
- b) Find the slope of surprisal at that p, −1/p.
- c) Compare that slope with the episode's −3.33 for "mat" at p = 0.30. What does the difference say?

> **Hint.** Write 0.09 as 9 ÷ 100, so −ln 0.09 = ln 100 − ln 9. The slope of surprisal is −1/p.

### For professionals (optional)

**10. Check a slope with numbers.** You wrote code for the slope of f(g(z)) = (4z)² and want to check it with numbers at z = 1 (Problem 4). The chain rule says the slope is 32.
- a) Forward difference with h = 0.01: [f(1.01) − f(1)] ÷ 0.01.
- b) Central difference: [f(1.01) − f(0.99)] ÷ 0.02.
- c) Which one is closer to 32, and why?

> **Hint.** f(1.01) = (4.04)² and f(0.99) = (3.96)². Subtract, then divide.

## Answers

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
- a) Your guess. **Common wrong guess:** equal, because the slope is exact, so the straight line should hit the real value. **The belief behind it:** a slope tells you the exact change for any step. It tells you the change for a tiny step only.
- b) The slope is −0.60, so the straight line predicts a drop of step × 0.60.
  - +0.1: 0.1 × 0.60 = **0.060**. The real drop is **0.059**. Very close.
  - +1.0: 1.0 × 0.60 = **0.60**. The real drop is only **0.477**. The prediction is too big.

  In both cases the real drop is **less** than the straight line predicts. For the small step the gap is tiny; for the big step it is large. The slope is a local guide, and over a big step the curve bends away from the straight line.

**8. Spot the mistake.**
The learner treated a slope as a promise for a big step. The answer can't be right: −ln p is never negative for a probability, so a surprisal of −0.107 is impossible. The table gives the true value at p = 0.90: **0.105**. So the real drop is 0.693 − 0.105 = **0.588**, not 0.80. The slope −2 is only a good guide for a small step, like 0.50 to 0.52 in Problem 3.

**9. Softmax, then surprisal (from Episode 4).**
- a) −ln 0.09 = ln 100 − ln 9 = 4.605 − 2.197 = **2.408 nats**.
- b) −1 ÷ 0.090 = **−11.1**.
- c) −11.1 is about three times as steep as the −3.33 at p = 0.30. When the observed token is rare, a small rise in its probability cuts the surprisal a lot. (For a small nudge only, as Problem 7 reminds us.)

**10. Check a slope with numbers.**
- a) f(1.01) = 4.04² = 16.3216 and f(1) = 16. So (16.3216 − 16) ÷ 0.01 = **32.16**.
- b) f(0.99) = 3.96² = 15.6816. So (16.3216 − 15.6816) ÷ 0.02 = 0.64 ÷ 0.02 = **32.00**.
- c) The **central** difference. The forward one leans to one side, so its error shrinks only in proportion to h. The central one is balanced, and its error shrinks like h². For a squared function it lands exactly. If your code's slope disagrees with this check by more than rounding, the chain-rule code has a bug.
