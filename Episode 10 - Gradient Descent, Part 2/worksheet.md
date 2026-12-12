# Episode 10 practice: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches

**You need:** a pencil and paper. A calculator helps for the square roots in problems 5 and 6. **Time:** the core problems (1 to 5) take about 25 minutes, and the stretch problems (6 to 8) about 15 more. Problems 9 and 10 are optional.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/775cpR2pelw) · [the episode on one page](summary.md)

Same methods as the video, new numbers. The problems start easy and get harder. Write your answer down before you check the answers at the bottom. Read Problem 0 first: it is worked in full. Problem 1 is half worked, so you finish it. Stuck? Each problem has a hint under it.

## Before you start

- The model is ŷ = W·u + β. The error is the dot's height minus the line's height.
- For one dot, the slope for W is −2 × input × error, and the slope for β is −2 × error.
- The slope of an average is the average of the slopes, so the mean of the dots' slopes is the gradient of the mean loss. The gradient of the sum is exactly N times longer.
- The loss is reported as the average of the squared errors, whichever gradient you step with.
- For a mini-batch drawn at random (putting each dot back), the variance falls like 1/batch size. The typical miss is the square root of the variance.

## Problem 0: worked for you

**The question.** Three dots (1, 2), (2, 4), (3, 5) and line A: W = 2, β = 0. Find the slopes of each dot, the mean gradient and the sum gradient. Then take one step with η = 0.1 on the mean. (Numbers from the episode.)

**Step 1: the errors.** The line says 2, 4 and 6. The errors y − ŷ are 0, 0 and 5 − 6 = −1. Only dot 3 is missed.

**Step 2: dot 3's slopes.** For W: −2 × input × error = −2 × 3 × (−1) = **6**. For β: −2 × error = **2**. The other two dots have error 0, so their slopes are 0.

**Step 3: mean and sum.** The mean gradient is (6 ÷ 3, 2 ÷ 3) = **(2, 2/3)**. The sum gradient is (6, 2), exactly 3 times longer.

**Step 4: one step on the mean, η = 0.1.** W = 2 − 0.1 × 2 = **1.8**. β = 0 − 0.1 × 2/3 ≈ **−0.067**.

**Step 5: the new loss.** The new line misses by 0.267, 0.467 and −0.333. The squares are 0.071, 0.218 and 0.111, and their mean is **0.133**. Down from 1/3.

## Problems

### Core: problems 1 to 5 (about 25 minutes)

**1. One dot.** Half worked: the first step is done for you. A dot sits at (2, 5). The line is W = 1, β = 1.
- a) What is the line's height at input 2? *Done for you:* W × 2 + β = 1 × 2 + 1 = 3.
- b) What is the error (the dot's height minus the line's height)?
- c) What are the dot's slopes for W and for β? *Done for you:* the slope for W is −2 × input × error = −2 × 2 × error. *Your turn:* put in your error, then find the slope for β, which is −2 × error.

> **Hint.** Line height = W × input + β. Error = dot minus line. Then the slopes: −2 × input × error for W, and −2 × error for β.

In code: [notebook Step 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb).

**2. Two dots, mean and sum.** The two dots are (1, 2) and (3, 4). The line is W = 1, β = 0.

- a) Find each dot's error, and the loss (the average of the squared errors).
- b) Find each dot's slope for W and for β.
- c) Find the mean gradient and the sum gradient. How do they compare?

> **Hint.** Do dot 1 and dot 2 separately. The mean gradient is the average of the two dots' slopes; the sum gradient is their total.

In code: [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb).

**3. One step on the mean.** From the line W = 1, β = 0, take one step with η = 0.1 using the mean gradient from problem 2. Find the new W and β, the two new errors, and the new loss.

> **Hint.** New W = old W − η × (mean slope for W), and the same for β. Then recompute both errors with the new line.

Check it live: [Mission 1, "One calm step"](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=1). In code: [notebook Step 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb).

**4. One step on the sum.** Start again from W = 1, β = 0. Take one step with η = 0.1 using the sum gradient. Find the new W and β, the two new errors, and the new loss (still the average of the squared errors). Compare with problem 3. Then go back to W = 1, β = 0 once more and take one step on the mean with η = 0.2. What do you notice?

> **Hint.** Same recipe as problem 3, with the sum gradient in place of the mean. Before you compare, ask how many times longer the sum gradient is here.

Check it live: [Mission 4, "The rule: N times"](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=4). In code: [notebook Step 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb).

**5. The typical miss, batch of one.** Four dots have W slopes 1, 3, 5 and 7. What is the full gradient (the average)? If you draw one slope at random, what is the variance (the average squared distance from the average)? What is the typical miss (the square root of the variance)?

> **Hint.** Average the four slopes first. The variance is the average squared distance from that average.

Check it live: [Mission 2, "The cost: variance"](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=2). In code: [notebook Step 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb).

### Stretch: problems 6 to 8 (about 15 more minutes)

**6. Predict first.** Same four slopes, 1, 3, 5, 7. Now each step uses a random batch of 4 draws (put each dot back after drawing it). Before you calculate, guess: compared with a batch of one, will the typical miss be about the same, half, a quarter, or a tenth? Then use the rule that the variance falls like 1/batch size to check your guess.

> **Hint.** Guess first. Then work on the variance (problem 5 gave 5), and only at the end turn it back into a typical miss.

Check it live: [Mission 5, "100 times the work"](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=5). In code: [notebook Step 16](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb), [notebook Step 18](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb).

**7. Every pair.** Same four slopes. Draw two at random, putting the dot back, so there are 4 × 4 = 16 equally likely pairs. Take the average of each pair.

- a) Make a table: for each possible pair average, how many of the 16 pairs give it?
- b) Check that the mean of the pair averages is still 4.
- c) Find the variance of the pair average from the table. Does it match the rule from problem 6?

> **Hint.** List all 16 pairs (put each dot back), average each pair, and count how many pairs give each average. The counts add up to 16.

Check it live: [Mission 3, "Two per batch"](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=3). In code: [notebook Step 15](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb).

**8. Spot the mistake.** A tutorial has 5 dots, and each dot's penalty is the same, 10z². The tutorial averages the five penalties, so its loss is 10z², and it says: "A step size of η = 0.05 works wonderfully." Tess copies η = 0.05, but her code adds up the five penalties instead of averaging them. She writes:

> Same η, same valley, so the walk will be the same. The tutorial's η works.

Find the valley Tess is really walking in. Using Episode 9's factor 1 − 2ηκ, find the factor for the tutorial's valley and for Tess's valley, and the first three steps of each from z = 1. What went wrong?

> **Hint.** Add five copies of 10z² to find Tess's valley. Then use the factor 1 − 2ηκ for each valley.

Check it live: [Mission 3, "Why did it explode?"](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=3), [Mission 5, "More data, smaller limit"](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=5). In code: [notebook Step 10](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb).

### From earlier

**9. A walk in a valley (from Episode 9).** Take the valley f(z) = z² (κ = 1) with η = 0.3, starting at z = 2.
- a) What is the factor?
- b) What is z after steps 1, 2 and 3?
- c) Does it settle? Check the rule 0 < η < 1/κ.

> **Hint.** The factor is 1 − 2ηκ. Each step multiplies z by it.

### For professionals (optional)

**10. Moving a learning rate from a mean to a sum.** Your training code averages the loss over a batch of 32 sequences of 1,000 tokens each, and η = 0.001 works well. A colleague rewrites it to sum over all the terms instead.
- a) How many terms are summed?
- b) What η on the sum acts like η = 0.001 on the mean?
- c) If the colleague keeps η = 0.001 on the sum, what does that act like on the mean?

> **Hint.** A step size η on the sum acts like N × η on the mean.

## Answers

**1. One dot.**
The line says 1 × 2 + 1 = **3**. The dot is at 5, so the error is 5 − 3 = **2**. The slope for W is −2 × 2 × 2 = **−8**. The slope for β is −2 × 2 = **−4**.

**2. Two dots, mean and sum.**
- a) Dot 1: the line says 1 × 1 + 0 = 1, the dot is at 2, so the error is **1**. Dot 2: the line says 3, the dot is at 4, so the error is **1**. The loss is (1² + 1²)/2 = **1**.
- b) Dot 1: W slope = −2 × 1 × 1 = **−2**, β slope = −2 × 1 = **−2**. Dot 2: W slope = −2 × 3 × 1 = **−6**, β slope = −2 × 1 = **−2**.
- c) Mean: W = (−2 − 6)/2 = **−4**, β = (−2 − 2)/2 = **−2**. Sum: W = **−8**, β = **−4**. Same direction, and the sum is exactly 2 times longer, because there are 2 dots.

**3. One step on the mean.**
New W = 1 − 0.1 × (−4) = 1 + 0.4 = **1.4**. New β = 0 − 0.1 × (−2) = **0.2**. The line's heights: 1.4 × 1 + 0.2 = 1.6 and 1.4 × 3 + 0.2 = 4.4. Errors: 2 − 1.6 = **0.4** and 4 − 4.4 = **−0.4**. Loss = (0.16 + 0.16)/2 = **0.16**, down from 1. A calm step.

**4. One step on the sum.**
New W = 1 − 0.1 × (−8) = 1 + 0.8 = **1.8**. New β = 0 − 0.1 × (−4) = **0.4**. The line's heights: 1.8 + 0.4 = 2.2 and 5.4 + 0.4 = 5.8. Errors: 2 − 2.2 = **−0.2** and 4 − 5.8 = **−1.8**. Loss = (0.04 + 3.24)/2 = **1.64**, up from 1. The sum flew over the valley: the line is now too high on both dots, and the loss is bigger than before.

One step on the mean with η = 0.2: W = 1 − 0.2 × (−4) = **1.8** and β = 0 − 0.2 × (−2) = **0.4**. Exactly the same line as the sum step. Adding multiplies every slope by N = 2, so η = 0.1 on the sum is the same step as 2 × 0.1 = **0.2 on the mean**. The same η that gave a calm step on the mean is too big on the sum.

**5. The typical miss, batch of one.**
The full gradient is (1 + 3 + 5 + 7)/4 = 16/4 = **4**. The distances from 4 are 3, 1, 1, 3. Squared: 9, 1, 1, 9, which add up to 20. The variance is 20 ÷ 4 = **5**. The typical miss is √5 ≈ **2.24**.

**6. Predict first.**
**Common wrong guess:** a quarter. **The belief behind it:** four times the dots buys four times the precision. The variance does fall to a quarter, but the typical miss is its square root, so it only halves. The variance of a batch of 4 is 5 ÷ 4 = **1.25**. The typical miss is √1.25 ≈ **1.12**, exactly half of 2.24. Four times the dots buys only twice the precision, the same story as the episode's 100× the work for 10× the precision.

**7. Every pair.**
- a) The pair averages and how many pairs give each:

| Pair average | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Number of pairs | 1 | 2 | 3 | 4 | 3 | 2 | 1 |

For example, an average of 4 comes from (1, 7), (7, 1), (3, 5), (5, 3). The counts add to 16.

- b) (1×1 + 2×2 + 3×3 + 4×4 + 5×3 + 6×2 + 7×1)/16 = (1 + 4 + 9 + 16 + 15 + 12 + 7)/16 = 64/16 = **4**. Still unbiased.
- c) Squared distances from 4: 9, 4, 1, 0, 1, 4, 9. Weighted by the counts: 1 × 9 + 2 × 4 + 3 × 1 + 4 × 0 + 3 × 1 + 2 × 4 + 1 × 9 = 9 + 8 + 3 + 0 + 3 + 8 + 9 = 40. The variance is 40 ÷ 16 = **2.5**. That is 5 ÷ 2: half the variance of a batch of one, as the rule says.

**8. Spot the mistake.**
Tess's valley is the sum of 5 copies of 10z², which is **50z²**, so κ = 50. The tutorial's valley is 10z², κ = 10.

- Tutorial: factor = 1 − 2 × 0.05 × 10 = 1 − 1 = **0**. From z = 1: 0, 0, 0. It lands at the bottom in one step.
- Tess: factor = 1 − 2 × 0.05 × 50 = 1 − 5 = **−4**. From z = 1: **−4, 16, −64**. It blows up, each step four times farther out.

Tess's safe limit is 1/50 = 0.02, and 0.05 is far above it. The rule: η on the sum acts like N × η on the mean, and here N = 5, so 0.05 on the sum acts like 0.25 on the mean (past the mean's limit of 1/κ = 1/10). The mistake is reusing a learning rate without checking whether the loss is a mean or a sum.

**9. A walk in a valley (from Episode 9).**
- a) 1 − 2 × 0.3 × 1 = 1 − 0.6 = **0.4**.
- b) 2 × 0.4 = **0.8**, then 0.8 × 0.4 = **0.32**, then 0.32 × 0.4 = **0.128**.
- c) Yes. 1/κ = 1 and 0.3 is between 0 and 1, so it slides in from one side.

**10. Moving a learning rate from a mean to a sum.**
- a) 32 × 1,000 = **32,000** terms.
- b) The sum gradient is N times the mean gradient, so use η = 0.001 ÷ 32,000 = **3.125 × 10⁻⁸**.
- c) 32,000 × 0.001 = **32** on the mean. That is thousands of times past a rate that worked (and past any safe limit like the 0.18 in the episode), so the run explodes. Always check whether a loss is a mean or a sum before you reuse a learning rate.
