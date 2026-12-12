# Episode 11 practice: Where Gradient Descent Gets Stuck

**You need:** a pencil, paper and about 20 minutes. A calculator helps for problems 3 and 8.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/eEh0VeqEbX4) · [the episode on one page](summary.md)

Same methods as the video, new numbers. Work in order, easy to hard, and write each answer before you open the Answers at the bottom.

**The tools from the episode**
- Gradient descent stops where the slope is zero, and that is not always a bottom.
- A step is η × slope, taken downhill.
- A slope written as a product of pieces is zero as soon as any one piece is zero.
- The global minimum is the lowest point of all; a local minimum is a valley that is only the lowest in its own neighborhood.

This sheet uses a steeper saddle than the video: the loss z₁² − 2z₂², with slopes 2z₁ and −4z₂.

## Problems

**1. Read the slopes.** On the saddle z₁² − 2z₂², what are the two slopes at (3, 1)? At (0.5, 0)? At (0, 0)? At (0, 0), is this a valley?

**2. Two steps down the saddle.** Take η = 0.25 and start at (1, 0.01). What does one step do to z₁, and what does it do to z₂? Write the two factors. Then find (z₁, z₂) and the loss z₁² − 2z₂² at the start, after step 1 and after step 2.

**3. Predict first.** Now start at (1, 0.0001). In problem 2, z₂ was multiplied by the same factor each step. Before you calculate, guess: about how many steps until z₂ passes 1? (A hint for guessing: if z₂ doubles, how many doublings make it ten times bigger? Use 2 × 2 × 2 = 8 and 2 × 2 × 2 × 2 = 16.) Then check by doubling, and say how many steps it takes exactly.

**4. The flat stretch.** On a flat stretch the slope is 0.004 everywhere. With η = 0.05, how far does one step go? How many steps does a distance of 1 take? What if you halve η?

**5. Two valleys, the level places.** The loss is L(z) = 3z⁴ − 8z³ − 18z² + 135. Its slope is 12z³ − 24z² − 36z.

- (a) Factor the slope as 12z (z − 3)(z + 1). Where is the slope zero?
- (b) Find the loss at each of those places. Which is the deep valley, which is the hilltop, which is the shallow valley?

**6. Two walks.** Take η = 0.01. For each start, z = 0.5 and z = −0.5, find the slope using the factored form, which way is downhill, and where one step lands. Then say which valley each walk ends in, and its loss.

**7. The wrong valley.** On the curve from problem 5, L(z) = 3z⁴ − 8z³ − 18z² + 135, with η = 0.01, start at z = −2. Find the slope, where one step lands, and which valley the walk will settle in. Name one thing you could change to reach loss 0 instead.

**8. Spot the mistake.** Ravi runs the saddle z₁² − 2z₂² with η = 0.25 from (1, 0.0001). He writes down the loss at some steps:

| Step | 0 | 1 | 2 | 3 | 4 | 6 | 9 |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Loss | 1.0000 | 0.2500 | 0.0625 | 0.0156 | 0.0039 | 0.0002 | −0.0052 |

> From step 4 the loss is within 0.01 of zero and has stopped changing much. Training is finished. I will stop here.

What does Ravi miss? Find z₂ at step 9 and at step 14, and the loss at step 14. What should he have checked?

<details>
<summary><strong>Answers</strong> (try the problems first)</summary>

**1.** The slopes are 2z₁ and −4z₂.

- At (3, 1): 2 × 3 = **6** and −4 × 1 = **−4**.
- At (0.5, 0): 2 × 0.5 = **1** and −4 × 0 = **0**. The z₂ slope is zero because z₂ = 0 is the ridge.
- At (0, 0): **0** and **0**. The ground is level in every direction, but it is not a valley: z₁² is a valley, and −2z₂² is a hill. It is a saddle.

**2.** For z₁: take η × 2z₁ = 0.25 × 2z₁ = 0.5 z₁ away, so z₁ is multiplied by 1 − 0.5 = **½**. For z₂: the slope is −4z₂, so we subtract 0.25 × (−4z₂) = −z₂, which adds z₂. z₂ is multiplied by 1 + 1 = **2**. (In general the factor on the hill is 1 + 4η, bigger than 1 for any η above zero.)

- Start (1, 0.01): loss = 1 − 2 × 0.0001 = **0.9998**.
- Step 1: (0.5, 0.02). Loss = 0.25 − 2 × 0.0004 = 0.25 − 0.0008 = **0.2492**.
- Step 2: (0.25, 0.04). Loss = 0.0625 − 2 × 0.0016 = 0.0625 − 0.0032 = **0.0593**.

**3.** z₂ doubles each step. Ten times bigger takes about 3.3 doublings (8 is not enough, 16 is too many), so every 3 or 4 steps z₂ gains a zero. From 0.0001 to 1 is four zeros, so a guess of about 4 × 3.3 ≈ **13**.

Check by doubling: 0.0001 × 2¹³ = 0.8192, which is still below 1. 0.0001 × 2¹⁴ = 1.6384, above 1. So z₂ passes 1 at step **14**.

**4.** One step = 0.05 × 0.004 = **0.0002**. A distance of 1 takes 1 ÷ 0.0002 = **5,000** steps. With η = 0.025, one step is 0.0001, so it takes **10,000** steps. Halving η doubles the wait. That is the cost Episode 9 warned about: "a smaller learning rate is always safer" is a myth.

**5.**

(a) 12z³ − 24z² − 36z = 12z (z² − 2z − 3) = 12z (z − 3)(z + 1). A product is zero when any piece is zero: z = **0**, z = **3** or z = **−1**.

(b)

- z = −1: 3 × 1 = 3; −8 × (−1) = +8; −18 × 1 = −18; 3 + 8 − 18 = −7; −7 + 135 = **128**.
- z = 0: every term with a z disappears, so the loss is **135**.
- z = 3: 3 × 81 = 243; 8 × 27 = 216; 18 × 9 = 162; 243 − 216 − 162 = −135; −135 + 135 = **0**.

Loss 0 at z = 3 is the deep valley (global minimum). Loss 135 at z = 0 is the hilltop. Loss 128 at z = −1 is the shallow valley (local minimum). The slope is zero at all three, so only the heights tell them apart.

**6.**

- Start z = 0.5: 12z = 6; z − 3 = −2.5; z + 1 = 1.5. 6 × (−2.5) = −15; −15 × 1.5 = **−22.5**. Negative slope, so downhill is to the right. The step is 0.01 × 22.5 = 0.225, so it lands at 0.5 + 0.225 = **0.725**. The walk settles at z = 3, loss **0**.
- Start z = −0.5: 12z = −6; z − 3 = −3.5; z + 1 = 0.5. (−6) × (−3.5) = 21; 21 × 0.5 = **10.5**. Positive slope, so downhill is to the left. The step is 0.105, so it lands at −0.5 − 0.105 = **−0.605**. The walk settles at z = −1, loss **128**.

The two starts are a distance of 1 apart, and the hilltop at 0 sits between them. Nothing in the rule knows the other valley exists.

**7.** At z = −2: 12z = −24; z − 3 = −5; z + 1 = −1. (−24) × (−5) = 120; 120 × (−1) = **−120**. Negative slope, so downhill is to the right. The step is 0.01 × 120 = 1.2, so it lands at −2 + 1.2 = **−0.8**. That is just right of the shallow valley at −1, and the walk settles at z = −1, loss **128**. To reach loss 0 you could start somewhere to the right of the hilltop (like 0.5), or use a bigger step that happens to jump the hilltop (luck, not a plan), or use something that carries you over the hilltop, which is the next episode's idea. Whether it carries you to the right valley is another question.

**8.** Ravi reads a flat loss curve as finished. The loss is flat because z₁² has shrunk to almost nothing and z₂ is still tiny, but z₂ never stopped doubling. At step 9, z₂ = 0.0001 × 2⁹ = **0.0512**, and 2 × 0.0512² = 0.0052, so the loss is −0.0052. At step 14, z₂ = **1.6384** and the loss is about −2 × 1.6384² ≈ **−5.37**, since z₁² is almost nothing by then. This toy landscape has no floor, so read the number as height; a real loss cannot go below zero. He should have checked whether the knobs are still moving: a flat curve says the steps have stopped helping, not why.

</details>
