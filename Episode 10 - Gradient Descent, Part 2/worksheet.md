# Episode 10 practice: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches

**You need:** a pencil, paper and about 20 minutes. A calculator helps for the square roots in problems 5 and 6.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/775cpR2pelw) · [the episode on one page](summary.md)

Same methods as the video, new numbers. Work in order, easy to hard, and write each answer before you open the Answers at the bottom.

**The tools from the episode**
- The model is ŷ = W·u + β. The error is the dot's height minus the line's height.
- For one dot, the slope for W is −2 × input × error, and the slope for β is −2 × error.
- The slope of an average is the average of the slopes, so the mean of the dots' slopes is the gradient of the mean loss. The gradient of the sum is exactly N times longer.
- The loss is reported as the average of the squared errors, whichever gradient you step with.
- For a mini-batch drawn at random (putting each dot back), the variance falls like 1/batch size. The typical miss is the square root of the variance.

## Problems

**1. One dot.** A dot sits at (2, 5). The line is W = 1, β = 1. What is the line's height at input 2? What is the error? What are the dot's slopes for W and for β?

**2. Two dots, mean and sum.** The two dots are (1, 2) and (3, 4). The line is W = 1, β = 0.

- (a) Find each dot's error, and the loss (the average of the squared errors).
- (b) Find each dot's slope for W and for β.
- (c) Find the mean gradient and the sum gradient. How do they compare?

**3. One step on the mean.** From the line W = 1, β = 0, take one step with η = 0.1 using the mean gradient from problem 2. Find the new W and β, the two new errors, and the new loss.

**4. One step on the sum.** Start again from W = 1, β = 0. Take one step with η = 0.1 using the sum gradient. Find the new W and β, the two new errors, and the new loss (still the average of the squared errors). Compare with problem 3. Then go back to W = 1, β = 0 once more and take one step on the mean with η = 0.2. What do you notice?

**5. The typical miss, batch of one.** Four dots have W slopes 1, 3, 5 and 7. What is the full gradient (the average)? If you draw one slope at random, what is the variance (the average squared distance from the average)? What is the typical miss (the square root of the variance)?

**6. Predict first.** Same four slopes, 1, 3, 5, 7. Now each step uses a random batch of 4 draws (put each dot back after drawing it). Before you calculate, guess: compared with a batch of one, will the typical miss be about the same, half, a quarter, or a tenth? Then use the rule that the variance falls like 1/batch size to check your guess.

**7. Every pair.** Same four slopes. Draw two at random, putting the dot back, so there are 4 × 4 = 16 equally likely pairs. Take the average of each pair.

- (a) Make a table: for each possible pair average, how many of the 16 pairs give it?
- (b) Check that the mean of the pair averages is still 4.
- (c) Find the variance of the pair average from the table. Does it match the rule from problem 6?

**8. Spot the mistake.** A tutorial has 5 dots, and each dot's penalty is the same, 10z². The tutorial averages the five penalties, so its loss is 10z², and it says: "A step size of η = 0.05 works wonderfully." Tess copies η = 0.05, but her code adds up the five penalties instead of averaging them. She writes:

> Same η, same valley, so the walk will be the same. The tutorial's η works.

Find the valley Tess is really walking in. Using Episode 9's factor 1 − 2ηκ, find the factor for the tutorial's valley and for Tess's valley, and the first three steps of each from z = 1. What went wrong?

<details>
<summary><strong>Answers</strong> (try the problems first)</summary>

**1.** The line says 1 × 2 + 1 = **3**. The dot is at 5, so the error is 5 − 3 = **2**. The slope for W is −2 × 2 × 2 = **−8**. The slope for β is −2 × 2 = **−4**.

**2.**

(a) Dot 1: the line says 1 × 1 + 0 = 1, the dot is at 2, so the error is **1**. Dot 2: the line says 3, the dot is at 4, so the error is **1**. The loss is (1² + 1²)/2 = **1**.

(b) Dot 1: W slope = −2 × 1 × 1 = **−2**, β slope = −2 × 1 = **−2**. Dot 2: W slope = −2 × 3 × 1 = **−6**, β slope = −2 × 1 = **−2**.

(c) Mean: W = (−2 − 6)/2 = **−4**, β = (−2 − 2)/2 = **−2**. Sum: W = **−8**, β = **−4**. Same direction, and the sum is exactly 2 times longer, because there are 2 dots.

**3.** New W = 1 − 0.1 × (−4) = 1 + 0.4 = **1.4**. New β = 0 − 0.1 × (−2) = **0.2**. The line's heights: 1.4 × 1 + 0.2 = 1.6 and 1.4 × 3 + 0.2 = 4.4. Errors: 2 − 1.6 = **0.4** and 4 − 4.4 = **−0.4**. Loss = (0.16 + 0.16)/2 = **0.16**, down from 1. A calm step.

**4.** New W = 1 − 0.1 × (−8) = 1 + 0.8 = **1.8**. New β = 0 − 0.1 × (−4) = **0.4**. The line's heights: 1.8 + 0.4 = 2.2 and 5.4 + 0.4 = 5.8. Errors: 2 − 2.2 = **−0.2** and 4 − 5.8 = **−1.8**. Loss = (0.04 + 3.24)/2 = **1.64**, up from 1. The sum flew over the valley: the line is now too high on both dots, and the loss is bigger than before.

One step on the mean with η = 0.2: W = 1 − 0.2 × (−4) = **1.8** and β = 0 − 0.2 × (−2) = **0.4**. Exactly the same line as the sum step. Adding multiplies every slope by N = 2, so η = 0.1 on the sum is the same step as 2 × 0.1 = **0.2 on the mean**. The same η that gave a calm step on the mean is too big on the sum.

**5.** The full gradient is (1 + 3 + 5 + 7)/4 = 16/4 = **4**. The distances from 4 are 3, 1, 1, 3. Squared: 9, 1, 1, 9, which add up to 20. The variance is 20 ÷ 4 = **5**. The typical miss is √5 ≈ **2.24**.

**6.** The variance of a batch of 4 is 5 ÷ 4 = **1.25**. The typical miss is √1.25 ≈ **1.12**, which is exactly half of 2.24. (The variance quarters, so the miss halves, because the miss is the square root.) Four times the dots buys only twice the precision, the same story as the episode's 100× the work for 10× the precision.

**7.**

(a) The pair averages and how many pairs give each:

| Pair average | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Number of pairs | 1 | 2 | 3 | 4 | 3 | 2 | 1 |

For example, an average of 4 comes from (1, 7), (7, 1), (3, 5), (5, 3). The counts add to 16.

(b) (1×1 + 2×2 + 3×3 + 4×4 + 5×3 + 6×2 + 7×1)/16 = (1 + 4 + 9 + 16 + 15 + 12 + 7)/16 = 64/16 = **4**. Still unbiased.

(c) Squared distances from 4: 9, 4, 1, 0, 1, 4, 9. Weighted by the counts: 1 × 9 + 2 × 4 + 3 × 1 + 4 × 0 + 3 × 1 + 2 × 4 + 1 × 9 = 9 + 8 + 3 + 0 + 3 + 8 + 9 = 40. The variance is 40 ÷ 16 = **2.5**. That is 5 ÷ 2: half the variance of a batch of one, as the rule says.

**8.** Tess's valley is the sum of 5 copies of 10z², which is **50z²**, so κ = 50. The tutorial's valley is 10z², κ = 10.

- Tutorial: factor = 1 − 2 × 0.05 × 10 = 1 − 1 = **0**. From z = 1: 0, 0, 0. It lands at the bottom in one step.
- Tess: factor = 1 − 2 × 0.05 × 50 = 1 − 5 = **−4**. From z = 1: **−4, 16, −64**. It blows up, each step four times farther out.

Tess's safe limit is 1/50 = 0.02, and 0.05 is far above it. The rule: η on the sum acts like N × η on the mean, and here N = 5, so 0.05 on the sum acts like 0.25 on the mean (past the mean's limit of 1/κ = 1/10). The mistake is reusing a learning rate without checking whether the loss is a mean or a sum.

</details>
