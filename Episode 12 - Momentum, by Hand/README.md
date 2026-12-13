# Episode 12 · Momentum, by Hand

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/NdmZ15SWEsU) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2012%20-%20Momentum%2C%20by%20Hand%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/pBH-ymomNUA)

<a href="https://youtu.be/NdmZ15SWEsU"><img src="thumbnail.png" width="560" alt="Watch Episode 12: Momentum, by Hand"></a>

**Length:** 20:04 · **Part II:** How Machines Learn · **Math:** the momentum rule in two lines, top speed = push ÷ (1 − γ), why a kept share of the last step speeds up a steady push and calms a push that keeps flipping · **Code:** NumPy and matplotlib, runs anywhere

Last episode left a walker on a long, nearly flat stretch of ground. The slope was 0.001 everywhere and η was 0.1, so every step moved one ten-thousandth and a distance of 1 took 10,000 steps. This episode changes one thing: same slope, same learning rate, one extra line in the rule. Now the same distance takes 1,009 steps, about a tenth of the crawl. Nothing about the ground changed. The extra line is memory: each step remembers the step before it, and keeps most of it. This episode builds that line by hand, in three parts: the rule itself, tried on the flat stretch and on a simple valley; Episode 9's stretched bowl; and Episode 11's saddle and two valleys, with an honest list of what momentum can't do.

> **How this episode teaches.** This one is built for a pencil. Eight times, the video asks a question, shows everything you need on screen, and pauses for a few seconds so you can predict the answer before it is revealed. Two longer checks, one after Part 1 and one after Part 3, ask you to pause and work a full problem. The notebook marks the same moments with **Predict first**.

**Practice and review:** [worksheet](worksheet.md) (pencil and paper, about 20 minutes) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 12 playground](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html): six scenes, *The flat stretch*, *The valley*, *The stretched bowl*, *The saddle*, *Two valleys* and *The momentum map*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/12/playground.html"><img src="playground.jpg" width="560" alt="The Episode 12 playground: The flat stretch · The valley · The stretched bowl · The saddle · Two valleys · The momentum map"></a>

## Before you watch

> **You will need:** [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/) (the stretched bowl) and [Episode 11](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/) (the flat stretch, the saddle and the two valleys). [Episode 10](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/) helps for the mini-batch mention. Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (37 chapters)</summary>

- [0:00](https://youtu.be/NdmZ15SWEsU?t=0) Same slope, one extra line: how many steps?
- [0:42](https://youtu.be/NdmZ15SWEsU?t=42) About one thousand: the extra line is memory · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=3)
- [1:05](https://youtu.be/NdmZ15SWEsU?t=65) Episode 12: momentum, by hand
- [1:34](https://youtu.be/NdmZ15SWEsU?t=94) The words: loss, slope, eta, z
- [2:06](https://youtu.be/NdmZ15SWEsU?t=126) Part 1: picture a rolling ball
- [2:39](https://youtu.be/NdmZ15SWEsU?t=159) The whole rule, in two lines
- [3:18](https://youtu.be/NdmZ15SWEsU?t=198) The flat stretch, by hand · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=1)
- [4:02](https://youtu.be/NdmZ15SWEsU?t=242) Does v level off? Guess · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=6)
- [4:29](https://youtu.be/NdmZ15SWEsU?t=269) It levels off at ten times
- [5:07](https://youtu.be/NdmZ15SWEsU?t=307) Top speed = push ÷ (1 − gamma) · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=2)
- [5:37](https://youtu.be/NdmZ15SWEsU?t=337) A valley: will the ball cross the bottom? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#valley&m=1)
- [6:06](https://youtu.be/NdmZ15SWEsU?t=366) It coasts past, step by step · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#valley&m=2)
- [6:47](https://youtu.be/NdmZ15SWEsU?t=407) Arrives first, settles last · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#valley&m=3)
- [7:27](https://youtu.be/NdmZ15SWEsU?t=447) The easy mistake: more momentum · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#valley&m=4)
- [7:56](https://youtu.be/NdmZ15SWEsU?t=476) Check 1 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=4)
- [8:22](https://youtu.be/NdmZ15SWEsU?t=502) Check 1: the answer
- [8:57](https://youtu.be/NdmZ15SWEsU?t=537) Part 2: Episode 9's stretched bowl
- [9:34](https://youtu.be/NdmZ15SWEsU?t=574) The steep knob, by hand
- [10:13](https://youtu.be/NdmZ15SWEsU?t=613) Your turn: step three · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#stretched-bowl&m=1)
- [10:32](https://youtu.be/NdmZ15SWEsU?t=632) Step three: the swings shrink
- [11:12](https://youtu.be/NdmZ15SWEsU?t=672) The gentle knob: the speed builds
- [11:49](https://youtu.be/NdmZ15SWEsU?t=709) Guess: how many steps for the ball? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#stretched-bowl&m=2)
- [12:09](https://youtu.be/NdmZ15SWEsU?t=729) 51 steps, and two honest notes · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#stretched-bowl&m=3)
- [12:52](https://youtu.be/NdmZ15SWEsU?t=772) Part 3: the saddle again. Guess · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#saddle&m=1)
- [13:25](https://youtu.be/NdmZ15SWEsU?t=805) 11 steps instead of 18
- [13:55](https://youtu.be/NdmZ15SWEsU?t=835) Step two: the ball pulls ahead · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#saddle&m=2)
- [14:28](https://youtu.be/NdmZ15SWEsU?t=868) Exactly on the ridge: nothing to keep · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#saddle&m=3)
- [14:53](https://youtu.be/NdmZ15SWEsU?t=893) The two valleys: stay or cross? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#two-valleys&m=1)
- [15:30](https://youtu.be/NdmZ15SWEsU?t=930) The ball crosses the hilltop · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#two-valleys&m=4)
- [16:08](https://youtu.be/NdmZ15SWEsU?t=968) Let's test that fix · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#two-valleys&m=5)
- [16:30](https://youtu.be/NdmZ15SWEsU?t=990) Out of the deep valley, into the shallow one · [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#two-valleys&m=3)
- [17:09](https://youtu.be/NdmZ15SWEsU?t=1029) Check 2: true or false?
- [17:33](https://youtu.be/NdmZ15SWEsU?t=1053) Check 2: all three are false
- [17:56](https://youtu.be/NdmZ15SWEsU?t=1076) What momentum can't do
- [18:26](https://youtu.be/NdmZ15SWEsU?t=1106) Recap
- [18:57](https://youtu.be/NdmZ15SWEsU?t=1137) Try this week
- [19:24](https://youtu.be/NdmZ15SWEsU?t=1164) Next: generalization

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- The momentum rule, in two lines, and why plain gradient descent is the same rule with γ = 0
- Why the ball's speed on a flat stretch levels off, and where: top speed = push ÷ (1 − γ)
- Why the ball crosses the bottom of a valley that the walker never crosses, and what that costs
- Why more momentum is not always better: the right γ depends on the ground
- How one kept share of the last step calms the steep direction of a stretched bowl and speeds up the gentle one
- How much faster the ball leaves a saddle, and why it still can't leave an exact ridge
- Why being carried over a hilltop leads to the right valley only sometimes

## Key ideas

> **In plain words.** The walker feels the slope, steps, and forgets. The ball does the same, but it keeps some of the speed it already has, like a ball rolling down a hill that cannot stop on the spot. On a long, gentle slope that memory builds up speed; at the bottom of a valley it carries the ball past.

- Two names. Plain gradient descent is **the walker**: stop, feel the slope, step, forget. Momentum is **the ball**: it carries its speed from one step into the next. The ball picture is Ruder's.
- The ball carries one more number, **v**, for velocity: speed with a direction. Think of v as the step we actually take. And there is one new setting, **γ** (gamma): a number between zero and one that says how much speed we keep.
- η × slope is the walker's whole step. Call it **the push**. The whole rule is two lines: **v ← γ·v + η × slope**, then **z ← z − v**. In words: keep part of the last step, add the push, then move by v. v starts at 0. With γ = 0, v is just the push, and the rule is Episode 6's (new z = old z − η × slope): the walker is a ball with γ = 0.
- On the flat stretch (slope 0.001, η = 0.1, γ = 0.9) the push is 0.0001. Counting in ten-thousandths, v goes 1, then 1.9, then 2.71. The gains are +0.9, then +0.81: growing, but by less each time.
- v levels off. Each step throws away one tenth of v and adds 1, and the two balance when a tenth of v equals the push: v = 10. So the top speed is the push ÷ (1 − γ), ten times the walker's step, and a distance of 1 takes 1,000 steps plus 9 while getting up to speed: 1,009, against 10,000. With γ = 0.5 the top speed is only 2 × the walker's step. Ruder: the momentum term γ "is usually set to 0.9 or a similar value".
- In the valley z² (η = 0.25, start z = 1), the walker goes 1/2, 1/4, 1/8 and never crosses the bottom. The ball, with γ = 0.5, reaches the bottom at step 2 and coasts straight past, to −1/4: at the bottom the slope is zero, but v is not. Its swings go 1, 1/4, 1/16. To stay within 0.01 of the bottom the walker needs 7 steps and the ball needs 13. In this valley the ball arrives first and settles last: momentum trades smoothness for speed.
- An easy mistake: "more momentum is always better." The same valley with γ = 0.9: z goes 0.5, −0.2, −0.73, −0.842. It started at 1, and four steps later it is nearly as far away, on the other side. The right γ depends on the ground.
- Episode 9's stretched bowl is z₁² + 50 z₂², from (1, 1). The walker's best case was η = 1/51, a factor of 49/51 ≈ 0.961, and 116 steps to bring both knobs within 0.01 of the bottom. The ball (γ = 0.5, η = 0.02) gives each knob its own v.
- On the steep knob the push is 2 z₂, and z₂ goes 1, −1, 0, 0.5, −0.25, −0.125, 0.1875. The swings shrink: each time the push flips direction, the kept half works against it. The walker at η = 0.02 has a factor of −1 there and bounces +1, −1 forever.
- On the gentle knob the push is 0.04 z₁ and keeps pointing the same way, so the speed builds, like the flat stretch: v goes 0.04, 0.0584, 0.0653, 0.0661.
- The ball needs 51 steps, against the walker's best 116. Ruder: momentum "helps accelerate SGD in the relevant direction and dampens oscillations". Two honest notes: the comparison is with the walker's best case, because at η = 0.02 the walker never settles; and γ = 0.9 does worse than 0.5 on this bowl, about 90 steps.
- On Episode 11's saddle (z₁² − z₂², η = 0.25, start (1, 0.001)), the walker multiplied z₂ by 1.5 per step and z₂ passed 1 at step 18. The ball, with γ = 0.9, needs 11 steps. On a hill the push grows every step, and the ball keeps most of each one.
- Start exactly on the ridge, z₂ = 0, and nothing changes: slope 0, push 0, v = 0, and 0.9 × 0 = 0. Zero slope, zero velocity, nothing to keep. z₂ stays 0 forever, with or without momentum. A nudge still needs the noise from Episode 10.
- On Episode 11's two valleys (η = 0.01), the walker from z = 2 lands at 1.04 and settles in the shallow valley, loss 27. The ball, with γ = 0.8, goes 1.04, then about 0.26, then about −0.32: over the hilltop, and it settles at z = −2, loss 0.
- The twist: the same ball from z = −3, where the walker ends at −2 with loss 0. The first step lands at −1.56, already past the valley floor, and the ball keeps going: −0.619, −0.032, +0.43, over the hilltop at step 4. It settles at z = 1, loss 27. Momentum doesn't know which valley is better.
- What momentum can't do: leave an exact ridge; pick the better valley; and too much γ bounces, because more memory means more overshoot. The right γ depends on ground we can't see (Episode 9's hikers in the fog). What it does do: it speeds up long, gentle slopes, and it calms a steep back-and-forth.

## Worked by hand

**The rule.** v ← γ·v + η × slope, then z ← z − v. v starts at 0.

<sub>Watch this part: [2:39 The whole rule, in two lines](https://youtu.be/NdmZ15SWEsU?t=159)</sub>

**The flat stretch.** Slope 0.001, η = 0.1, γ = 0.9. The push is 0.1 × 0.001 = 0.0001. Count in ten-thousandths, so the push is 1.

<sub>Watch this part: [3:18 The flat stretch, by hand](https://youtu.be/NdmZ15SWEsU?t=198)</sub>

> **In plain words.** Picture the same long, nearly flat ground. The walker takes the same tiny step every time, while the ball keeps most of its last step and adds a new tiny push, so each step is a little bigger than the one before. It speeds up, but not without limit: every step also lets go of a tenth.

| Step | Nine tenths of the old v | Add the push | v | As a decimal |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 0.9 × 0 = 0 | 0 + 1 | **1** | 0.0001 |
| 2 | 0.9 × 1 = 0.9 | 0.9 + 1 | **1.9** | 0.00019 |
| 3 | 0.9 × 1.9 = 1.71 | 1.71 + 1 | **2.71** | 0.000271 |

**What to notice:** each step adds less than the one before: +0.9, then +0.81.

**Where it levels off.** Each step throws away one tenth of v and adds 1. They balance when v ÷ 10 = 1, so v = 10. Check: 0.9 × 10 + 1 = 10. In decimals: v = 0.9v + 0.0001, so 0.1v = 0.0001, so v = 0.001, ten times the walker's step.

<sub>Watch this part: [4:29 It levels off at ten times](https://youtu.be/NdmZ15SWEsU?t=269)</sub>

**Top speed = push ÷ (1 − γ).** 1 ÷ (1 − 0.9) = 10. A distance of 1 takes 1,000 steps at top speed, plus 9 while getting up to speed: **1,009**, against the walker's **10,000**.

<sub>Watch this part: [5:07 Top speed = push ÷ (1 − gamma)](https://youtu.be/NdmZ15SWEsU?t=307)</sub>

<!--fig new:ep12-v-levels-off | On the flat stretch (push = 1 ten-thousandth) the ball's v climbs 1, 1.9, 2.71, … toward the dashed top speed 1 ÷ (1 − 0.9) = 10, ten times the walker's constant 1. With γ = 0.5 it levels off at 2. A distance of 1 takes the walker 10,000 steps and the ball 1,009.-->

<details class="deeper"><summary>Going deeper: the top speed, exactly</summary>

**The top speed, exactly.** Under a steady push, unrolling the rule gives v[n] = push × (1 − γⁿ) ÷ (1 − γ) after n steps, a geometric series, so v climbs toward push ÷ (1 − γ) for any γ from 0 up to (but not including) 1. Adding the speeds, a distance D takes about D ÷ (top speed) + γ ÷ (1 − γ) steps once the run-up is over (γⁿ near 0): here 1,000 + 9 = 1,009. All of this needs a steady push, as on the flat stretch of [Episode 11](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/); where the slope changes from step to step, the top speed is a guide, not a promise. The update itself is Ruder's equation 4 (§4.1).

</details>

**The valley.** Loss z², slope 2z, η = 0.25, γ = 0.5, start z = 1. The push is ¼ × 2z = ½ z.

<sub>Watch this part: [6:06 It coasts past, step by step](https://youtu.be/NdmZ15SWEsU?t=366) · [6:47 Arrives first, settles last](https://youtu.be/NdmZ15SWEsU?t=407)</sub>

> **In plain words.** Now a valley whose bottom is at z = 0. The walker slows as the ground flattens and never gets there. The ball is already rolling when it reaches the bottom, and flat ground does not stop it: it coasts up the other side, comes back, and coasts past again, a little less each time.

| Step | Keep half of v | Push = ½ z | v | z |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 0 | 1/2 | 1/2 | **1/2** |
| 2 | 1/4 | 1/4 | 1/2 | **0** |
| 3 | 1/4 | 0 | 1/4 | **−1/4** |
| 4 | 1/8 | −1/8 | 0 | **−1/4** |
| 5 | | | −1/8 | **−1/8** |
| 6 | | | −1/8 | **0** |
| 7 | | | | **+1/16** |

**What to notice:** compare z with the walker's 1/2, 1/4, 1/8: the ball and the walker agree after step 1 (1/2) and part from step 2 (0 against 1/4); only the ball's z changes sign.

The walker, for comparison: 1/2, 1/4, 1/8, and 1/64 after six steps, never past the bottom. The ball's swing sizes: 1, 1/4, 1/16, then 1/64. To stay within 0.01 of the bottom, the walker needs **7** steps and the ball needs **13**.

**The same valley with γ = 0.9.** z = 0.5, −0.2, −0.73, −0.842.

<sub>Watch this part: [7:27 The easy mistake: more momentum](https://youtu.be/NdmZ15SWEsU?t=447)</sub>

<!--fig new:ep12-valley-paths | The valley z² from z = 1. Left, γ = 0.5: the walker (circles) slides 1/2, 1/4, 1/8 and never crosses the bottom; the ball is at 0 after step 2, at −1/4 after step 3, and comes back to +1/16 after step 7. Right, γ = 0.9: the ball is at −0.842 after step 4, nearly as far out as it started.-->

<details class="deeper"><summary>Going deeper: one line for z</summary>

**One line for z.** In a valley κz² (slope 2κz; this one has κ = 1), the two lines of the rule combine, from step 2 on, into z[t+1] = (1 + γ − 2ηκ)·z[t] − γ·z[t−1] (derived from Ruder's equation 4, §4.1), where z[t] is z after step t. Here 2ηκ = ½: with γ = 0.5, z[2] = 1 × ½ − ½ × 1 = 0 and z[3] = 0 − ½ × ½ = −¼, the table. z keeps crossing the bottom exactly when 2ηκ > (1 − √γ)²: here ½ > 0.09. For the walker (γ = 0) that needs 2ηκ > 1, a negative factor: never in this valley (factor ½), but yes on the stretched bowl's steep knob. All of this needs one constant κ.

</details>

**Check 1.** Constant slope 0.002, η = 0.1, γ = 0.5. The push is 0.1 × 0.002 = 0.0002, which is 2 ten-thousandths. Step 1: nothing to keep, so v = 2. Step 2: ½ × 2 + 2 = 3. Step 3: ½ × 3 + 2 = 3.5. As decimals: 0.0002, 0.0003, 0.00035. The top speed: half of v must equal the push, v ÷ 2 = 2, so v = 4 (0.0004, twice the walker's step).

<sub>Watch this part: [7:56 Check 1](https://youtu.be/NdmZ15SWEsU?t=476) · [8:22 Check 1: the answer](https://youtu.be/NdmZ15SWEsU?t=502)</sub>

**The stretched bowl, steep knob.** Loss z₁² + 50 z₂², γ = 0.5, η = 0.02. The slope for z₂ is 100 z₂, so the push is 0.02 × 100 z₂ = 2 z₂.

<sub>Watch this part: [9:34 The steep knob, by hand](https://youtu.be/NdmZ15SWEsU?t=574) · [10:13 Your turn: step three](https://youtu.be/NdmZ15SWEsU?t=613) · [10:32 Step three: the swings shrink](https://youtu.be/NdmZ15SWEsU?t=632)</sub>

> **In plain words.** Episode 9's stretched bowl is like a long, narrow trough: steep across, gentle along. Each knob keeps its own speed, so the same rule can behave very differently on the two. Watch what the push does from one step to the next on each knob.

| Step | Keep half of v | Push = 2 z₂ | v | z₂ |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 0 | 2 | 2 | 1 − 2 = **−1** |
| 2 | 1 | −2 | −1 | −1 − (−1) = **0** |
| 3 (your turn) | −0.5 | 0 | −0.5 | 0 − (−0.5) = **0.5** |
| 4 | | | 0.75 | **−0.25** |
| 5 | | | −0.125 | **−0.125** |
| 6 | | | −0.3125 | **0.1875** |

**What to notice:** z₂'s turning points, −1, 0.5, −0.25, 0.1875, switch sides of 0 each time and come closer to 0 each time.

**The stretched bowl, gentle knob.** The slope for z₁ is 2 z₁, so the push is 0.02 × 2 z₁ = 0.04 z₁.

<sub>Watch this part: [11:12 The gentle knob: the speed builds](https://youtu.be/NdmZ15SWEsU?t=672)</sub>

| Step | v | z₁ |
|:--:|:--:|:--:|
| 1 | 0.04 | 0.96 |
| 2 | 0.02 + 0.0384 = 0.0584 | 0.9016 |
| 3 | 0.0653 | 0.8363 |
| 4 | 0.0661 | 0.7703 |

**What to notice:** in these four steps v grows, but by less each time: about +0.018, +0.007, then +0.001. It peaks at step 4: as z₁ shrinks, so does the push.

<!--fig new:ep12-two-knobs | The stretched bowl, γ = 0.5, η = 0.02. Left, the steep knob z₂: the walker at the same η bounces +1, −1 forever, while the ball goes 1, −1, 0, 0.5, −0.25, −0.125, 0.1875. Right, the gentle knob z₁: the ball's speed builds, 0.04, 0.0584, 0.0653, 0.0661.-->

**The count.** The ball: **51** steps. The walker's best case (η = 1/51, factor 49/51 ≈ 0.961): **116**. With γ = 0.9 at η = 0.02: about 90 (88 to settle).

<sub>Watch this part: [11:49 Guess: how many steps for the ball?](https://youtu.be/NdmZ15SWEsU?t=709) · [12:09 51 steps, and two honest notes](https://youtu.be/NdmZ15SWEsU?t=729)</sub>

<details class="deeper"><summary>Going deeper: what sets the 51</summary>

**What sets the 51.** Each knob is its own small bowl, with its own copy of the one-line recurrence from the valley box, where 2ηκ is 2 on the steep knob (κ = 50) and 0.04 on the gentle one (κ = 1). Steep knob: the roots are complex, and the swings shrink by √γ ≈ 0.71 a step. Gentle knob: the larger root is about 0.911, against the walker's 0.96 at the same η. So the gentle knob is the slow one, and 0.911ⁿ ≈ 0.01 gives n ≈ 50, close to the counted 51. This splitting into knobs works because this bowl's steep and gentle directions line up with z₂ and z₁ ([Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/)).

</details>

**The saddle.** Loss z₁² − z₂², η = 0.25, γ = 0.9, start (1, 0.001). Count z₂ in thousandths, so it starts at 1. The slope is −2z₂, so the push is ¼ × (−2z₂) = −½ z₂.

<sub>Watch this part: [12:52 Part 3: the saddle again. Guess](https://youtu.be/NdmZ15SWEsU?t=772) · [13:25 11 steps instead of 18](https://youtu.be/NdmZ15SWEsU?t=805) · [13:55 Step two: the ball pulls ahead](https://youtu.be/NdmZ15SWEsU?t=835)</sub>

> **In plain words.** The saddle is a hill in one direction and a valley in the other, and we start a hair off the ridge, so z₂ is a tiny nudge. On a hill, a nudge grows a little more each step. The ball keeps most of each push, so its nudge grows faster than the walker's.

| Step | Keep nine tenths of v | Push = −½ z₂ | v | z₂ | As a decimal |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | 0 | −0.5 | −0.5 | 1 + 0.5 = **1.5** | 0.0015 |
| 2 | 0.9 × (−0.5) = −0.45 | −0.75 | −1.2 | **2.7** | 0.0027 |
| 3 | | | −2.43 | **5.13** | 0.00513 |

**What to notice:** step 1 is exactly the walker's step (1.5); from step 2 on, the kept 0.9 of v adds to a push that grows with z₂, so v grows in size every step: −0.5, −1.2, −2.43.

After two steps the walker has 2.25. z₂ passes 1 at step **11** for the ball and step **18** for the walker.

<details class="deeper"><summary>Going deeper: growth per step on the hill</summary>

**Growth per step on the hill.** The same recurrence, now with κ = −1 for z₂ (a hill), so 2ηκ = −½ and γ = 0.9: z₂[t+1] = 2.4·z₂[t] − 0.9·z₂[t−1]. Its larger root is about 1.93, so z₂ ends up growing about 1.93 times per step, against the walker's 1.5 ([Episode 11](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/)). The table's ratios, 1.8 then 1.9, are creeping up toward it. On the exact ridge z₂ = 0, every term of the recurrence is 0 and stays 0. The two knobs don't interact on this loss, so this is exact here; on a real loss the curvature changes as you move, and 1.93 is only a local rate.

</details>

**The two valleys, from z = 2.** Loss 3z⁴ + 4z³ − 12z² + 32, slope 12z (z − 1)(z + 2), η = 0.01, γ = 0.8.

<sub>Watch this part: [14:53 The two valleys: stay or cross?](https://youtu.be/NdmZ15SWEsU?t=893) · [15:30 The ball crosses the hilltop](https://youtu.be/NdmZ15SWEsU?t=930)</sub>

> **In plain words.** Two valleys with a hill between them: a deep one at z = −2 and a shallow one at z = 1. The ball is carried by its speed, and speed can carry it over the hill. Which valley it ends in depends on where it started.

| Step | Keep 0.8 × v | Push | v | z |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 0 | slope 96, push 0.96 | 0.96 | **1.04** |
| 2 | 0.8 × 0.96 = 0.768 | slope ≈ 1.52, push ≈ 0.0152 | 0.7832 | **0.2568** |
| 3 | | | | **−0.318** |

**What to notice:** z = 1 is the shallow valley's floor, and the ball rolls straight through it between steps 1 and 2, where the walker stopped.

At step 2 almost all of v is memory. The ball is over the hilltop at step 3 and settles at z = −2, loss 0. The walker from the same start settles at z = 1, loss 27.

**The two valleys, from z = −3.** The first step: v = −1.44, and it lands at −1.56, already past the valley floor at −2. Then −0.619, −0.032, +0.43: over the hilltop at step 4. It settles at z = 1, loss 27. The walker from −3 ends at −2, loss 0.

<sub>Watch this part: [16:08 Let's test that fix](https://youtu.be/NdmZ15SWEsU?t=968) · [16:30 Out of the deep valley, into the shallow one](https://youtu.be/NdmZ15SWEsU?t=990)</sub>

<!--fig new:ep12-two-valleys | The loss 3z⁴ + 4z³ − 12z² + 32: deep valley at z = −2 (loss 0), hilltop at z = 0 (loss 32), shallow valley at z = 1 (loss 27). From z = 2 the ball (γ = 0.8) is over the hilltop at step 3 and settles in the deep valley; from z = −3 it is over at step 4 and settles in the shallow one. The walker ends in the other valley each time.-->

**Check 2.** True or false, with a reason. (1) "Momentum always finds the deeper valley." False: from −3 the ball rolled out of the deep valley and ended at 27. (2) "Momentum gets a point off an exact ridge." False: the slope is 0 and v is 0, so z₂ never moves. (3) "A bigger γ is always faster." False: on the stretched bowl γ = 0.5 took 51 steps, and γ = 0.9 about 90.

<sub>Watch this part: [17:09 Check 2: true or false?](https://youtu.be/NdmZ15SWEsU?t=1029) · [17:33 Check 2: all three are false](https://youtu.be/NdmZ15SWEsU?t=1053)</sub>

## Key terms

| Term | Meaning |
|---|---|
| Loss | How wrong the model is. Picture it as your height on a landscape |
| Slope | Which way is uphill, and how steep (Episode 5) |
| η (eta) | The learning rate: how big a step we take (Episode 9) |
| z | The position: the knob we're turning |
| The walker | Plain gradient descent: stop, feel the slope, step, forget |
| The ball | The walker with a memory: it carries its speed from one step into the next |
| The push | η × slope, the walker's whole step |
| v, velocity | Speed with a direction: the step the ball actually takes. It starts at 0 |
| γ (gamma) | A number between zero and one that says how much speed we keep |
| Momentum | The name of the ball's rule: v ← γ·v + η × slope, then z ← z − v |
| Top speed | Where v levels off under a steady push: the push ÷ (1 − γ) |
| Factor | The number each step multiplies your distance from the bottom by (Episode 9) |
| SGD | Stochastic gradient descent: the mini-batch descent from Episode 10 |
| Dampens oscillations | Calms the swinging |
| Parameter | The formal word for a knob |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, in the same order and with the same names (the walker, the ball, the push, γ, v). It prints each line of the worksheet with exact fractions, plots v levelling off, the valley, both knobs of the stretched bowl, the saddle and the two valleys, and checks every value with an `assert`. Where the video pauses, the notebook says **Predict first**. It runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| 1 | The rule, and γ = 0 checked against the walker step for step; the flat stretch by hand; where v levels off (plot); top speed and the 1,009 steps; the valley with the walker, then the ball; the easy mistake with γ = 0.9 (plot) | 1, 1.9, 2.71 · 10× · 1,009 against 10,000 · 1/2, 0, −1/4 · 7 against 13 · 0.5, −0.2, −0.73, −0.842 |
| Check 1 | A new flat stretch: slope 0.002, η = 0.1, γ = 0.5 | 0.0002 · 0.0002, 0.0003, 0.00035 · 0.0004 |
| 2 | The stretched bowl: the walker's best case; the steep knob by hand, with step three left for you; the walker's bounce at the same η; the gentle knob; the count, with the two honest notes (plot) | 0.961 · 116 · 1, −1, 0, 0.5, −0.25, −0.125, 0.1875 · 0.96, 0.9016 · 51 · about 90 |
| 3 | The saddle: the counts, three steps by hand (plot), and a start exactly on the ridge; the two valleys from z = 2 and from z = −3 (plot) | 11 against 18 · 0.0015, 0.0027, 0.00513 · never · 1.04, 0.2568, −0.318 · −1.56, −0.619, −0.032, 0.43 |
| Check 2 | Three statements, each tested in code | all three false |
| Recap | What momentum can't do, the scoreboard, and the pointer to Adam | 10× · 51 against 116 · 11 against 18 |
| Try it | The three "try this week" exercises as open cells that wait for your prediction. The answers sit at the very end, behind a cell marked **Answers** | your numbers |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 12 - Momentum, by Hand/notebook.ipynb"
# PASS  Episode 12 - Momentum, by Hand/notebook.ipynb
```

## Try it

A pencil and a quarter of an hour.

1. In the notebook, run the flat stretch with γ = 0.5, then 0.9, then 0.99, and predict each top speed first (`my_gammas`, `my_top_speeds`).
2. On the stretched bowl, try γ = 0.7 and count the steps (`my_gamma`, `my_bowl_steps`).
3. By hand, take the ball's first three steps in the valley z² with γ = 0.9, and check them against the video's (`my_z`).

The answers are at the end of the notebook, behind the cell marked **Answers**.

The one mistake to avoid: turning γ up because more sounds faster.

## Check your understanding

1. Write the momentum rule in two lines. What does it become when γ = 0?
2. On the flat stretch (slope 0.001, η = 0.1, γ = 0.9), what is the push, and what are the first three values of v?
3. Why does v level off instead of growing forever, and where does it level off? What is the top speed with γ = 0.5?
4. A distance of 1 takes the walker 10,000 steps. How many does the ball take, and why is it not exactly 1,000?
5. In the valley z² with η = 0.25, the walker never crosses the bottom. Why does the ball (γ = 0.5) cross it, and how far past does it go?
6. "More momentum is always better." What happens in that same valley with γ = 0.9?
7. On the stretched bowl with γ = 0.5 and η = 0.02, why do the swings of the steep knob shrink while the speed of the gentle knob builds?
8. The ball needs 51 steps on the stretched bowl, and the walker's best case is 116. What are the two honest notes about that comparison?
9. On the saddle the ball needs 11 steps where the walker needed 18. Why doesn't momentum help a start exactly on the ridge?
10. On the two valleys, the ball from z = 2 ends at loss 0, and the ball from z = −3 ends at loss 27. What does that say about momentum as a fix for a shallow valley?

<details><summary>Answers</summary>

1. v ← γ·v + η × slope, then z ← z − v, with v starting at 0. Keep part of the last step, add the push, then move by v. With γ = 0, v is just the push, so the rule is Episode 6's: new z = old z − η × slope. The walker is a ball with γ = 0.
2. The push is 0.1 × 0.001 = 0.0001, one ten-thousandth. Counting in ten-thousandths: 0.9 × 0 + 1 = 1; 0.9 × 1 + 1 = 1.9; 0.9 × 1.9 = 1.71, and 1.71 + 1 = 2.71. As decimals: 0.0001, 0.00019, 0.000271.
3. Each step throws away one tenth of v and adds the push. While v is small it gains more than it loses; it stops growing when a tenth of v equals the push, at v = 10 (check: 0.9 × 10 + 1 = 10). That is the push ÷ (1 − γ): ten times the walker's step. With γ = 0.5 the top speed is 2 × the walker's step.
4. 1,009. At top speed, one thousandth per step, a distance of 1 takes 1,000 steps; the other 9 make up for the slow start, while v is still getting up to speed.
5. The ball reaches the bottom at step 2 with v = 1/2. At the bottom the slope is zero, so the push is zero, but the ball keeps half of v: v = 1/4, and it coasts to −1/4. There the kept 1/8 and the push of −1/8 cancel, v is 0, and it rolls back. The swings go 1, 1/4, 1/16.
6. z goes 0.5, −0.2, −0.73, −0.842: from a start at 1, four steps later it is nearly as far away, on the other side. The flat stretch wanted a lot of memory; this valley wanted very little. The right γ depends on the ground.
7. On the steep knob the push flips direction every time z₂ crosses the bottom, so the kept half works against it: z₂ goes 1, −1, 0, 0.5, −0.25, −0.125, 0.1875. On the gentle knob the push keeps pointing the same way, so the kept half adds to it and the speed builds, like the flat stretch: v goes 0.04, 0.0584, 0.0653, 0.0661.
8. First, the comparison is with the walker's best case (η = 1/51), because at η = 0.02 the walker never settles: its factor on the steep knob is −1, and it bounces +1, −1 forever. Second, γ = 0.9, the common choice, does worse than 0.5 on this bowl: about 90 steps.
9. On the exact ridge the slope is 0, so the push is 0. v starts at 0, and 0.9 × 0 = 0. Zero slope, zero velocity, nothing to keep: z₂ stays 0 forever. Momentum makes a small nudge grow faster; it can't make one out of nothing. That still takes the noise from Episode 10.
10. It is not a fix. From z = 2 the ball was carried over the hilltop into the deep valley. From z = −3, where the walker ends in the deep valley, the same ball rolled through it, over the hilltop at step 4, and settled in the shallow one. Momentum doesn't know which valley is better: being carried over a hilltop leads to the right valley only sometimes.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"A bad step size blows up."** A factor of exactly −1 keeps the size the same. At η = 0.02 the steep knob flips sign and never grows, so the walker bounces forever instead of blowing up. [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#stretched-bowl&m=3)
2. **"More memory is always better."** More memory helped on the flat stretch. But on the stretched bowl the best cell with γ above 0.8 needs 42 steps, twice the overall best of 20. [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#momentum-map&m=1)
3. **"On the ridge, momentum is much faster than the plain walker."** Speed is built from pushes, and on the ridge every push is 0. With a nudge of exactly 0, there is no wobble for the ball to grow. [Try it](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#saddle&m=3)

## Further reading

**Start here (beginner)**

- Gabriel Goh, ["Why Momentum Really Works"](https://distill.pub/2017/momentum/), *Distill* (2017): interactive figures of a ball rolling down a valley. Start with the figures; the later sections are harder.

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), [chapter 8](https://www.deeplearningbook.org/contents/optimization.html), §8.3.2 (momentum).
- Ruder, ["An overview of gradient descent optimization algorithms"](https://arxiv.org/abs/1609.04747), arXiv:1609.04747 (2016), §4.1 (momentum) and §4.6 (Adam).

**The papers**

- Polyak, "Some methods of speeding up the convergence of iteration methods", *USSR Computational Mathematics and Mathematical Physics* 4 (1964), [doi:10.1016/0041-5553(64)90137-5](https://doi.org/10.1016/0041-5553(64)90137-5): the heavy-ball method.
- Kingma and Ba, ["Adam: A Method for Stochastic Optimization"](https://arxiv.org/abs/1412.6980), arXiv:1412.6980 (2014): the optimizer most models train with today, which builds on momentum.

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 12".

## Corrections

None yet.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 12: Momentum, by Hand. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/NdmZ15SWEsU

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep12,
  author = {Espinoza, Mark D.},
  title  = {Episode 12: Momentum, by Hand},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/NdmZ15SWEsU}
}
```

</details>

---

**Previous:** [Episode 11, Where Gradient Descent Gets Stuck](https://youtu.be/eEh0VeqEbX4) · [episode page](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/)

**Next:** [Episode 13, Generalization](https://youtu.be/PQ_nZeg30SM) · [episode page](../Episode%2013%20-%20Generalization/). Why a low training loss, on its own, proves very little.

[← Back to the course](../README.md)
