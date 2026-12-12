# Episode 12 practice: Momentum, by Hand

**You need:** a pencil and paper. No calculator needed if you keep fractions as fractions. **Time:** the core problems (1 to 5) take about 25 minutes, and the stretch problems (6 and 7) about 15 more. Problems 8 and 9 are optional.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/NdmZ15SWEsU) · [the episode on one page](summary.md)

Same methods as the video, new numbers. The problems start easy and get harder. Write your answer down before you check the answers at the bottom. Read Problem 0 first: it is worked in full. Problem 1 is half worked, so you finish it. Stuck? Each problem has a hint under it.

## Before you start

- The walker (plain gradient descent) steps by the push, η × slope, and forgets.
- The ball keeps a share γ of its last step. Its rule is two lines, with v starting at 0: **v ← γ·v + η × slope**, then **z ← z − v**.
- Under a steady push, v levels off at the top speed: **push ÷ (1 − γ)**.
- With γ = 0 the ball is the walker.

## Problem 0: worked for you

**The question.** A flat stretch has slope 0.001 everywhere. Take η = 0.1 and γ = 0.9. Find the push, v after steps 1, 2 and 3, and where v levels off. (Numbers from the episode. Count in ten-thousandths.)

**Step 1: the push.** η × slope = 0.1 × 0.001 = 0.0001, which is **1** ten-thousandth.

**Step 2: the rule.** v ← γ·v + push, starting from v = 0.

**Step 3: three steps.** Step 1: 0.9 × 0 + 1 = **1**. Step 2: 0.9 × 1 + 1 = **1.9**. Step 3: 0.9 × 1.9 + 1 = 1.71 + 1 = **2.71**.

**Step 4: top speed.** v levels off where the kept share, γv, plus the push gives v back: push ÷ (1 − γ) = 1 ÷ 0.1 = **10**, ten times the walker's step. Check: 0.9 × 10 + 1 = 10.

## Problems

### Core: problems 1 to 5 (about 25 minutes)

**1. The ball on a flat stretch.** Half worked: the push and the first two steps are done for you. The slope is 0.003 everywhere, η = 0.1 and γ = 0.5. What is the push? Count in ten-thousandths. Find v after steps 1, 2 and 3, first in ten-thousandths and then as decimals. Where does v level off?

*Done for you:* the push is 0.1 × 0.003 = 0.0003, which is 3 ten-thousandths. Step 1: 0.5 × 0 + 3 = 3. Step 2: 0.5 × 3 + 3 = 4.5.

*Your turn:* step 3, then the decimals, then where v levels off.

> **Hint.** Push = η × slope. Each step: keep γ of the old v, then add the push. Count in ten-thousandths so you avoid long decimals.

Check it live: [Mission 1, "The first three speeds"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=1), [Mission 4, "Check 1: a steeper road"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=4). In code: [notebook Step 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb).

**2. Predict first.** Same kind of flat stretch, but now the slope is 0.005, η = 0.02 and γ = 0.8, so the push is 0.0001 (one ten-thousandth). Before you calculate, guess: at top speed, will the ball move 2 times, 5 times or 8 times the walker's step? Write your guess down. Then find v for steps 1 to 4 (in ten-thousandths) and the top speed, and check your guess.

> **Hint.** Guess first. At top speed, the kept share plus the push gives v back. Then work out v for steps 1 to 4 and compare it with push ÷ (1 − γ).

Check it live: [Mission 2, "Top speed"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=2). In code: [notebook Step 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb), [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb).

**3. How many steps?** On the flat stretch from problem 2, the walker needs 10,000 steps to cover a distance of 1. About how many steps does the ball need? (Ignore the steps it spends getting up to speed.) The exact count, with those steps included, is 2,004. Why is it a little bigger than your answer?

> **Hint.** The top speed tells you how far the ball goes per step. Distance ÷ distance per step = steps.

Check it live: [Mission 3, "The race"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=3). In code: [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb).

**4. The valley.** The loss is z², so the slope is 2z. Take η = 1/4, γ = 1/4 and start at z = 1, so the push is ½ z. Find v and z for steps 1 to 4 with exact fractions. Compare with the walker (γ = 0), whose z goes 1/2, 1/4, 1/8, 1/16. Does the ball cross the bottom, and when?

> **Hint.** Keep fractions. v ← γ·v + push, with push = ½ z. Then z ← z − v. One step at a time.

Check it live: [Mission 1, "Past the bottom"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#valley&m=1), [Mission 2, "Coasting"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#valley&m=2). In code: [notebook Step 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb), [notebook Step 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb).

**5. The saddle, and the ridge.** The loss is z₁² − z₂². The slope for z₂ is −2z₂. Take η = 0.1, γ = 0.5, and start at (1, 0.01). Count z₂ in hundredths, so it starts at 1.

- a) What is the push for z₂? Find v and z₂ for three steps. Compare with the walker, whose z₂ is multiplied by 1.2 each step.
- b) Now start exactly on the ridge, z₂ = 0. Find v and z₂ for the first steps.

> **Hint.** For z₂ the push is −0.2 z₂ (the slope has a minus sign). On the ridge, ask what the push is.

Check it live: [Mission 3, "Exactly on the ridge"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#saddle&m=3). In code: [notebook Step 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb), [notebook Step 15](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb).

### Stretch: problems 6 and 7 (about 15 more minutes)

**6. The stretched bowl.** The loss is z₁² + 25z₂², and the start is (1, 1). Take η = 0.04 and γ = 1/4.

- a) The steep knob z₂: the slope is 50z₂, so what is the push? What does the walker (γ = 0) do at this η? Then find v and z₂ for four steps of the ball with exact fractions.
- b) The gentle knob z₁: the slope is 2z₁, so what is the push? Find v and z₁ for two steps.

> **Hint.** For the steep knob the push is 2 z₂. Keep γ of the old v, add the new push, then move. Use fractions.

Check it live: [Mission 1, "Step three, your turn"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#stretched-bowl&m=1). In code: [notebook Step 10](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb), [notebook Step 12](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb).

**7. Spot the mistake.** Dana uses the valley from problem 4 (loss z², η = 1/4, start z = 1). She writes:

> γ = 1/4 keeps a quarter of the speed. A bigger γ keeps more, so γ = 3/4 will be faster, and it will stay at the bottom. I'll turn γ up.

Work four steps for γ = 3/4. Compare z after four steps with γ = 1/4 from problem 4. What went wrong with Dana's reasoning?

> **Hint.** Redo the four steps of Problem 4 with γ = 3/4 instead of 1/4. Compare where z ends up.

Check it live: [Mission 4, "The easy mistake"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#valley&m=4). In code: [notebook Step 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb).

### From earlier

**8. A flat stretch (from Episode 11).** The slope is 0.002 everywhere and η = 0.05. A walker (no momentum) takes steps of η × slope.
- a) How long is one step?
- b) How many steps does a distance of 1 take?
- c) What if you halve η?

> **Hint.** A step is η × slope. Distance ÷ step = number of steps.

### For professionals (optional)

**9. How long is the run-up?** With γ = 0.99 the top speed is 100 pushes. But the ball has to build up to it: on a steady push, v after n steps is push × (1 − 0.99ⁿ) ÷ 0.01.
- a) What fraction of the top speed does v reach after 100 steps? (0.99¹⁰⁰ = 0.366.)
- b) How many steps until v reaches 90% of the top speed? (ln 0.1 = −2.303 and ln 0.99 = −0.01005.)
- c) What does this say about turning γ up to 0.99?

> **Hint.** The fraction of top speed after n steps is 1 − 0.99ⁿ.

Check it live: [Mission 6, "Does the speed level off?"](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=6). In code: [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb).

## Answers

**1. The ball on a flat stretch.**
The push is 0.1 × 0.003 = 0.0003, which is **3** ten-thousandths. v starts at 0.

- Step 1: half of 0 is 0; add 3. v = **3** (0.0003).
- Step 2: half of 3 is 1.5; add 3. v = **4.5** (0.00045).
- Step 3: half of 4.5 is 2.25; add 3. v = **5.25** (0.000525).

It levels off where half of v equals the push: v ÷ 2 = 3, so v = **6** (0.0006), twice the walker's step. Check: push ÷ (1 − γ) = 3 ÷ 0.5 = 6.

**2. Predict first.**
The push is 1 ten-thousandth, γ = 0.8.

- Step 1: 0.8 × 0 + 1 = **1**.
- Step 2: 0.8 × 1 + 1 = **1.8**.
- Step 3: 0.8 × 1.8 + 1 = 1.44 + 1 = **2.44**.
- Step 4: 0.8 × 2.44 + 1 = 1.952 + 1 = **2.952**.

It is still growing, but by less each time. The top speed is push ÷ (1 − γ) = 1 ÷ 0.2 = **5**, so the answer to the guess is 5 times the walker's step. **Common wrong guess:** 2 times. **The belief behind it:** a ball that remembers 80% of its last step adds only a little to the walker's step. But the memory adds up on every step, not once, so the speed keeps building until the kept 80% and the push balance. Check: 0.8 × 5 + 1 = 5. At v = 5, one fifth of v is thrown away (1) and the push (1) puts it back.

**3. How many steps?**
At top speed the ball moves 5 ten-thousandths = 0.0005 per step. A distance of 1 takes 1 ÷ 0.0005 = **2,000** steps, about a fifth of the walker's 10,000. The exact count, 2,004, is a little bigger because the ball starts at v = 0 and spends the first steps below top speed, so it falls a little behind. (For γ = 0.9 the video's number is 1,009 against 1,000 for the same reason.)

**4. The valley.**
The push is ¼ × 2z = ½ z.

- Step 1: keep ¼ × 0 = 0; push ½ × 1 = ½. v = **1/2**, z = 1 − 1/2 = **1/2**.
- Step 2: keep ¼ × ½ = 1/8; push ½ × ½ = 1/4. v = 1/8 + 1/4 = **3/8**, z = 1/2 − 3/8 = **1/8**.
- Step 3: keep ¼ × 3/8 = 3/32; push ½ × 1/8 = 1/16 = 2/32. v = **5/32**, z = 1/8 − 5/32 = 4/32 − 5/32 = **−1/32**.
- Step 4: keep ¼ × 5/32 = 5/128; push ½ × (−1/32) = −1/64 = −2/128. v = **3/128**, z = −1/32 − 3/128 = −4/128 − 3/128 = **−7/128**.

The walker is at 1/2, 1/4, 1/8, 1/16. After step 2 the ball is ahead (1/8 against 1/4). At step 3 the ball crosses the bottom, to −1/32: the slope is small there, but v is not zero. It coasts a little way past.

**5. The saddle, and the ridge.**
- a) The push is 0.1 × (−2z₂) = −0.2 z₂.
  - Step 1: v = 0.5 × 0 + (−0.2 × 1) = **−0.2**, z₂ = 1 − (−0.2) = **1.2**.
  - Step 2: keep 0.5 × (−0.2) = −0.1; push −0.2 × 1.2 = −0.24. v = **−0.34**, z₂ = 1.2 + 0.34 = **1.54**.
  - Step 3: keep −0.17; push −0.2 × 1.54 = −0.308. v = **−0.478**, z₂ = 1.54 + 0.478 = **2.018**.

The walker, multiplying by 1.2: 1.2, 1.44, 1.728. After three steps the ball is at 2.018, ahead of the walker's 1.728. On a hill the push grows every step, and the ball keeps part of each one.

- b) On the ridge z₂ = 0: the slope is 0, so the push is 0, and v = 0.5 × 0 + 0 = **0**. z₂ = 0 − 0 = **0**. It stays 0 forever. Zero slope, zero velocity, nothing to keep. Momentum cannot get a point off an exact ridge. A nudge, like the noise from Episode 10, is still needed.

**6. The stretched bowl.**
- a) The push is 0.04 × 50 z₂ = **2 z₂**. The walker has factor 1 − 2 = −1 here, so it bounces +1, −1, +1, −1 forever. The ball:
  - Step 1: v = 2 × 1 = **2**, z₂ = 1 − 2 = **−1**.
  - Step 2: keep ¼ × 2 = 1/2; push 2 × (−1) = −2. v = **−3/2**, z₂ = −1 + 3/2 = **1/2**.
  - Step 3: keep ¼ × (−3/2) = −3/8; push 2 × ½ = 1. v = **5/8**, z₂ = 1/2 − 5/8 = **−1/8**.
  - Step 4: keep ¼ × 5/8 = 5/32; push 2 × (−1/8) = −1/4 = −8/32. v = **−3/32**, z₂ = −1/8 + 3/32 = **−1/32**.

The swings shrink: 1, 1/2, 1/8, 1/32. Each time the push flips direction, the kept share works against it.

- b) The push is 0.04 × 2 z₁ = **0.08 z₁**.
  - Step 1: v = 0.08 × 1 = **0.08**, z₁ = 1 − 0.08 = **0.92**.
  - Step 2: keep ¼ × 0.08 = 0.02; push 0.08 × 0.92 = 0.0736. v = **0.0936**, z₁ = 0.92 − 0.0936 = **0.8264**.

On the gentle knob the push keeps pointing the same way, so v builds, like the flat stretch (0.08, then 0.0936).

**7. Spot the mistake.**
For γ = 3/4 (push ½ z):

- Step 1: v = **1/2**, z = **1/2**.
- Step 2: keep ¾ × ½ = 3/8; push 1/4. v = 5/8, z = 1/2 − 5/8 = **−1/8**.
- Step 3: keep ¾ × 5/8 = 15/32; push ½ × (−1/8) = −1/16 = −2/32. v = 13/32, z = −1/8 − 13/32 = **−17/32**.
- Step 4: keep ¾ × 13/32 = 39/128; push ½ × (−17/32) = −17/64 = −34/128. v = 5/128, z = −17/32 − 5/128 = **−73/128**.

After four steps, γ = 3/4 is at −73/128 ≈ −0.57. γ = 1/4 was at −7/128 ≈ −0.055. The bigger γ is about ten times farther from the bottom, and on the other side. More memory means more overshoot. The mistake is turning γ up because more sounds faster. The right γ depends on the ground.

**8. A flat stretch (from Episode 11).**
- a) 0.05 × 0.002 = **0.0001**.
- b) 1 ÷ 0.0001 = **10,000** steps.
- c) With η = 0.025 a step is 0.00005, so it takes **20,000** steps. Halving η doubles the wait.

**9. How long is the run-up?**
- a) 1 − 0.366 = 0.634, so about **63%** of the top speed.
- b) We need 0.99ⁿ ≤ 0.1, so n ≥ 2.303 ÷ 0.01005 ≈ 229.1. The first whole step is **230**.
- c) A bigger γ means a higher top speed, but also a long run-up (hundreds of steps), and on a bend it means a lot of overshoot, as Problem 7 shows. More memory is not free.
