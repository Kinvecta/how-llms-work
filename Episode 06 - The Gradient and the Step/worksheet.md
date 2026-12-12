# Episode 6 practice: The Gradient and the Step

**You need:** a pencil, paper and about 20 minutes. A calculator helps with the divisions in Problems 5 and 7.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/5emurxC67Mw) · [the episode on one page](summary.md)

Same methods as the video, new numbers. The problems start easy and get harder. Write your answer down before you open the answers at the bottom.

## Before you start

This time the bowl is f(z₁, z₂) = z₁² + 2z₂², and you stand at the point (3, 2). It is the episode's bowl, at a new starting point.

- Partial derivative ∂f/∂z₁: the slope when only z₁ moves. The power rule is all the calculus you need: d/dz z² = 2z.
- Gradient: ∇f = (∂f/∂z₁, ∂f/∂z₂). Its length is the steepness.
- Slope in a unit direction a: ∇f · a.
- Gradient step: z → z − η∇f.

## Problems

**1. Your own gradient (easy).** For the bowl at (3, 2), find:
- a) the height f(3, 2);
- b) the two partial derivatives ∂f/∂z₁ and ∂f/∂z₂ at that point;
- c) the gradient ∇f, and its length (the steepness).

**2. The softmax gradient.** After a prefix, a model gives four words these probabilities: mat 0.50, floor 0.25, sofa 0.15, other 0.10. The observed word is mat (target 1; the others have target 0). The slope of mat's surprisal with respect to each word's score is that word's probability minus its target. Write all four slopes and add them up. What does the sum tell you?

**3. Slopes in three directions.** At (3, 2), use the gradient from Problem 1 and the rule "slope in a unit direction a = ∇f · a". Find the slope in each direction:
- a) (1, 0)
- b) (0, 1)
- c) (0.6, 0.8). This has length 1, and it points along the gradient.
- d) Which is steepest? What is the slope in the opposite direction, (−0.6, −0.8)?

**4. Two steps.** Take the gradient step z → z − η∇f from (3, 2).
- a) With η = 0.05, where do you land, and what is the height there?
- b) With η = 1, where do you land, and what is the height there?
- c) Which step went downhill?

**5. The curve behind the steps.** After a step of size η, the point is (3 − 6η, 2 − 8η).
- a) Expand (3 − 6η)² and 2(2 − 8η)², then add them to get the height f(η).
- b) Check your f(η) with η = 0.05 and η = 1 against Problem 4.
- c) f ends below its start of 17 when 164η² is smaller than 100η. Find the limit on η, as a fraction and as a decimal to three places.
- d) The best step is half of the limit. Find it, and the height f there.

**6. Predict first.** The limit from Problem 5 is about 0.610.
- a) **Before computing**, guess: will η = 0.5 land below 17 or above? And η = 0.7?
- b) Use your f(η) to compute both heights.

**7. Does the gradient point to the bottom?** The bottom of this bowl is at (0, 0). From (3, 2), the direction to the bottom is (−3, −2). The steepest way down is −∇f.
- a) Write −∇f and compare it with (−3, −2). Are they the same direction? (Hint: divide each part of −∇f by the matching part of (−3, −2).)
- b) Use cosine similarity from Episode 2 to find the angle between them. (√13 ≈ 3.606.)

**8. Spot the mistake.** A learner says: "η = 0.05 took the height from 17 down to 12.41. η = 0.6 is twelve times bigger and still under the limit of 0.610, so it will take me much further down, close to the bottom." Compute the height after η = 0.6. What is wrong with the reasoning?

## Answers

<details>
<summary><strong>Show the answers</strong> (try the problems first)</summary>

**1. Your own gradient.**
- a) f(3, 2) = 3² + 2 × 2² = 9 + 8 = **17**.
- b) ∂f/∂z₁ = 2z₁ = 2 × 3 = **6**. ∂f/∂z₂ = 4z₂ = 4 × 2 = **8**.
- c) ∇f = **(6, 8)**. Its length is √(6² + 8²) = √(36 + 64) = √100 = **10**.

**2. The softmax gradient.** Probability minus target for each word:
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
- a) Your guess. (0.5 is inside the limit and 0.7 is past it.)
- b) η = 0.5: 17 − 50 + 164 × 0.25 = 17 − 50 + 41 = **8**, below 17. η = 0.7: 17 − 70 + 164 × 0.49 = 17 − 70 + 80.36 = **27.36**, above 17.

**7. Does the gradient point to the bottom?**
- a) −∇f = **(−6, −8)**. Compare with (−3, −2): −6 ÷ −3 = 2, but −8 ÷ −2 = 4. The ratios differ, so they are **not** the same direction.
- b) Dot product: (−6)(−3) + (−8)(−2) = 18 + 16 = 34. Lengths: ‖−∇f‖ = 10 and ‖(−3, −2)‖ = √13 ≈ 3.606. cos φ = 34 ÷ (10 × 3.606) = 34 ÷ 36.06 ≈ 0.943, so φ ≈ **19°**. The steepest way down misses the bottom. The gradient says which way is down from here, not where the bottom is: the contours are stretched ellipses, not circles.

**8. Spot the mistake.** With η = 0.6 the point is (3 − 3.6, 2 − 4.8) = (−0.6, −2.8), and the height is 0.36 + 2 × 7.84 = 0.36 + 15.68 = **16.04**. Check with f(η): 17 − 60 + 164 × 0.36 = 17 − 60 + 59.04 = 16.04. That is barely below 17. The mistake is "a bigger step means faster learning". A step near the limit overshoots so far that it lands at almost the height it started from; past the limit it goes uphill (η = 1 gave 81). The best step here is 0.305, half the limit, which reaches about 1.76.

</details>
