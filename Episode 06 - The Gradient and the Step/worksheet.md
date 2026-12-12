# Episode 6 practice: The Gradient and the Step

**You need:** a pencil, paper and a calculator for the divisions in Problems 5 and 7. **Time:** the core problems (1 to 5) take about 20 minutes, and the stretch problems (6 to 8) about 15 more. Problems 9 and 10 are optional.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/5emurxC67Mw) · [the episode on one page](summary.md)

Same methods as the video, new numbers. The problems start easy and get harder. Write your answer down before you check the answers at the bottom. When you finish Episode 6, the [Part I review](../docs/review-part-1.md) mixes Episodes 1 to 6. Read Problem 0 first: it is worked in full. Problem 1 is half worked, so you finish it. Stuck? Each problem has a hint under it.

## Before you start

This time the bowl is f(z₁, z₂) = z₁² + 2z₂², and you stand at the point (3, 2). It is the episode's bowl, at a new starting point.

- Partial derivative ∂f/∂z₁: the slope when only z₁ moves. The power rule is all the calculus you need: d/dz z² = 2z.
- Gradient: ∇f = (∂f/∂z₁, ∂f/∂z₂). Its length is the steepness.
- Slope in a unit direction a: ∇f · a.
- Gradient step: z ← z − η∇f.

## Problem 0: worked for you

**The question.** The episode's bowl is f(z₁, z₂) = z₁² + 2z₂². Stand at (1, 1). Find the height, the gradient and its length, then take one step with η = 0.1.

**Step 1: height.** f(1, 1) = 1² + 2 × 1² = **3**.

**Step 2: partial derivatives.** ∂f/∂z₁ = 2z₁ = 2 and ∂f/∂z₂ = 4z₂ = 4. So ∇f = **(2, 4)**.

**Step 3: length.** √(2² + 4²) = √20 ≈ **4.47**. That is the steepness.

**Step 4: the step.** z ← z − η∇f = (1, 1) − 0.1 × (2, 4) = (1 − 0.2, 1 − 0.4) = **(0.8, 0.6)**.

**Step 5: the new height.** 0.8² + 2 × 0.6² = 0.64 + 0.72 = **1.36**. Down from 3.

## Problems

### Core: problems 1 to 5 (about 20 minutes)

**1. Your own gradient.** Half worked: the first steps are done for you. For the bowl at (3, 2), find:
- a) the height f(3, 2). *Done for you:* 3² = 9. *Your turn:* work out 2 × 2², then add it to 9.
- b) the two partial derivatives ∂f/∂z₁ and ∂f/∂z₂ at that point. *Done for you:* ∂f/∂z₁ = 2z₁ = 2 × 3 = 6. *Your turn:* ∂f/∂z₂ = 4z₂ at z₂ = 2.
- c) the gradient ∇f, and its length (the steepness). *Your turn:* write the two partial derivatives as a pair, then take the square root of the sum of their squares.

> **Hint.** Use the power rule on each variable on its own, keeping the other one frozen. The gradient is the pair of the two slopes.

Check it live: [Mission 3, "The worksheet spot"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#gradient&m=3). In code: [notebook Step 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb).

**2. The softmax gradient.** After a prefix, a model gives four words these probabilities: mat 0.50, floor 0.25, sofa 0.15, other 0.10. The observed word is mat (target 1; the others have target 0). The slope of mat's surprisal with respect to each word's score is that word's probability minus its target. Write all four slopes and add them up. What does the sum tell you?

> **Hint.** Each slope is the probability minus the target. Write all four, then add them up and see what is left.

In code: [notebook Step 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb).

**3. Slopes in three directions.** At (3, 2), use the gradient from Problem 1 and the rule "slope in a unit direction a = ∇f · a". Find the slope in each direction:
- a) (1, 0)
- b) (0, 1)
- c) (0.6, 0.8). This has length 1, and it points along the gradient.
- d) Which is steepest? What is the slope in the opposite direction, (−0.6, −0.8)?

> **Hint.** The slope in direction a is ∇f · a: multiply matching entries, then add.

Check it live: [Mission 1, "Direction (1, 0)"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#directions&m=1), [Mission 3, "Along the gradient"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#directions&m=3). In code: [notebook Step 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb).

**4. Two steps.** Take the gradient step z ← z − η∇f from (3, 2).
- a) With η = 0.05, where do you land, and what is the height there?
- b) With η = 1, where do you land, and what is the height there?
- c) Which step went downhill?

> **Hint.** New point = start − η × gradient, one number at a time. Then put the new point into f.

Check it live: [Mission 1, "A small step"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=1), [Mission 2, "A greedy step"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=2). In code: [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb).

**5. The curve behind the steps.** After a step of size η, the point is (3 − 6η, 2 − 8η).
- a) Expand (3 − 6η)² and 2(2 − 8η)², then add them to get the height f(η).
- b) Check your f(η) with η = 0.05 and η = 1 against Problem 4.
- c) f ends below its start of 17 when 164η² is smaller than 100η. Find the limit on η, as a fraction and as a decimal to three places.
- d) The best step is half of the limit. Find it, and the height f there.

> **Hint.** Expand one square at a time: (3 − 6η)² = 9 − 36η + 36η². For (c), move 100η across and divide by η.

Check it live: [Mission 4, "Find the tipping point"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=4), [Mission 5, "Find the best step"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=5). In code: [notebook Step 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb), [notebook Step 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb).

### Stretch: problems 6 to 8 (about 15 more minutes)

**6. Predict first.** The limit from Problem 5 is about 0.610.
- a) **Before computing**, guess: will η = 0.5 land below 17 or above? And η = 0.7?
- b) Use your f(η) to compute both heights.

> **Hint.** Put each step size into your f(η) from Problem 5. Compare each answer with 17.

Check it live: [Mission 6, "Predict η = 0.6"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=6). In code: [notebook Step 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb).

**7. Does the gradient point to the bottom?** The bottom of this bowl is at (0, 0). From (3, 2), the direction to the bottom is (−3, −2). The steepest way down is −∇f.
- a) Write −∇f and compare it with (−3, −2). Are they the same direction?
- b) Use cosine similarity from Episode 2 to find the angle between them. (√13 ≈ 3.606.)

> **Hint.** Divide each part of −∇f by the matching part of (−3, −2). If the two ratios differ, the directions differ.

Check it live: [Mission 5, "Does it point to the bottom?"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#gradient&m=5). In code: [notebook Part 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb).

**8. Spot the mistake.** A learner says: "η = 0.05 took the height from 17 down to 12.41. η = 0.6 is twelve times bigger and still under the limit of 0.610, so it will take me much further down, close to the bottom." Compute the height after η = 0.6. What is wrong with the reasoning?

> **Hint.** Put η = 0.6 into f(η) from Problem 5. Is the answer near the bottom, or near where you started?

Check it live: [Mission 5, "Find the best step"](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=5). In code: [notebook Step 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb).

### From earlier

**9. A chain, again (from Episode 5).** Let g(z) = 3z and f(u) = u². At z = 2:
- a) Find g(2), g′, f′(g(2)), and multiply for the chain-rule slope.
- b) Check the long way: write f(g(z)) as one expression, find its slope with the power rule, and put in z = 2.

> **Hint.** Find g(2) first, then f′ at that value, then multiply by g′.

### For professionals (optional)

**10. The best step in one formula.** The curve behind the steps has the same shape from any starting point. On the bowl f = z₁² + 2z₂², a step of size η from a point where the gradient is g = (g₁, g₂) gives the height

f(η) = f(start) − η (g₁² + g₂²) + η² (g₁² + 2g₂²).

- a) Check the formula at (3, 2), where g = (6, 8), against Problem 5.
- b) The bottom of that curve is at η = (g₁² + g₂²) ÷ (2 (g₁² + 2g₂²)), and the curve returns to its starting height at twice that. Find both at (3, 2) and at the episode's start (1, 1), where g = (2, 4).

> **Hint.** Work out g₁² + g₂² and g₁² + 2g₂² for each point first.

## Answers

**1. Your own gradient.**
- a) f(3, 2) = 3² + 2 × 2² = 9 + 8 = **17**.
- b) ∂f/∂z₁ = 2z₁ = 2 × 3 = **6**. ∂f/∂z₂ = 4z₂ = 4 × 2 = **8**.
- c) ∇f = **(6, 8)**. Its length is √(6² + 8²) = √(36 + 64) = √100 = **10**.

**2. The softmax gradient.**
Probability minus target for each word:
- mat: 0.50 − 1 = **−0.50**
- floor: 0.25 − 0 = **+0.25**
- sofa: 0.15 − 0 = **+0.15**
- other: 0.10 − 0 = **+0.10**

Sum: −0.50 + 0.25 + 0.15 + 0.10 = **0**. The probabilities always add to 1, so you cannot push one up on its own: if mat goes up, the others go down. The signs say which way to move each score. Raising mat's score lowers mat's surprisal, and raising any other score raises it.

**3. Slopes in three directions.**
- a) (6, 8) · (1, 0) = 6 × 1 + 8 × 0 = **6**.
- b) (6, 8) · (0, 1) = 6 × 0 + 8 × 1 = **8**.
- c) (6, 8) · (0.6, 0.8) = 3.6 + 6.4 = **10**, the full length of the gradient.
- d) The steepest is c), because it points along ∇f. The slope along (−0.6, −0.8) is **−10**: just as steep, but downhill.

**4. Two steps.**
- a) η = 0.05: the step is 0.05 × (6, 8) = (0.3, 0.4). New point (3 − 0.3, 2 − 0.4) = **(2.7, 1.6)**. Height 2.7² + 2 × 1.6² = 7.29 + 2 × 2.56 = 7.29 + 5.12 = **12.41**.
- b) η = 1: the step is (6, 8). New point (3 − 6, 2 − 8) = **(−3, −6)**. Height (−3)² + 2 × (−6)² = 9 + 2 × 36 = 9 + 72 = **81**.
- c) The small step went down, from 17 to 12.41. The big step went far up, from 17 to 81.

**5. The curve behind the steps.**
- a) (3 − 6η)² = 9 − 36η + 36η². And 2(2 − 8η)² = 2(4 − 32η + 64η²) = 8 − 64η + 128η². Add like terms. Plain numbers: 9 + 8 = 17. η terms: −36η − 64η = −100η. η² terms: 36η² + 128η² = 164η². So **f(η) = 17 − 100η + 164η²**. The 100 is ∇f · ∇f = 6² + 8², the downhill pull; the 164η² is the curvature term.
- b) η = 0.05: 17 − 100 × 0.05 + 164 × 0.0025 = 17 − 5 + 0.41 = **12.41**. η = 1: 17 − 100 + 164 = **81**. Both match Problem 4.
- c) 164η² < 100η when η < 100 ÷ 164 = **25/41 ≈ 0.610**.
- d) The best step is half the limit: 50 ÷ 164 = **25/82 ≈ 0.305**. At the best step the curvature term is exactly half the pull: 100η ≈ 30.49 and 164η² ≈ 15.24. So f ≈ 17 − 30.49 + 15.24 = **1.76**.

**6. Predict first.**
- a) Your guess. (0.5 is inside the limit and 0.7 is past it.) **Common wrong guess:** both land below 17, and 0.7 just goes further down. **The belief behind it:** a gradient step always goes downhill, so a bigger step goes further. The slope only promises downhill for a small enough step.
- b) η = 0.5: 17 − 50 + 164 × 0.25 = 17 − 50 + 41 = **8**, below 17. η = 0.7: 17 − 70 + 164 × 0.49 = 17 − 70 + 80.36 = **27.36**, above 17.

**7. Does the gradient point to the bottom?**
- a) −∇f = **(−6, −8)**. Compare with (−3, −2): −6 ÷ −3 = 2, but −8 ÷ −2 = 4. The ratios differ, so they are **not** the same direction.
- b) Dot product: (−6)(−3) + (−8)(−2) = 18 + 16 = 34. Lengths: ‖−∇f‖ = 10 and ‖(−3, −2)‖ = √13 ≈ 3.606. cos φ = 34 ÷ (10 × 3.606) = 34 ÷ 36.06 ≈ 0.943, so φ ≈ **19°**. The steepest way down misses the bottom. The gradient says which way is down from here, not where the bottom is: the contours are stretched ellipses, not circles.

**8. Spot the mistake.**
With η = 0.6 the point is (3 − 3.6, 2 − 4.8) = (−0.6, −2.8), and the height is 0.36 + 2 × 7.84 = 0.36 + 15.68 = **16.04**. Check with f(η): 17 − 60 + 164 × 0.36 = 17 − 60 + 59.04 = 16.04. That is barely below 17. The mistake is "a bigger step means faster learning". A step near the limit overshoots so far that it lands at almost the height it started from; past the limit it goes uphill (η = 1 gave 81). The best step here is 0.305, half the limit, which reaches about 1.76.

**9. A chain, again (from Episode 5).**
- a) g(2) = 3 × 2 = **6**. g′(z) = 3, so g′(2) = **3**. f′(u) = 2u, so f′(6) = **12**. Multiply: 12 × 3 = **36**.
- b) f(g(z)) = (3z)² = 9z². Its slope is 18z. At z = 2: **36**. Same answer.

**10. The best step in one formula.**
- a) At (3, 2): g₁² + g₂² = 36 + 64 = 100, and g₁² + 2g₂² = 36 + 128 = 164. So f(η) = 17 − 100η + 164η², exactly Problem 5.
- b) At (3, 2): the bottom is 100 ÷ (2 × 164) = 100 ÷ 328 = **25/82 ≈ 0.305**, and the limit is twice that, 100 ÷ 164 = **25/41 ≈ 0.610**. At (1, 1): g₁² + g₂² = 4 + 16 = 20 and g₁² + 2g₂² = 4 + 32 = 36, so the bottom is 20 ÷ 72 = **5/18 ≈ 0.278** and the limit is 20 ÷ 36 = **5/9 ≈ 0.556**. Those are the episode's numbers. A step bigger than the limit goes uphill.
