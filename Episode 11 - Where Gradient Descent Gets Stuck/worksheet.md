# Episode 11 practice: Where Gradient Descent Gets Stuck

**You need:** a pencil and paper. A calculator helps for problems 3 and 8. **Time:** the core problems (1 to 5) take about 20 minutes, and the stretch problems (6 to 8) about 15 more. Problems 9 and 10 are optional.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/eEh0VeqEbX4) · [the episode on one page](summary.md)

Same methods as the video, new numbers. The problems start easy and get harder. Write your answer down before you check the answers at the bottom. Read Problem 0 first: it is worked in full. Problem 1 is half worked, so you finish it. Stuck? Each problem has a hint under it.

## Before you start

- Gradient descent stops where the slope is zero, and that is not always a bottom.
- A step is η × slope, taken downhill.
- A slope written as a product of pieces is zero as soon as any one piece is zero.
- The global minimum is the lowest point of all; a local minimum is a valley that is only the lowest in its own neighborhood.

This sheet uses a steeper saddle than the video: the loss z₁² − 2z₂², with slopes 2z₁ and −4z₂.

## Problem 0: worked for you

**The question.** The episode's saddle is z₁² − z₂², with slopes 2z₁ and −2z₂. Take η = 0.25 and start at (1, 0.001). How does each knob change per step, and how many steps until z₂ passes 1? (Numbers from the episode.)

**Step 1: the factors.** For z₁ we subtract 0.25 × 2z₁ = 0.5z₁, so z₁ is multiplied by 1 − 0.5 = **½**. For z₂ the slope is −2z₂, so subtracting 0.25 × (−2z₂) adds 0.5z₂, and z₂ is multiplied by 1 + 0.5 = **1.5**.

**Step 2: the first steps.** (1, 0.001) becomes (0.5, 0.0015), then (0.25, 0.00225).

**Step 3: how fast does z₂ grow?** Six steps multiply z₂ by 1.5⁶ = 11.4, about one more zero. So z₂ gains a zero about every 6 steps.

**Step 4: how many zeros?** From 0.001 to 1 is three zeros, so 3 × 6 = **18 steps**. Check: 0.001 × 1.5¹⁷ = 0.985 is still below 1, and 0.001 × 1.5¹⁸ = 1.478 is above. So z₂ first passes 1 at step 18.

## Problems

### Core: problems 1 to 5 (about 20 minutes)

**1. Read the slopes.** Half worked: the first point is done for you. On the saddle z₁² − 2z₂², the slopes are 2z₁ and −4z₂. What are the two slopes at (3, 1)? At (0.5, 0)? At (0, 0)? At (0, 0), is this a valley?

*Done for you:* at (3, 1) the slopes are 2 × 3 = 6 and −4 × 1 = −4.

*Your turn:* do (0.5, 0) and (0, 0). Then decide whether the flat ground at (0, 0) is a valley.

> **Hint.** Put each point into the two slopes. For the last part, ask whether the ground curves up in both directions.

In code: [notebook Step 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb).

**2. Two steps down the saddle.** Take η = 0.25 and start at (1, 0.01). What does one step do to z₁, and what does it do to z₂? Write the two factors. Then find (z₁, z₂) and the loss z₁² − 2z₂² at the start, after step 1 and after step 2.

> **Hint.** Each knob is multiplied by its own factor: 1 minus η times the slope's coefficient. For z₂ the slope has a minus sign, so watch the sign.

In code: [notebook Step 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb), [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb).

**3. Predict first.** Now start at (1, 0.0001). In problem 2, z₂ was multiplied by the same factor each step. Before you calculate, guess: about how many steps until z₂ passes 1? (A hint for guessing: if z₂ doubles, how many doublings make it ten times bigger? Use 2 × 2 × 2 = 8 and 2 × 2 × 2 × 2 = 16.) Then check by doubling, and say how many steps it takes exactly.

> **Hint.** Each doubling is ×2, and ×10 takes about 3 doublings. Count how many tens you need to go from 0.0001 to 1.

Check it live: [Mission 2, "The escape step"](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#saddle&m=2). In code: [notebook Step 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb).

**4. The flat stretch.** On a flat stretch the slope is 0.004 everywhere. With η = 0.05, how far does one step go? How many steps does a distance of 1 take? What if you halve η?

> **Hint.** A step is η × slope. Distance ÷ step = number of steps. Halving η halves the step.

Check it live: [Mission 3, "Halve the learning rate"](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#flat-stretch&m=3). In code: [notebook Step 9](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb).

**5. Two valleys, the level places.** The loss is L(z) = 3z⁴ − 8z³ − 18z² + 135. Its slope is 12z³ − 24z² − 36z.

- a) Factor the slope as 12z (z − 3)(z + 1). Where is the slope zero?
- b) Find the loss at each of those places. Which is the deep valley, which is the hilltop, which is the shallow valley?

> **Hint.** A product is zero when any piece is zero, so set each piece of 12z(z − 3)(z + 1) to zero. Then put each z into L.

In code: [notebook Step 11](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb), [notebook Step 12](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb).

### Stretch: problems 6 to 8 (about 15 more minutes)

**6. Two walks.** Take η = 0.01. For each start, z = 0.5 and z = −0.5, find the slope using the factored form, which way is downhill, and where one step lands. Then say which valley each walk ends in, and its loss.

> **Hint.** Use the factored form: multiply the three pieces at the start point. A positive slope means downhill is to the left.

Check it live: [Mission 1, "Which valley?"](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#two-valleys&m=1). In code: [notebook Step 13](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb), [notebook Step 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb).

**7. The wrong valley.** On the curve from problem 5, L(z) = 3z⁴ − 8z³ − 18z² + 135, with η = 0.01, start at z = −2. Find the slope, where one step lands, and which valley the walk will settle in. Name one thing you could change to reach loss 0 instead.

> **Hint.** Same method from z = −2: the slope, then the step, then which side of the hilltop you end up on. What kind of change could carry the walker across?

Check it live: [Mission 4, "Jump the hilltop by luck"](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#two-valleys&m=4). In code: [notebook Step 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb), [notebook Step 15](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb).

**8. Spot the mistake.** Ravi runs the saddle z₁² − 2z₂² with η = 0.25 from (1, 0.0001). He writes down the loss at some steps:

| Step | 0 | 1 | 2 | 3 | 4 | 6 | 9 |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Loss | 1.0000 | 0.2500 | 0.0625 | 0.0156 | 0.0039 | 0.0002 | −0.0052 |

> From step 4 the loss is within 0.01 of zero and has stopped changing much. Training is finished. I will stop here.

What does Ravi miss? Find z₂ at step 9 and at step 14, and the loss at step 14. What should he have checked?

> **Hint.** What does a flat loss say about the steps, and what does it not say about the knobs? Work out z₂ = 0.0001 × 2ᵏ at steps 9 and 14.

Check it live: [Mission 1, "Does it look finished?"](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#saddle&m=1). In code: [notebook Step 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb).

### From earlier

**9. A valley with κ = 4 (from Episode 9).** The valley is f(z) = 4z² (κ = 4).
- a) For which η does the walk settle?
- b) Is η = 0.3 safe? Find its factor.
- c) From z = 1, find z after steps 1, 2 and 3.

> **Hint.** The factor is 1 − 2ηκ, and the walk settles when 0 < η < 1/κ.

### For professionals (optional)

**10. How long before a saddle lets go?** On a saddle, z₂ is multiplied by 1.5 each step (η = 0.25). A run starts with a nudge of 10⁻⁶ off the ridge, and the loss looks flat while z₂ grows.
- a) About how many steps is that, at about 6 steps per zero gained?
- b) Find the exact first step at which z₂ passes 1. (ln 10⁶ = 13.82 and ln 1.5 = 0.405.)
- c) Besides the loss, what would you log to catch a run like this?

> **Hint.** z₂ after k steps is 10⁻⁶ × 1.5ᵏ. You need 1.5ᵏ to reach 10⁶.

Check it live: [Mission 6, "A nudge of one millionth"](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#saddle&m=6). In code: [notebook Step 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb).

## Answers

**1. Read the slopes.**
The slopes are 2z₁ and −4z₂.

- At (3, 1): 2 × 3 = **6** and −4 × 1 = **−4**.
- At (0.5, 0): 2 × 0.5 = **1** and −4 × 0 = **0**. The z₂ slope is zero because z₂ = 0 is the ridge.
- At (0, 0): **0** and **0**. The ground is level in every direction, but it is not a valley: z₁² is a valley, and −2z₂² is a hill. It is a saddle.

**2. Two steps down the saddle.**
For z₁: take η × 2z₁ = 0.25 × 2z₁ = 0.5 z₁ away, so z₁ is multiplied by 1 − 0.5 = **½**. For z₂: the slope is −4z₂, so we subtract 0.25 × (−4z₂) = −z₂, which adds z₂. z₂ is multiplied by 1 + 1 = **2**. (In general the factor on the hill is 1 + 4η, bigger than 1 for any η above zero.)

- Start (1, 0.01): loss = 1 − 2 × 0.0001 = **0.9998**.
- Step 1: (0.5, 0.02). Loss = 0.25 − 2 × 0.0004 = 0.25 − 0.0008 = **0.2492**.
- Step 2: (0.25, 0.04). Loss = 0.0625 − 2 × 0.0016 = 0.0625 − 0.0032 = **0.0593**.

**3. Predict first.**
**Common wrong guess:** thousands of steps, since 0.0001 is so small. **The belief behind it:** growth adds a fixed amount each step. Here it multiplies, so a tiny start catches up fast. z₂ doubles each step. Ten times bigger takes about 3.3 doublings (8 is not enough, 16 is too many), so every 3 or 4 steps z₂ gains a zero. From 0.0001 to 1 is four zeros, so a guess of about 4 × 3.3 ≈ **13**.

Check by doubling: 0.0001 × 2¹³ = 0.8192, which is still below 1. 0.0001 × 2¹⁴ = 1.6384, above 1. So z₂ passes 1 at step **14**.

**4. The flat stretch.**
One step = 0.05 × 0.004 = **0.0002**. A distance of 1 takes 1 ÷ 0.0002 = **5,000** steps. With η = 0.025, one step is 0.0001, so it takes **10,000** steps. Halving η doubles the wait. That is the cost Episode 9 warned about: "a smaller learning rate is always safer" is a myth.

**5. Two valleys, the level places.**
- a) 12z³ − 24z² − 36z = 12z (z² − 2z − 3) = 12z (z − 3)(z + 1). A product is zero when any piece is zero: z = **0**, z = **3** or z = **−1**.

(b)

- z = −1: 3 × 1 = 3; −8 × (−1) = +8; −18 × 1 = −18; 3 + 8 − 18 = −7; −7 + 135 = **128**.
- z = 0: every term with a z disappears, so the loss is **135**.
- z = 3: 3 × 81 = 243; 8 × 27 = 216; 18 × 9 = 162; 243 − 216 − 162 = −135; −135 + 135 = **0**.

Loss 0 at z = 3 is the deep valley (global minimum). Loss 135 at z = 0 is the hilltop. Loss 128 at z = −1 is the shallow valley (local minimum). The slope is zero at all three, so only the heights tell them apart.

**6. Two walks.**
- Start z = 0.5: 12z = 6; z − 3 = −2.5; z + 1 = 1.5. 6 × (−2.5) = −15; −15 × 1.5 = **−22.5**. Negative slope, so downhill is to the right. The step is 0.01 × 22.5 = 0.225, so it lands at 0.5 + 0.225 = **0.725**. The walk settles at z = 3, loss **0**.
- Start z = −0.5: 12z = −6; z − 3 = −3.5; z + 1 = 0.5. (−6) × (−3.5) = 21; 21 × 0.5 = **10.5**. Positive slope, so downhill is to the left. The step is 0.105, so it lands at −0.5 − 0.105 = **−0.605**. The walk settles at z = −1, loss **128**.

The two starts are a distance of 1 apart, and the hilltop at 0 sits between them. Nothing in the rule knows the other valley exists.

**7. The wrong valley.**
At z = −2: 12z = −24; z − 3 = −5; z + 1 = −1. (−24) × (−5) = 120; 120 × (−1) = **−120**. Negative slope, so downhill is to the right. The step is 0.01 × 120 = 1.2, so it lands at −2 + 1.2 = **−0.8**. That is just right of the shallow valley at −1, and the walk settles at z = −1, loss **128**. To reach loss 0 you could start somewhere to the right of the hilltop (like 0.5), or use a bigger step that happens to jump the hilltop (luck, not a plan), or use something that carries you over the hilltop, which is the next episode's idea. Whether it carries you to the right valley is another question.

**8. Spot the mistake.**
Ravi reads a flat loss curve as finished. The loss is flat because z₁² has shrunk to almost nothing and z₂ is still tiny, but z₂ never stopped doubling. At step 9, z₂ = 0.0001 × 2⁹ = **0.0512**, and 2 × 0.0512² = 0.0052, so the loss is −0.0052. At step 14, z₂ = **1.6384** and the loss is about −2 × 1.6384² ≈ **−5.37**, since z₁² is almost nothing by then. This toy landscape has no floor, so read the number as height; a real loss cannot go below zero. He should have checked whether the knobs are still moving: a flat curve says the steps have stopped helping, not why.

**9. A valley with κ = 4 (from Episode 9).**
- a) 0 < η < 1/κ = **1/4**.
- b) The factor is 1 − 2 × 0.3 × 4 = 1 − 2.4 = **−1.4**. Its size is above 1 (and 0.3 is above 0.25), so it is **not** safe.
- c) z = **−1.4**, then **1.96**, then **−2.744**. It hops from side to side and each hop is 1.4 times bigger: it blows up.

**10. How long before a saddle lets go?**
- a) Six zeros to gain, at about 6 steps each: about **36** steps.
- b) 1.5ᵏ = 10⁶ gives k = 13.82 ÷ 0.405 ≈ 34.1, so the first whole step above is **35**. (The episode's saddle needs 18 steps from a nudge of 10⁻³, and a smaller nudge only delays the escape.)
- c) How far the knobs move each step, or the knobs themselves. A flat loss with growing knobs is the warning sign.
