# Episode 11 · Where Gradient Descent Gets Stuck

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/eEh0VeqEbX4) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/DWxaOB4jf2k)

<a href="https://youtu.be/eEh0VeqEbX4"><img src="thumbnail.png" width="560" alt="Watch Episode 11: Where Gradient Descent Gets Stuck"></a>

**Length:** 21:52 · **Part II:** How Machines Learn · **Math:** slope zero is not always the bottom, the factors 1 − 2η and 1 + 2η on a saddle, where a factored slope is zero, local and global minimum · **Code:** NumPy and matplotlib, runs anywhere

A loss curve starts at about 1, falls fast, and by step 4 it is within a hundredth of zero. Then it sits there, flat, all the way to step 11. Has training finished? No: a few steps later the curve bends, and by step 18 it has dropped right through the floor. It was never at the bottom. It was balanced almost exactly on a ridge, and for eight whole steps the loss curve couldn't tell the difference. That is the first puzzle of this episode. The second: two hikers start close together, one on each side of a small hilltop, with the same rule and the same step size. One finishes with a loss of 0. The other finishes with a loss of 27, and stays there for good. Neither made a mistake. This episode works both puzzles by hand, in three parts: the saddle and the flat stretch, two places that look finished and aren't; two valleys, and why the starting point decides where you end; and what noise does about it, with one myth.

> **How this episode teaches.** This one is built for a pencil. Eleven times, the video asks a question, shows everything you need on screen, and pauses for a few seconds so you can predict the answer before it is revealed. Two longer checks, one after each of the first two parts, ask you to pause and work a full problem. The notebook marks the same moments with **Predict first**.

> **Momentum moved.** Episode 10 promised momentum for this episode as well. Worked by hand it needed room, so it gets the next episode to itself: [Episode 12, Momentum, by Hand](../Episode%2012%20-%20Momentum%2C%20by%20Hand/).

**Practice and review:** [worksheet](worksheet.md) (pencil and paper, about 20 minutes) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 11 playground](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html): four scenes, *The saddle*, *Two valleys*, *The flat stretch* and *Which valley?*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/11/playground.html"><img src="playground.jpg" width="560" alt="The Episode 11 playground: The saddle · Two valleys · The flat stretch · Which valley?"></a>

## Before you watch

> **You will need:** [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/) (the factor that each step multiplies by) and, for Part 3, [Episode 10](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/) (mini-batch noise). Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (43 chapters)</summary>

- [0:00](https://youtu.be/eEh0VeqEbX4?t=0) Is this training finished? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#saddle&m=1)
- [0:38](https://youtu.be/eEh0VeqEbX4?t=38) It was balanced on a ridge
- [1:03](https://youtu.be/eEh0VeqEbX4?t=63) A second puzzle: two hikers
- [1:26](https://youtu.be/eEh0VeqEbX4?t=86) Episode 11: where gradient descent gets stuck
- [2:04](https://youtu.be/eEh0VeqEbX4?t=124) Three words: loss, slope, eta
- [2:46](https://youtu.be/eEh0VeqEbX4?t=166) Part 1: the saddle
- [3:24](https://youtu.be/eEh0VeqEbX4?t=204) The slopes, one per knob
- [4:05](https://youtu.be/eEh0VeqEbX4?t=245) One shrinks, one grows
- [4:32](https://youtu.be/eEh0VeqEbX4?t=272) One step, by hand
- [5:16](https://youtu.be/eEh0VeqEbX4?t=316) Your turn: step two
- [5:34](https://youtu.be/eEh0VeqEbX4?t=334) Step two: where we land
- [5:57](https://youtu.be/eEh0VeqEbX4?t=357) Guess: how many steps?
- [6:19](https://youtu.be/eEh0VeqEbX4?t=379) Why it takes 18 steps · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#saddle&m=2)
- [6:41](https://youtu.be/eEh0VeqEbX4?t=401) The loss column, and one caution
- [7:13](https://youtu.be/eEh0VeqEbX4?t=433) Start exactly on the ridge · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#saddle&m=5)
- [7:29](https://youtu.be/eEh0VeqEbX4?t=449) Never: slope zero is not a valley
- [8:03](https://youtu.be/eEh0VeqEbX4?t=483) The easy mistake: flat is not finished · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#flat-stretch&m=6)
- [8:34](https://youtu.be/eEh0VeqEbX4?t=514) The flat stretch: your turn · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#flat-stretch&m=1)
- [8:54](https://youtu.be/eEh0VeqEbX4?t=534) 10,000 steps · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#flat-stretch&m=2)
- [9:28](https://youtu.be/eEh0VeqEbX4?t=568) Check 1
- [9:58](https://youtu.be/eEh0VeqEbX4?t=598) Check 1: the answer
- [10:42](https://youtu.be/eEh0VeqEbX4?t=642) Part 2: two valleys
- [11:16](https://youtu.be/eEh0VeqEbX4?t=676) The slope, piece by piece
- [11:58](https://youtu.be/eEh0VeqEbX4?t=718) Where is the slope zero?
- [12:18](https://youtu.be/eEh0VeqEbX4?t=738) Three level places
- [12:47](https://youtu.be/eEh0VeqEbX4?t=767) Their heights, by hand
- [13:32](https://youtu.be/eEh0VeqEbX4?t=812) Deep valley, hilltop, shallow valley
- [13:50](https://youtu.be/eEh0VeqEbX4?t=830) Predict: which valley? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#two-valleys&m=1)
- [14:08](https://youtu.be/eEh0VeqEbX4?t=848) The walk from 0.5
- [14:51](https://youtu.be/eEh0VeqEbX4?t=891) Your turn: the other side · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#two-valleys&m=2)
- [15:11](https://youtu.be/eEh0VeqEbX4?t=911) The walk from -0.5
- [15:47](https://youtu.be/eEh0VeqEbX4?t=947) Global minimum and local minimum · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#basins&m=1)
- [16:19](https://youtu.be/eEh0VeqEbX4?t=979) Check 2 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#two-valleys&m=3)
- [16:46](https://youtu.be/eEh0VeqEbX4?t=1006) Check 2: the answer
- [17:25](https://youtu.be/eEh0VeqEbX4?t=1045) Part 3: what noise does
- [17:58](https://youtu.be/eEh0VeqEbX4?t=1078) Noise: both sides · [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#two-valleys&m=4)
- [18:32](https://youtu.be/eEh0VeqEbX4?t=1112) True or false?
- [18:46](https://youtu.be/eEh0VeqEbX4?t=1126) The myth: the case for
- [19:16](https://youtu.be/eEh0VeqEbX4?t=1156) The myth: the case against
- [20:01](https://youtu.be/eEh0VeqEbX4?t=1201) No memory vs a rolling ball
- [20:31](https://youtu.be/eEh0VeqEbX4?t=1231) Recap
- [21:00](https://youtu.be/eEh0VeqEbX4?t=1260) Try this week
- [21:29](https://youtu.be/eEh0VeqEbX4?t=1289) Next: momentum, by hand

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- Why slope zero does not mean you are at the bottom
- What a saddle is, why one knob shrinks while the other grows, and why a flat loss curve can fool you
- Why no learning rate is small enough to keep you on a ridge: the factor is 1 + 2η, bigger than 1 for every η above zero
- How to predict when the escape comes: 1.5 six times over is about 11, so z₂ gains a zero every six steps
- Why a flat stretch crawls, and why halving η there doubles the wait
- How to find where a curve is level from its factored slope, and tell valleys from a hilltop by their heights
- What local minimum and global minimum mean, and why the starting point decides which one you reach
- What mini-batch noise helps with (a nudge off a ridge) and what it does not (the flat stretch, the deep valley)

## Key ideas

> **In plain words.** Picture a hiker in fog who can only feel the ground under their feet, and who stops or slows down wherever it feels flat. Flat can be the bottom of a valley, but it can also be the middle of a potato chip, a long gentle road, or a valley that is not the deepest. The slope alone cannot tell these apart, so where the hiker starts decides which one they meet.

<!--fig new:ep11-saddle-cuts | Cut the saddle z₁² − z₂² along each knob (η = 0.25, the run from (1, 0.001)). Top: along z₁ it is a valley, and each step multiplies z₁ by ½: 1, 0.5, 0.25 at steps 0, 1, 2. Bottom: along z₂ it is a hill, and each step multiplies z₂ by 1.5: 0.657, 0.985, 1.48 at steps 16, 17, 18. The middle is level in both cuts: the bottom of one, the top of the other.-->

- Gradient descent stops wherever the slope is zero, and that is not always the bottom. This episode shows three places that look finished and aren't: a saddle, a flat stretch, and a valley that is not the deepest.
- The saddle is the loss z₁² − z₂². z₁² is a valley, like Episode 9's; −z₂² is that valley flipped upside down, a hill. The slopes are 2z₁ and −2z₂. Right in the middle the ground is level in every direction. The line where z₂ = 0 is the ridge.
- With η = 0.25, each step halves z₁ and multiplies z₂ by 1.5. Two factors: ½ and 1.5. In Episode 9 a factor bigger than 1 meant the step was too big, and a smaller η fixed it. Not here: this factor is 1 + 2η, bigger than 1 for any η above zero. On a hill, no step size is small enough; a smaller η only makes the escape slower.
- Start a thousandth off the ridge, at (1, 0.001). The loss falls from 1 and stays within 0.01 of zero from step 4 to step 11, while z₂ quietly grows. z₂ passes 1 at step 18, and the loss is about −2.2. Why 18: 1.5 six times over is about 11, so every six steps z₂ gains a zero, and 0.001 needs three zeros.
- Start exactly on the ridge, z₂ = 0, and it never leaves: 1.5 × 0 = 0. The point slides to the middle, where both slopes are zero. The slope is zero, but this is not a valley. A smaller nudge only delays things: from one millionth the exact count is 35 steps. Any nudge at all gets you off; only a perfect balance stays.
- An easy mistake: seeing a loss curve go flat and deciding training is done. A flat curve says the steps have stopped helping. It doesn't say why. While the loss sat flat, z₂ never stopped growing. Before you call it finished, check whether the knobs are still moving.
- On a flat stretch, with slope 0.001 everywhere and η = 0.1, one step moves 0.0001, so a distance of 1 takes 10,000 steps. Nothing grows here; every step is the same tiny size. Halve η, and 10,000 steps become 20,000: Episode 9's myth, "a smaller learning rate is always safer", with a number on it.
- The two-valley curve is 3z⁴ + 4z³ − 12z² + 32. Its slope factors into 12z (z − 1)(z + 2), which is zero as soon as any one piece is zero: at z = −2, 0 and 1. Their heights are 0, 32 and 27: a deep valley, a hilltop and a shallow valley.
- With η = 0.01, a start at z = 0.5 steps to 0.575 and settles at z = 1, loss 27. A start at z = −0.5 steps to −0.635 and settles at z = −2, loss 0. The starts are a distance of 1 apart. Nothing in the rule knows the other valley exists: each step only asks which way is down, right here.
- The lowest point of all is the global minimum. A valley that is only the lowest in its own neighborhood is a local minimum. 3Blue1Brown: there is "no guarantee that the local minimum you land in will be the smallest possible value for the cost function".
- Mini-batch noise (Episode 10) is a nudge, not a cure. On the toy ridge the jiggle is the nudge, but getting away from a real saddle can still be slow. Ruder's survey gives both sides: the noise "enables it to jump to new and potentially better local minima", and the same noise "complicates convergence to the exact minimum". It does nothing for the flat stretch, and it is no promise of the deep valley.
- The myth: "gradient descent always reaches the best answer." False, but there is a real case for it. Ruder: batch gradient descent is "guaranteed to converge to the global minimum for convex error surfaces". Converge means settle; convex means one bowl, no other dips. The case against is this episode.
- How bad is it for real models? Ruder reports that Dauphin and colleagues argue the difficulty comes "not from local minima but from saddle points". Goodfellow, Bengio and Courville (2016) start from the worry, that local minima "can be problematic if they have high cost in comparison to the global minimum", and then offer some comfort: experts, they wrote, "now suspect" that for large enough networks "most local minima have a low cost function value". Suspect is not a proof.

## Worked by hand

**The saddle.** Loss z₁² − z₂², slopes 2z₁ and −2z₂, η = 0.25, start (1, 0.001).

<sub>Watch this part: [2:46 Part 1: the saddle](https://youtu.be/eEh0VeqEbX4?t=166) · [3:24 The slopes, one per knob](https://youtu.be/eEh0VeqEbX4?t=204)</sub>

> **In plain words.** A saddle is a potato chip: it curves up in one direction and down in the other. Stand in the middle and the ground is level, but one knob feels a valley pulling it in while the other feels a hilltop pushing it out. So each step shrinks one knob by a fixed share and grows the other by a fixed share.

**Step 1.**

<sub>Watch this part: [4:32 One step, by hand](https://youtu.be/eEh0VeqEbX4?t=272)</sub>

| Knob | Slope | A quarter of it | New value |
|:--:|:--:|:--:|:--:|
| z₁ | 2 × 1 = 2 | 0.5 | 1 − 0.5 = **0.5** |
| z₂ | −2 × 0.001 = −0.002 | −0.0005 | 0.001 − (−0.0005) = **0.0015** |

The new loss is 0.5² = 0.25 (z₂ is far too small to matter): from 1, down to a quarter. Step 2: z₁ = 0.25, z₂ = 0.00225, loss 0.25² = 1/16 ≈ 0.06.

**What to notice:** the same rule gave opposite results. z₁ lost half of itself and z₂ gained half of itself. The difference is the sign in front: the slope 2z₁ points the same way as z₁, so the step takes some of z₁ away, while −2z₂ points against z₂, so the step adds to it.

<details class="deeper"><summary>Going deeper: where 1 − 2η and 1 + 2η come from</summary>

**Where the two factors come from.** Near a level point m, a smooth loss is close to f(m) + ½(z − m)ᵀC(z − m), where C is the matrix of second partials, the curvature (written C, as in [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/), because H is entropy in this series). Along each direction that C only stretches, by an amount c, a step multiplies the distance from m by 1 − ηc. Here c = +2 along z₁ and −2 along z₂, giving 1 − 2η and 1 + 2η; [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/)'s valley κz² has c = 2κ, which is where its factor 1 − 2ηκ comes from. Any c < 0 gives a factor above 1 for every η > 0. This is exact for a loss that is purely quadratic, like this saddle or Episode 9's valley; for any other loss, including the two-valley curve below, it holds only near m.

</details>

**The whole run.** z₁ is halved and z₂ is multiplied by 1.5, every step.

<sub>Watch this part: [6:41 The loss column, and one caution](https://youtu.be/eEh0VeqEbX4?t=401)</sub>

> **In plain words.** Now repeat the step and write down every row. One knob keeps shrinking and the other keeps growing, each by a fixed share per step. The loss column combines them, z₁² minus z₂², so it shows only the net of the two.

| Step | z₁ | z₂ | Loss |
|:--:|:--:|:--:|:--:|
| 0 | 1 | 0.001 | 1.000 |
| 1 | 0.5 | 0.0015 | 0.250 |
| 2 | 0.25 | 0.00225 | 0.062 |
| 3 | 0.125 | 0.0034 | 0.016 |
| 4 | 0.0625 | 0.0051 | 0.004 |
| 6 | 0.016 | 0.011 | 0.000 |
| 8 | 0.004 | 0.026 | −0.001 |
| 11 | 0.000 | 0.086 | −0.007 |
| 12 | 0.000 | 0.130 | −0.017 |
| 16 | 0.000 | 0.657 | −0.431 |
| 17 | 0.000 | 0.985 | −0.971 |
| 18 | 0.000 | **1.48** | **−2.18** |

From step 4 to step 11 the loss is within 0.01 of zero: eight steps that look finished. One caution: a real loss can't go below zero (squared errors and surprisal never do). This toy landscape has no floor, so read the number as height and stop the table here.

**What to notice:** read the columns one at a time. z₁ falls by half at every step and z₂ grows by half at every step, even across the rows the table skips. The loss, z₁² − z₂², is one falling piece minus one rising piece.

<!--fig new:ep11-looks-finished | The same run, two views of the same steps. Top: the loss sits within 0.01 of zero from step 4 to step 11 (shaded), then drops to −2.18 at step 18. Bottom, on a log scale where each gridline is 100 times the last: z₁ halves at every step, and z₂ is multiplied by 1.5 at every step, 17 times bigger between step 4 and step 11.-->

**Why 18.** 1.5 × 1.5 × 1.5 × 1.5 × 1.5 × 1.5 ≈ 11, call it 10: every 6 steps, z₂ gains a zero. 0.001 → 0.01 → 0.1 → 1 is three zeros, and 3 × 6 = 18.

<sub>Watch this part: [6:19 Why it takes 18 steps](https://youtu.be/eEh0VeqEbX4?t=379)</sub>

**The start decides the wait.**

<sub>Watch this part: [7:13 Start exactly on the ridge](https://youtu.be/eEh0VeqEbX4?t=433)</sub>

| Starting z₂ | Zeros to gain | Steps until z₂ passes 1 |
|:--:|:--:|:--:|
| 0.001 | 3 | 18 |
| 0.000001 | 6 | 35 (about 6 × 6) |
| 0 exactly | | never: 1.5 × 0 = 0 |

**What to notice:** twice as many zeros to gain (3, then 6) takes almost twice the steps (18, then 35). The last row is a different kind of answer: not a bigger number, but no number at all.

<details class="deeper"><summary>Going deeper: where the nudge comes from</summary>

**Where the nudge comes from.** On a real run nobody sets z₂ to 0.001. Mini-batch noise can do it ([Episode 10](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/)): the batch slope is usually a little off, in a random direction, and its average is the true slope. One such push puts z₂ off zero, and the factor 1 + 2η does the rest. In the notebook's seeded stand-in (a random error of about a millionth added to the z₂ slope, not a real mini-batch), every one of the 200 runs from exactly z₂ = 0 got off the ridge (z₂ passed 1 in size) after 35 to 51 steps, about half to each side. Ruder (§3) notes that saddle points are usually surrounded by a plateau where the gradient is close to zero in every direction, which makes them hard for stochastic gradient descent to leave.

</details>

**The flat stretch.** Slope 0.001 everywhere, η = 0.1: one step = 0.1 × 0.001 = 0.0001, so a distance of 1 takes **10,000** steps. With η = 0.05: **20,000**.

<sub>Watch this part: [8:34 The flat stretch: your turn](https://youtu.be/eEh0VeqEbX4?t=514) · [8:54 10,000 steps](https://youtu.be/eEh0VeqEbX4?t=534)</sub>

<details class="deeper"><summary>Going deeper: when the count holds</summary>

**When the count holds.** Distance ÷ one step works only while the slope stays the same all the way. Real plateaus are rarely so even: the slope can grow or shrink along the road, and the count says nothing about what lies at the far end. Noise does not shorten it either: in the notebook, 10,000 noisy steps still cover a distance of about 1. [Episode 12](../Episode%2012%20-%20Momentum%2C%20by%20Hand/) asks what a rolling ball does on this same flat stretch.

</details>

**Check 1.** Same saddle, η = 0.5, start (1, 0.01). For z₁, take away η × 2z₁: 0.5 × 2 = 1, so all of it goes and the factor is 0. For z₂, all of it is added and the factor is 2. z₁ lands on 0 in a single step. z₂ doubles: 0.01, 0.02, 0.04, 0.08 after three steps. With η = 0.25, the same three steps reach only about 0.03. Here the bigger step left the saddle faster; don't push it, though: at η = 1, Episode 9's valley bounces forever.

<sub>Watch this part: [9:28 Check 1](https://youtu.be/eEh0VeqEbX4?t=568) · [9:58 Check 1: the answer](https://youtu.be/eEh0VeqEbX4?t=598)</sub>

**Two valleys: the slope, piece by piece.** The loss is 3z⁴ + 4z³ − 12z² + 32. The pattern from Episode 5: bring the power down to the front, and lower the power by one.

<sub>Watch this part: [11:16 The slope, piece by piece](https://youtu.be/eEh0VeqEbX4?t=676) · [11:58 Where is the slope zero?](https://youtu.be/eEh0VeqEbX4?t=718)</sub>

> **In plain words.** Now the landscape has a hilltop between two valleys, with one knob to walk along. To find where the ground is level, we write the slope as a product of pieces, which makes the zeros easy to read off.

| Piece | Its slope |
|:--:|:--:|
| 3z⁴ | 3 × 4z³ = 12z³ |
| 4z³ | 4 × 3z² = 12z² |
| −12z² | −12 × 2z = −24z |
| 32 | 0 |

12z³ + 12z² − 24z = 12z (z² + z − 2) = **12z (z − 1)(z + 2)**. It is zero when z = 0, when z = 1, or when z = −2.

**What to notice:** each slope is one power lower than its piece (z⁴ gives z³, z³ gives z², z² gives z), and the 32 has no slope at all: a constant never changes, however far z moves.

<details class="deeper"><summary>Going deeper: how many level places?</summary>

**How many level places?** A loss that is a polynomial of degree n has a slope of degree n − 1, which can be zero in at most n − 1 places. This loss has degree 4, so at most three, and it has all three. The +32 only lifts the curve so that its lowest point is 0, like a real loss; it moves no level place. A real model has millions of knobs and no formula to factor, so this one-knob curve only shows the idea.

</details>

**Their heights.**

<sub>Watch this part: [12:47 Their heights, by hand](https://youtu.be/eEh0VeqEbX4?t=767) · [13:32 Deep valley, hilltop, shallow valley](https://youtu.be/eEh0VeqEbX4?t=812)</sub>

| z | Work | Loss | What it is |
|:--:|---|:--:|---|
| −2 | 3 × 16 = 48; 4 × (−8) = −32; 12 × 4 = 48 (subtract); 48 − 32 = 16; 16 − 48 = −32; −32 + 32 | **0** | deep valley (global minimum) |
| 0 | every term with a z disappears | **32** | hilltop |
| 1 | 3 + 4 = 7; 7 − 12 = −5; −5 + 32 | **27** | shallow valley (local minimum) |

**What to notice:** at z = 0 every term with a z disappears, so the height is just the constant, 32. At z = −2 four large terms, 48, −32, −48 and +32, cancel exactly to 0.

<!--fig new:ep11-two-valleys | The curve and its slope on the same z axis. The slope, 12z (z − 1)(z + 2), crosses zero at z = −2, 0 and 1. On the curve those are the deep valley (loss 0), the hilltop (loss 32) and the shallow valley (loss 27).-->

**The first step of each walk, η = 0.01.**

<sub>Watch this part: [14:08 The walk from 0.5](https://youtu.be/eEh0VeqEbX4?t=848) · [15:11 The walk from -0.5](https://youtu.be/eEh0VeqEbX4?t=911)</sub>

> **In plain words.** Two hikers start a distance of 1 apart, one on each side of the hilltop. Each feels the slope under their feet and steps downhill, which for both means away from the hilltop, toward their own side.

| Start | 12z | × (z − 1) | × (z + 2) = slope | Downhill | Step | Lands at | Settles at |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 0.5 | 6 | 6 × (−0.5) = −3 | −3 × 2.5 = **−7.5** | right | 0.075 | **0.575** | z = 1, loss 27 |
| −0.5 | −6 | −6 × (−1.5) = 9 | 9 × 1.5 = **13.5** | left | 0.135 | **−0.635** | z = −2, loss 0 |

Downhill points away from 0 on both sides. That is what makes 0 a hilltop.

**What to notice:** the two slopes have opposite signs, so the two steps go in opposite directions. The steps differ in size too, because the ground is steeper at −0.5 than at 0.5.

<!--fig new:ep11-two-walks | The two walks on the curve, η = 0.01. The first steps, 0.075 from 0.5 and 0.135 from −0.5, are too short to draw apart from the starts at this scale. Each walk keeps going downhill, away from the hilltop, and settles in a different valley: z = 1 (loss 27) and z = −2 (loss 0).-->

**Check 2.** Start at z = 2, η = 0.01. 12 × 2 = 24; z − 1 = 1; z + 2 = 4; 24 × 4 = 96. One hundredth of 96 is 0.96, so the step lands at 1.04, right beside the shallow valley, and that is where it settles: loss 27. To reach loss 0: a different starting point; a bigger step that happens to jump the hilltop (luck, not a plan); or something that carries us over the hilltop instead of stopping at the first level place. Whether it carries us to the right valley is another question.

<sub>Watch this part: [16:19 Check 2](https://youtu.be/eEh0VeqEbX4?t=979) · [16:46 Check 2: the answer](https://youtu.be/eEh0VeqEbX4?t=1006)</sub>

## Key terms

| Term | Meaning |
|---|---|
| Loss | How wrong the model is. Picture it as your height on a landscape |
| Slope | Nudge a knob a little: how fast does the loss change? Positive means uphill in that direction (Episode 5) |
| Step size, η (eta) | The learning rate: how big a step we take (Episode 9) |
| Factor | The number each step multiplies by (Episode 9) |
| Saddle | Ground that curves up in one direction and down in another, like a potato chip. Level in the middle, but not a valley |
| Ridge | The line along the top of the saddle's hill (z₂ = 0) |
| Flat stretch | A long stretch of ground with a tiny slope, where every step is tiny |
| Global minimum | The lowest point of all |
| Local minimum | A valley that is only the lowest in its own neighborhood |
| Converge | Settle |
| Convex | The math word for one bowl, no other dips |
| Cost | Another word for loss (Goodfellow, Bengio and Courville's word) |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, prints each line of the worksheet with exact fractions, plots the loss curve that looks finished, the two-valley curve with both walks and the noisy runs off the ridge, and checks every value with an `assert`. Where the video pauses, the notebook says **Predict first**. It runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| 1 | The saddle: the loss curve up to step 11 (plot), the slopes checked against a numerical nudge, the two factors and 1 + 2η for smaller and smaller η, steps one and two by hand, why 18, the whole table and the full curve (plots), and a start exactly on the ridge | ½ and 1.5 · 0.5, 0.0015 · 0.25, 0.00225 · 18 · 1.5⁶ ≈ 11 · steps 4 to 11 · −2.2 · never · 35 |
| 2 | The flat stretch, walked one step at a time | 0.0001 · 10,000 · 20,000 |
| 3 | Check 1: the same saddle with η = 0.5 | 0 and 2 · 0.08 · about 0.03 |
| 4 | Two valleys: the slope piece by piece and its factored form, checked exactly and against a numerical nudge; the three level places; their heights by hand; the walk from each side of the hilltop (plot) | 12z (z − 1)(z + 2) · −2, 0, 1 · 0, 32, 27 · 0.5 → 0.575 · −0.5 → −0.635 · 1 and −2 |
| 5 | Check 2: the walk from z = 2, and what a bigger step does from the same start | 96 · 1.04 · 27 |
| 6 | Noise: a start exactly on the ridge with tiny random nudges, 200 seeded runs (plot); the flat stretch with the same kind of noise; and the myth: one bowl against two valleys from 51 starts | a nudge, not a cure |
| 7 | Try it: a smaller nudge, starts between −3 and 2, and one step from z = −3 by hand, each with a self-check | your numbers |
| Recap | The sections the get-ahead notebook carried: the learning rate (Episode 9), mean versus sum and mini-batches (Episode 10) | Episodes 9 and 10 |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 11 - Where Gradient Descent Gets Stuck/notebook.ipynb"
# PASS  Episode 11 - Where Gradient Descent Gets Stuck/notebook.ipynb
```

## Try it

A pencil and a quarter of an hour.

1. In the notebook, run the saddle, then make the starting nudge smaller and watch the escape come later (`my_nudge`, `my_guess_steps`).
2. Start the two-valley curve from a few places between −3 and 2, and guess the ending before you run it (`my_starts`, `my_guesses`).
3. By hand, take one step from z = −3 with η = 0.01, and notice where it lands (`my_slope`, `my_landing`). The answer is in the notebook.

The one mistake to avoid: reading a flat loss curve as finished.

## Check your understanding

1. On the saddle z₁² − z₂² with η = 0.25, what does each step do to z₁ and to z₂? Why can't a smaller η fix the factor on z₂?
2. From (1, 0.001), the loss stays within 0.01 of zero from step 4 to step 11. Was training finished? What would have told you?
3. Why does z₂ pass 1 at about step 18? About how many steps from a start of one millionth?
4. Start exactly on the ridge, z₂ = 0. What happens, and why is the middle of the saddle not a valley?
5. On a flat stretch with slope 0.001 and η = 0.1, how many steps does a distance of 1 take? What happens if you halve η?
6. Same saddle, but η = 0.5 and a start at (1, 0.01). What are the two factors, where is z₁ after one step, and what is z₂ after three?
7. The slope of the two-valley curve is 12z (z − 1)(z + 2). Where is it zero, and how do you tell which of those places are valleys?
8. With η = 0.01, where does one step land from z = 0.5, and from z = −0.5? Where does each walk end?
9. From z = 2 with η = 0.01: what is the slope, where does one step land, and what would have to change to reach loss 0?
10. "Gradient descent always reaches the best answer." True or false? What is the case for it, and what does mini-batch noise change?

<details><summary>Answers</summary>

1. z₁ is halved (it becomes z₁ − ¼ × 2z₁) and z₂ is multiplied by 1.5 (subtracting a quarter of −2z₂ adds half of it). The z₂ factor is 1 + 2η, which is bigger than 1 for any η above zero. On a hill, no step size is small enough; a smaller η only makes the escape slower.
2. No. It was balanced almost exactly on a ridge, and by step 18 the loss had dropped to about −2.2. A flat curve says the steps have stopped helping, not why. The knobs would have told you: while the loss sat flat, z₂ never stopped growing.
3. 1.5 six times over is about 11, call it 10, so every six steps z₂ gains a zero. From 0.001 it needs three zeros: 3 × 6 = 18. From one millionth it needs six zeros, about 6 × 6; the exact count is 35 steps.
4. It never leaves: 1.5 × 0 = 0, step after step, while z₁ keeps halving toward the middle. At the middle both slopes are zero, but the ground falls away along z₂, so it is not a valley. Any nudge at all gets you off; only a perfect balance stays.
5. One step is 0.1 × 0.001 = 0.0001, so a distance of 1 takes 10,000 steps. Nothing grows here, so every step is the same tiny size. Halve η and it takes 20,000.
6. For z₁: 0.5 × 2 = 1, so all of it is taken away and the factor is 0. For z₂ all of it is added: the factor is 2. z₁ is 0 after one step. z₂ goes 0.01, 0.02, 0.04, 0.08. (With η = 0.25, three steps reach only about 0.03.)
7. A product is zero as soon as any one piece is zero, and only then: 12z = 0 at z = 0, z − 1 = 0 at z = 1, z + 2 = 0 at z = −2. The slope is zero at all three, so it cannot tell them apart; their heights can. The loss is 0 at −2 (deep valley), 32 at 0 (hilltop) and 27 at 1 (shallow valley).
8. From 0.5: 12 × 0.5 = 6; 6 × (−0.5) = −3; −3 × 2.5 = −7.5. A negative slope means downhill is to the right; the step is 0.075, to 0.575, and the walk settles at z = 1, loss 27. From −0.5: −6 × (−1.5) = 9; 9 × 1.5 = 13.5. Positive, so downhill is to the left; the step is 0.135, to −0.635, and the walk settles at z = −2, loss 0.
9. 12 × 2 = 24; 24 × 1 × 4 = 96. One hundredth of 96 is 0.96, so it lands at 1.04 and settles in the shallow valley, loss 27. To reach 0: a different starting point; a bigger step that happens to jump the hilltop (luck, not a plan); or something that carries us over the hilltop, though whether it carries us to the right valley is another question.
10. False. The case for it: on a single bowl, with a small enough step, it does. Ruder writes that batch gradient descent is "guaranteed to converge to the global minimum for convex error surfaces". The case against: a ridge and a shallow valley, where it stops short, and a flat stretch, where it crawls. Noise can nudge you off a ridge, and at a fixed step size it keeps you from settling exactly; it does nothing for the flat stretch and is no promise of the deep valley.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"A smaller η keeps the walker safely on the ridge."** A smaller η feels safer. But z₂'s factor is 1 + 2η, which stays above 1 for every η above 0: at η = 0.1 it still passes 1 after 38 steps, and at η = 0.01 after 349 steps. It only comes later. [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#saddle&m=3)
2. **"Half the learning rate means half the steps."** It is the other way round: a shorter step needs more of them. Half the step means twice the steps. [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#flat-stretch&m=3)
3. **"Exactly on the hilltop, the walker rolls into the deep valley, the better one."** At exactly z = 0 the slope is 0, so the step is 0 and nothing pulls it either way. [Try it](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html#two-valleys&m=5)

## Further reading

**Start here (beginner)**

- 3Blue1Brown, [Gradient descent, how neural networks learn](https://www.3blue1brown.com/lessons/gradient-descent) (*Neural networks*, chapter 2): there is no guarantee that the minimum you land in is the lowest.

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), [chapter 8](https://www.deeplearningbook.org/contents/optimization.html): §8.2.2 (local minima) and §8.2.3 (plateaus, saddle points and other flat regions).
- Ruder, ["An overview of gradient descent optimization algorithms"](https://arxiv.org/abs/1609.04747), arXiv:1609.04747 (2016), §2.1, §2.2 and §3 (challenges).

**The paper**

- Dauphin, Pascanu, Gulcehre, Cho, Ganguli and Bengio, ["Identifying and attacking the saddle point problem in high-dimensional non-convex optimization"](https://arxiv.org/abs/1406.2572), arXiv:1406.2572 (2014).

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 11".

## Corrections

None yet.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 11: Where Gradient Descent Gets Stuck. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/eEh0VeqEbX4

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep11,
  author = {Espinoza, Mark D.},
  title  = {Episode 11: Where Gradient Descent Gets Stuck},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/eEh0VeqEbX4}
}
```

</details>

---

**Previous:** [Episode 10, Gradient Descent, Part 2: Mean vs Sum, and Mini-batches](https://youtu.be/775cpR2pelw) · [episode page](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/)

**Next:** [Episode 12, Momentum, by Hand](https://youtu.be/NdmZ15SWEsU) · [episode page](../Episode%2012%20-%20Momentum%2C%20by%20Hand/). A rolling ball doesn't forget: it carries its speed from one moment into the next. What that does on this episode's flat stretch, its saddle and its two valleys, worked by hand.

[← Back to the course](../README.md)
