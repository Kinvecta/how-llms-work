# Part II review: Episodes 7 to 13, mixed

Nine problems, one from each kind of skill in Part II, in a mixed order. Each one has a hint and a worked answer. Do them in about 35 minutes, with a pencil and a calculator. If one is hard, the answer names the episode to go back to.

If you have not done Part I yet, start with the [Part I review](review-part-1.md) and the [Part I challenge](interactive/part-1-challenge.html).

## Problems

**1. The factor.** The valley is f(z) = 3z² (κ = 3), η = 0.2, start z = 1. Find the factor and z after steps 1, 2 and 3. Does it settle?

> **Hint.** The factor is 1 − 2ηκ. The walk settles when 0 < η < 1/κ.

**2. Which set?** You have 1,000 labelled sentences. You keep 100 as the test set, then split the rest 80 to 20 into training and validation. How many are in each? Which set picks the learning rate, and which is read only once?

> **Hint.** Take the test set away first.

**3. Loss for numbers.** Three dots (1, 1), (2, 3), (3, 4) and the line W = 1.5, β = 0. Find the mean squared error.

> **Hint.** Errors first (dot minus line), then square, then average.

**4. The ball.** A flat stretch has a steady push of 1 (in ten-thousandths) and γ = 3/4. Find v after steps 1, 2 and 3 with exact fractions, and the top speed.

> **Hint.** v ← γ·v + push, starting at 0. The top speed is push ÷ (1 − γ).

**5. Mean or sum?** A loss is a mean over N = 4 terms, and η = 0.05 works. Someone rewrites it as a sum and keeps η = 0.05. What mean step size does that act like? What η on the sum matches the original?

> **Hint.** A step size η on the sum acts like N × η on the mean.

**6. Two roads.** A model gives two words the probabilities 0.5 and 0.2. Find the likelihood, then the loss by road 1 (log of the product, divided by N). Then find it by road 2 (mean of the surprisals). Then find the perplexity. (ln 2 = 0.693, ln 5 = 1.609, ln 10 = 2.303.)

> **Hint.** The likelihood is the product. The loss is −(1/N) ln of it. The perplexity is e<sup>loss</sup>.

**7. Stuck, or just slow?** The saddle is z₁² − 3z₂², so the slopes are 2z₁ and −6z₂. Take η = 0.1 and start at (1, 0.01). Find the factor for each knob, and the first step at which z₂ passes 1. (ln 100 = 4.605 and ln 1.6 = 0.470.)

> **Hint.** Each step multiplies z₂ by 1 + 6η. You need 0.01 × (factor)ᵏ above 1.

**8. The charge.** The data's loss for one knob is (z − 4)². Add the charge λz² with λ = 3. Where is the bottom? Is the model more likely to overfit or underfit as λ grows?

> **Hint.** Add the two slopes, set the sum to zero, and solve for z.

**9. Spot the mistake.** Sam works on the bowl f = z₁² + 4z₂², starting at (1, 0.1), with η = 0.3. After step 1 the height falls from 1.04 to 0.2384, and Sam says:

> η = 0.3 is a good learning rate.

Check the factors, then take steps 2 and 3. What went wrong?

> **Hint.** The factors are 1 − 2η for z₁ and 1 − 8η for z₂. Check each one's size.

## Answers

<details>
<summary><strong>Show the answers</strong> (try the problems first)</summary>

**1. The factor.**
1 − 2 × 0.2 × 3 = 1 − 1.2 = **−0.2**. From z = 1: **−0.2**, then **0.04**, then **−0.008**. It hops from side to side and shrinks. The rule: 1/κ = 1/3 ≈ 0.333, and 0.2 is between 0 and 0.333, so **it settles**. (Episode 9.)

**2. Which set?**
Test: **100**. The remaining 900 split 80 to 20: training **720**, validation **180**. Validation picks the learning rate (and the stopping step). The test set is read **once**, at the end. (Episode 13.)

**3. Loss for numbers.**
The line says 1.5, 3 and 4.5. The errors are −0.5, 0 and −0.5. The squares are 0.25, 0 and 0.25. The mean is 0.5 ÷ 3 = **1/6 ≈ 0.167**. (Episode 7.)

**4. The ball.**
Step 1: 3/4 × 0 + 1 = **1**. Step 2: 3/4 × 1 + 1 = **7/4**. Step 3: 3/4 × 7/4 + 1 = 21/16 + 1 = **37/16**. The top speed is 1 ÷ (1 − 3/4) = **4**, four times the walker's step. (Episode 12.)

**5. Mean or sum?**
Keeping 0.05 on the sum acts like 4 × 0.05 = **0.2** on the mean, four times what worked. To match the original, use η = 0.05 ÷ 4 = **0.0125** on the sum. (Episode 10.)

**6. Two roads.**
The likelihood is 0.5 × 0.2 = **0.1**. Road 1: −ln 0.1 = 2.303, divided by 2 gives **1.151**. Road 2: the surprisals are 0.693 and 1.609, and their mean is also **1.151**. The perplexity is e<sup>1.151</sup> = **3.16**. Check: 1 ÷ √0.1 = 3.16. (Episodes 7 and 8.)

**7. Stuck, or just slow?**
z₁ is multiplied by 1 − 2η = **0.8**. z₂ is multiplied by 1 + 6η = **1.6**. We need 0.01 × 1.6<sup>k</sup> > 1, so k > 4.605 ÷ 0.470 ≈ 9.8: the first step is **10**. Until then z₂ is small and the loss looks nearly flat; the knobs are still moving. (Episode 11.)

**8. The charge.**
The slope is 2(z − 4) + 2 × 3 z = 2z − 8 + 6z = 8z − 8 = 0, so z = **1**. This matches 4 ÷ (1 + λ) = 4 ÷ 4 = 1. A bigger λ pulls the bottom toward 0, so the model is more likely to **underfit** as λ grows, and to overfit when it is too small. (Episode 13.)

**9. Spot the mistake.**
The factors are 1 − 0.6 = 0.4 for z₁ and 1 − 2.4 = **−1.4** for z₂. Step 1: (0.4, −0.14), height 0.2384. Step 2: (0.16, 0.196), height 0.1793. Step 3: (0.064, −0.2744), height **0.3053**, which is up. The steep knob has a factor bigger than 1 in size, so it will blow up even though the first two steps went down. The limit is 1/κ = 1/4, and 0.3 is above it. Judge a learning rate by its factors, not by one step. (Episode 9, with Episode 11's lesson that a good-looking start is not finished.)

</details>
