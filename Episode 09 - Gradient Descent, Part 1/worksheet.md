# Episode 9 practice: Gradient Descent, Part 1: The Learning Rate, by Hand

**You need:** a pencil, paper and about 20 minutes. A calculator helps with problem 7.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/9H0EDfR4wFo) · [the episode on one page](summary.md)

Same methods as the video, new numbers. Work in order, easy to hard, and write each answer before you open the Answers at the bottom.

**The tools from the episode**
- In the valley f(z) = κz², the slope is 2κz, so one step multiplies z by the factor **1 − 2ηκ**.
- The walk settles exactly when 0 < η < 1/κ, and lands in one step at η = 1/(2κ).
- On a bowl with two knobs, each knob gets its own factor. This sheet's bowl is f = z₁² + 3z₂²: the gradient is (2z₁, 6z₂), so the factors are 1 − 2η and 1 − 6η.

## Problems

**1. Slide in.** Take the valley f(z) = z² (so κ = 1) with η = 0.2, starting at z = 2. What is the factor? What is z after steps 1, 2 and 3?

**2. Hop and shrink.** Take the valley f(z) = 5z² (κ = 5) with η = 0.15, starting at z = 4. What is the factor? What is z after steps 1, 2 and 3? Does it settle? Check your answer against the rule 0 < η < 1/κ.

**3. The zones.** Take the valley f(z) = 2z² (κ = 2).

- (a) What is the settling range for η, and which η lands in one step?
- (b) For each of η = 0.1, 0.25, 0.4, 0.5 and 0.6, find the factor and say what happens: slides in, lands in one step, hops and shrinks, bounces forever, or blows up.

**4. Predict first.** In the valley f(z) = z² (κ = 1), start at z = 1 and count the steps to get within 0.01 of the bottom. Before you calculate, guess: which is faster, η = 0.4 or η = 0.6? Write your guess down. Then find the factor for each and count the steps for both.

**5. Two knobs.** Take the bowl f = z₁² + 3z₂², start (1, 1), so the height is 1 + 3 = 4. With η = 0.1, find the two factors. Then find (z₁, z₂) and the height after step 1 and after step 2.

**6. The best repeated step.** On the same bowl f = z₁² + 3z₂², the best step to repeat makes both factors the same size, one the opposite sign of the other. Set 1 − 2η = −(1 − 6η) and solve for η. Then, from (1, 1), find the height after steps 1, 2 and 3. What does the height do each step?

**7. Spot the mistake.** Sam works on the bowl f = z₁² + 3z₂², starting at (1, 0.5), with η = 0.4. Sam writes:

> Step 1: z₁ = 1 − 0.4 × 2 = 0.2, z₂ = 0.5 − 0.4 × 3 = −0.7. The height fell from 1.75 to 1.51. It went down, so η = 0.4 is a good learning rate and I will use it.

Check Sam's step 1. Then take steps 2 and 3. What went wrong with Sam's reasoning?

<details>
<summary><strong>Answers</strong> (try the problems first)</summary>

**1.** The factor is 1 − 2 × 0.2 × 1 = 1 − 0.4 = **0.6**. Each step keeps 60% of the distance. From z = 2: step 1 gives 2 × 0.6 = **1.2**, step 2 gives 1.2 × 0.6 = **0.72**, step 3 gives 0.72 × 0.6 = **0.432**. It slides in from one side.

**2.** The factor is 1 − 2 × 0.15 × 5 = 1 − 1.5 = **−0.5**. From z = 4: step 1 gives 4 × (−0.5) = **−2**, step 2 gives **1**, step 3 gives **−0.5**. It hops from side to side, and each hop is half as big. It settles. Check: 1/κ = 1/5 = 0.2, and 0.15 is between 0 and 0.2. Yes.

**3.**

(a) κ = 2, so it settles for 0 < η < 1/2. It lands in one step at η = 1/(2κ) = 1/4 = 0.25.

(b) The factor is 1 − 2η × 2 = 1 − 4η.

- η = 0.1: 1 − 0.4 = **0.6**, slides in.
- η = 0.25: 1 − 1 = **0**, lands in one step.
- η = 0.4: 1 − 1.6 = **−0.6**, hops and shrinks (between 0.25 and 0.5).
- η = 0.5: 1 − 2 = **−1**, bounces forever.
- η = 0.6: 1 − 2.4 = **−1.4**, blows up (each hop is 1.4 times bigger).

**4.** Many people guess that 0.6 is slower, because it is bigger and bounces. Here is the check.

- η = 0.4: factor 1 − 0.8 = **0.2**. From z = 1: 0.2, then 0.04, then 0.008. Step 3 is the first one inside 0.01. **3 steps.**
- η = 0.6: factor 1 − 1.2 = **−0.2**. From z = 1: −0.2, then 0.04, then −0.008. Again step 3 is the first inside 0.01. **3 steps.**

They tie. The speed depends on the size of the factor, not its sign: 0.2 and −0.2 are the same size. The 0.6 walk hops from side to side, but it closes in just as fast.

**5.** The factors are 1 − 2η = 1 − 0.2 = **0.8** for z₁, and 1 − 6η = 1 − 0.6 = **0.4** for z₂.

- Step 1: (0.8, 0.4). Height = 0.8² + 3 × 0.4² = 0.64 + 3 × 0.16 = 0.64 + 0.48 = **1.12**.
- Step 2: (0.64, 0.16). Height = 0.64² + 3 × 0.16² = 0.4096 + 3 × 0.0256 = 0.4096 + 0.0768 = **0.4864**.

The height falls from 4 to 1.12 to 0.4864.

**6.** 1 − 2η = −1 + 6η, so 2 = 8η, so η = **1/4**. Then 1 − 2η = 1/2 and 1 − 6η = −1/2: both factors have size 1/2. From (1, 1), height 4:

- Step 1: (1/2, −1/2). Height = 1/4 + 3 × 1/4 = **1**.
- Step 2: (1/4, 1/4). Height = 1/16 + 3/16 = **1/4**.
- Step 3: (1/8, −1/8). Height = 1/64 + 3/64 = **1/16**.

The height divides by 4 every step (4, 1, 1/4, 1/16). Each knob's size halves, and the height uses squares, so it quarters.

**7.** Sam's step 1 is right: the height does fall from 1.75 to 1.51. (Check: start 1 + 3 × 0.25 = 1.75. After: 0.2² + 3 × 0.7² = 0.04 + 1.47 = 1.51.) The mistake is judging η by one step. The factors are 1 − 0.8 = 0.2 for z₁ and 1 − 2.4 = **−1.4** for z₂. The steep knob z₂ has a factor bigger than 1 in size, so it is going to blow up.

- Step 2: (0.04, 0.98). Height = 0.04² + 3 × 0.98² = 0.0016 + 2.8812 = **2.8828**. Up.
- Step 3: (0.008, −1.372). Height = 0.008² + 3 × 1.372² ≈ 0.0001 + 5.647 ≈ **5.65**. Up again.

One step can go down while the next ones go up. The limit here is 1/3, set by the steeper knob (κ = 3, so 1/κ = 1/3), and 0.4 is above it. Judge a learning rate by its factors, not by one step.

</details>
