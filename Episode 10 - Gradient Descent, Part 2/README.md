# Episode 10 · Gradient Descent, Part 2: Mean vs Sum, and Mini-batches

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/775cpR2pelw) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/ADgzE4Fm898)

<a href="https://youtu.be/775cpR2pelw"><img src="thumbnail.png" width="560" alt="Watch Episode 10: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches"></a>

**Length:** 17:47 · **Part II:** How Machines Learn · **Math:** the slope of an average is the average of the slopes, η on the sum acts like N × η on the mean, variance ∝ 1/batch size · **Code:** NumPy and matplotlib, runs anywhere

Take Episode 7's three dots and line A, and take one step of gradient descent with a step size of 0.1. The loss falls from 1/3 to about 0.133: a calm step. Now change one word in how the loss is written. Instead of averaging the three penalties, add them up. Same dots, same line, same step size, and the loss goes to 1.2, then 5.95, then 31.7. One word turned a calm walk into an explosion. That is the first puzzle of this episode. The second: a real language model learns from billions of words, yet it never looks at all of them before taking a step. It grabs a small handful, steps, and grabs another, like a chef who tastes a chunky stew by the spoonful instead of eating the whole pot. This episode works both puzzles by hand: the gradient one dot at a time, the mean and the sum side by side, why adding makes the valley N times as steep, and then mini-batches, where a random handful is usually off on any one draw, right on average, and noisy in a way you can measure with a pencil.

> **How this episode teaches.** This one is built for a pencil. Before each result, the video asks a question, shows everything you need on screen, and pauses for a few seconds so you can predict the answer before it is revealed. Two longer checks, one at the end of each part, ask you to pause and work a full problem. The notebook marks the same moments with **Predict first**.

**Practice and review:** [worksheet](worksheet.md) (pencil and paper, about 20 minutes) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 10 playground](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html): three scenes, *Mean or sum*, *Mini-batches* and *The jiggle*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/10/playground.html"><img src="playground.jpg" width="560" alt="The Episode 10 playground: Mean or sum · Mini-batches · The jiggle"></a>

## Before you watch

> **You will need:** [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/) (the learning rate and the valley κz²) and [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/) (the loss on three dots, and why it is a mean). Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (37 chapters)</summary>

- [0:00](https://youtu.be/775cpR2pelw?t=0) Intro, then: an experiment. Take a guess
- [0:45](https://youtu.be/775cpR2pelw?t=45) One word, and the loss explodes
- [1:08](https://youtu.be/775cpR2pelw?t=68) Second puzzle: a chef tasting stew
- [1:39](https://youtu.be/775cpR2pelw?t=99) Two parts today
- [2:11](https://youtu.be/775cpR2pelw?t=131) Reminder: the steeper the valley, the smaller the safe step
- [2:46](https://youtu.be/775cpR2pelw?t=166) Part 1: the slope of an average
- [3:20](https://youtu.be/775cpR2pelw?t=200) The slope for one dot, piece by piece
- [3:59](https://youtu.be/775cpR2pelw?t=239) Dot 3 by hand: 6 for W, 2 for β
- [4:32](https://youtu.be/775cpR2pelw?t=272) Your turn: dot 1
- [4:44](https://youtu.be/775cpR2pelw?t=284) One gradient per dot
- [5:06](https://youtu.be/775cpR2pelw?t=306) Mean vs sum: same direction, 3× longer
- [5:37](https://youtu.be/775cpR2pelw?t=337) One step with the mean: a calm step · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=1)
- [6:03](https://youtu.be/775cpR2pelw?t=363) Your turn: the sum step
- [6:23](https://youtu.be/775cpR2pelw?t=383) The sum step by hand: we flew over the valley · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=2)
- [6:59](https://youtu.be/775cpR2pelw?t=419) Why it exploded: a valley N times as steep · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=3)
- [7:36](https://youtu.be/775cpR2pelw?t=456) The rule: η on the sum = N × η on the mean · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=4)
- [8:01](https://youtu.be/775cpR2pelw?t=481) A teacher and the class average
- [8:35](https://youtu.be/775cpR2pelw?t=515) In real code, and the common mistake · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=6)
- [8:58](https://youtu.be/775cpR2pelw?t=538) Check 1: four copies of one valley · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=5)
- [9:25](https://youtu.be/775cpR2pelw?t=565) Check 1: the answer
- [9:59](https://youtu.be/775cpR2pelw?t=599) Part 2: billions of terms
- [10:25](https://youtu.be/775cpR2pelw?t=625) Stir, spoonful, step: the mini-batch
- [10:54](https://youtu.be/775cpR2pelw?t=654) Wrong direction? Quick steps, leaning downhill
- [11:28](https://youtu.be/775cpR2pelw?t=688) A mini-batch of one, by hand
- [12:00](https://youtu.be/775cpR2pelw?t=720) 60 draws: the average settles on 2 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=1)
- [12:16](https://youtu.be/775cpR2pelw?t=736) Unbiased, and why the chef has to stir
- [12:42](https://youtu.be/775cpR2pelw?t=762) The cost: variance, by hand · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=2)
- [13:15](https://youtu.be/775cpR2pelw?t=795) Your turn: two dots per batch · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=3)
- [13:37](https://youtu.be/775cpR2pelw?t=817) Nine pairs: half the variance
- [14:16](https://youtu.be/775cpR2pelw?t=856) The typical miss shrinks slowly · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=4)
- [14:39](https://youtu.be/775cpR2pelw?t=879) 100× the work for 10× the precision · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=5)
- [14:59](https://youtu.be/775cpR2pelw?t=899) Check 2: your turn again · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=6)
- [15:21](https://youtu.be/775cpR2pelw?t=921) Check 2: the answer
- [15:53](https://youtu.be/775cpR2pelw?t=953) A surprise at the bottom: the jiggle never stops · [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#jiggle&m=2)
- [16:31](https://youtu.be/775cpR2pelw?t=991) Recap
- [16:58](https://youtu.be/775cpR2pelw?t=1018) Try this week
- [17:24](https://youtu.be/775cpR2pelw?t=1044) Next: where gradient descent gets stuck

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- Why the slope of an average is the average of the slopes, so the gradient can be found one dot at a time
- How to compute one dot's slopes by hand: −2 × input × error for W, and −2 × error for β
- Why the gradient of the sum points the same way as the gradient of the mean, and is exactly N times longer
- Why the same step size, 0.1, is calm on the mean and explosive on the sum, and how to predict that before running anything
- Why the mean is the usual default, and the common mistake of copying a learning rate without checking mean versus sum
- What a mini-batch is, what stochastic means, and why a random handful is unbiased: usually off on any one draw, right on average
- How to measure the noise with the variance, why it falls like 1/batch size, and why the typical miss shrinks more slowly
- Why a mini-batch step still moves at the very bottom, and why the learning rate is lowered over time

## Key ideas

> **In plain words.** A teacher can plan tomorrow's lesson from the class average of today's quiz or from the total of everyone's missed points. The total says the same thing, only N times louder, so reacting to it as if it were the average overshoots. And a chef tastes one spoonful, not the whole pot, and stirs first so that the spoonful is a fair sample.

- The loss is the average of N penalties, one per dot: its error, squared. Nudge W, and each penalty changes by its own slope, so their average changes by the average of those slopes. The slope of an average is the average of the slopes.
- Error means the dot's height minus the line's height. For one dot, the slope with respect to W is −2 × input × error, and with respect to β it is −2 × error. A dot the line already hits has error 0, so it does not pull at all.
- On line A the three gradients are (0, 0), (0, 0) and (6, 2). Their mean is (2, 2/3); their sum is (6, 2). Same direction, exactly 3 times longer: 3, because there are three dots.
- Adding instead of averaging multiplies every slope by N. That makes the valley N times as steep, and Episode 9's sentence applies: the steeper the valley, the smaller the safe step. For the three dots the safe limit is about 0.18 for the mean and about 0.06 for the sum. A step size of 0.1 sits right between them.
- Said another way: a step size on the sum acts like N times that step size on the mean. So 0.1 on the sum of 3 dots acts like 0.3 on the mean, past the limit of 0.18.
- The mean is the usual default because the same step size keeps working when the amount of data changes. PyTorch's cross-entropy loss averages by default (`reduction='mean'`); not every piece of code does.
- For a language model, N is billions. Ruder's survey: batch gradient descent "can be very slow and is intractable for datasets that do not fit in memory", and mini-batch gradient descent "is typically the algorithm of choice". A mini-batch is a small random handful; the full batch is all N terms; stochastic just means random.
- A mini-batch gradient is unbiased. Draw one of the W slopes 0, 0, 6 at random: you never get the full gradient, 2, but the long-run average is exactly 2. It needs random picks: the chef has to stir.
- The cost is noise. The variance of one draw is 8; with two per batch it is 4; with eight it is 1. The variance falls like 1/batch size, but the typical miss is its square root: about 2.8, then 2, then 1. Goodfellow, Bengio and Courville: 100× more examples cut the standard error only 10×. Many quick steps beat a few perfect ones.
- At the best line, line B, the full gradient is 0, but no single dot's slope is. A mini-batch step still moves at the bottom, and the noise "does not vanish even when we arrive at a minimum" (Goodfellow et al.), so the learning rate is lowered over time.

## Worked by hand

**The data.** Dots (1, 2), (2, 4), (3, 5), so N = 3. The model is ŷ = W·u + β. Line A is W = 2, β = 0: its errors are 0, 0, −1, and its loss is 1/3.

**One dot's slopes on line A.** Error = the dot's height − the line's height.

<sub>Watch this part: [3:20 The slope for one dot, piece by piece](https://youtu.be/775cpR2pelw?t=200) · [3:59 Dot 3 by hand: 6 for W, 2 for β](https://youtu.be/775cpR2pelw?t=239)</sub>

> **In plain words.** Think of each dot as tugging the line toward itself. The error says how far the line misses the dot and in which direction, and the tug grows in proportion to it. For the tilt W, the same miss tugs harder at a dot with a bigger input.

| Dot | Line says | Dot is at | Error | W slope: −2 × input × error | β slope: −2 × error |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | 2 | 2 | 0 | 0 | 0 |
| 2 | 4 | 4 | 0 | 0 | 0 |
| 3 | 6 | 5 | 5 − 6 = −1 | −2 × 3 × (−1) = **6** | −2 × (−1) = **2** |

**What to notice:** in every row the W slope is the β slope times the dot's input (6 = 3 × 2 for dot 3), because both come from the same error.

<details class="deeper"><summary>Going deeper: any number of dots</summary>

**Any number of dots.** With errors eᵢ = yᵢ − (W uᵢ + β) and the loss L = (1/N) Σᵢ eᵢ², the slopes are ∂L/∂W = (1/N) Σᵢ (−2 uᵢ eᵢ) and ∂L/∂β = (1/N) Σᵢ (−2 eᵢ). Each term is a per-dot slope from the table, and the 1/N makes the mean. The same holds for any loss that adds one penalty per example, such as the cross-entropy of [Episode 8](../Episode%2008%20-%20Maximum%20Likelihood/). Many texts write the error as ŷ − y; the minus signs then drop out of the slopes and the gradient is the same.

</details>

**Combine them, both ways.**

<sub>Watch this part: [5:06 Mean vs sum: same direction, 3× longer](https://youtu.be/775cpR2pelw?t=306)</sub>

| | W | β |
|---|:--:|:--:|
| Mean | (0 + 0 + 6)/3 = **2** | (0 + 0 + 2)/3 = **2/3** |
| Sum | **6** | **2** |

<!--fig new:ep10-mean-sum-gradient | The two gradients on line A as arrows, drawn to one scale on both axes: they lie on one line through the origin, and the open dots show the sum is exactly three mean-lengths long.-->

**One step, η = 0.1, both ways.** The score is kept as the average of the squared errors both times.

<sub>Watch this part: [5:37 One step with the mean: a calm step](https://youtu.be/775cpR2pelw?t=337) · [6:23 The sum step by hand: we flew over the valley](https://youtu.be/775cpR2pelw?t=383)</sub>

> **In plain words.** Both steps use the same step size, 0.1, and leave line A in the same direction. But the sum's gradient is three times longer, so its step goes three times as far: a leap past the bottom of the valley, and the loss goes up. The mean's step is short and careful, and the loss comes down.

| | New W | New β | Errors | Loss |
|---|---|---|---|---|
| Mean | 2 − 0.1 × 2 = 1.8 | 0 − 0.1 × 2/3 = −1/15 ≈ −0.07 | 4/15, 7/15, −1/3 | 2/15 ≈ **0.133**, down from 1/3 |
| Sum | 2 − 0.1 × 6 = 1.4 | 0 − 0.1 × 2 = −0.2 | 0.8, 1.4, 1 (the line is too low everywhere) | 0.64 + 1.96 + 1 = 3.6; ÷ 3 = **1.2** |

**What to notice:** only the gradient fed in differs.

Keep stepping on the sum and the loss goes to 5.95, then 31.7.

<!--fig new:ep10-loss-steps | Three steps of size 0.1 from line A, both scored as the mean squared error and drawn to one scale. The mean's bars stay near the floor; the sum's grow with every step.-->

**Why.**

<sub>Watch this part: [6:59 Why it exploded: a valley N times as steep](https://youtu.be/775cpR2pelw?t=419) · [7:36 The rule: η on the sum = N × η on the mean](https://youtu.be/775cpR2pelw?t=456)</sub>

> **In plain words.** Adding up N slopes makes the hillside N times as steep, and on a steeper hill the same step size overshoots sooner. So the sum's safe step size is N times smaller, and a step size that is calm on the mean can be too big on the sum. It is the teacher's total again: N times louder, so she must react N times more gently.

| | Safe limit for η | η = 0.1 |
|---|:--:|---|
| Mean | ≈ 0.18 | settles |
| Sum | ≈ 0.18 ÷ 3 ≈ 0.06 | explodes: it acts like 0.3 on the mean |

**What to notice:** a safe limit belongs to the loss you wrote down, not to the dots alone. The same three dots give two different limits, one for each way of combining.

<!--fig new:ep10-safe-limits | The step sizes that settle and explode on each loss. The step size 0.1 is under the mean's limit, 0.18, and over the sum's, 0.06; the sum's 0.1 does the work of 0.3 on the mean.-->

<details class="deeper"><summary>Going deeper: where 0.18 and 0.06 come from</summary>

**Where the limits come from.** On these dots the mean loss is exactly a bowl, with curvature matrix C = (2/N) [[Σu², Σu], [Σu, N]] = (2/3) [[14, 6], [6, 3]], built from the inputs u = 1, 2, 3. Along a direction of curvature c (an eigenvector of C), one step multiplies the distance from the bottom by 1 − ηc, so repeated steps settle exactly when 0 < η < 2/c_max. Here c_max ≈ 11.09, which gives 0.1803; the same calculation on the sum gives 0.0601. This is [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/)'s 1/κ with κ = c/2. "Safe" means settles, not fast: at 0.18 the steepest direction still flips sides and keeps 99.7% of its distance each step.

</details>

**Check 1.** The sum of four copies of 3z² is 12z², so κ = 12 and the safe limit is 1/12 ≈ 0.083. At η = 0.1: 2 × 0.1 × 12 = 2.4, and 1 − 2.4 = −1.4. Each step lands on the other side, 1.4 times farther out.

<sub>Watch this part: [8:58 Check 1: four copies of one valley](https://youtu.be/775cpR2pelw?t=538) · [9:25 Check 1: the answer](https://youtu.be/775cpR2pelw?t=565)</sub>

**The variance of a mini-batch of one** (W slopes 0, 0, 6; full gradient 2).

<sub>Watch this part: [12:42 The cost: variance, by hand](https://youtu.be/775cpR2pelw?t=762)</sub>

> **In plain words.** Variance measures how much a spoonful wobbles around the true answer: take each draw's distance from it and square it, so misses above and below cannot cancel, then average. Its square root, the typical miss, is the size of wobble you can picture.

| Draw | Distance from 2 | Squared |
|:--:|:--:|:--:|
| 0 | 2 | 4 |
| 0 | 2 | 4 |
| 6 | 4 | 16 |

4 + 4 + 16 = 24, and 24 ÷ 3 = **8**.

**What to notice:** the one draw that is far away, 6, supplies 16 of the 24. Squaring makes the big misses count the most.

**Two per batch** (put the dot back: 3 × 3 = 9 equally likely pairs).

<sub>Watch this part: [13:15 Your turn: two dots per batch](https://youtu.be/775cpR2pelw?t=795) · [13:37 Nine pairs: half the variance](https://youtu.be/775cpR2pelw?t=817)</sub>

| Average of the pair | 0 | 3 | 6 |
|---|:--:|:--:|:--:|
| Number of pairs | 4 | 4 | 1 |

The mean is still 2. The variance is (4 × 4 + 4 × 1 + 1 × 16)/9 = 36/9 = **4**: twice the dots, half the variance.

**What to notice:** a pair averages 6 only when both picks are dot 3: 1 pair in 9, against 1 draw in 3 for a single dot. The big miss became rarer.

**Batch size against noise.**

<sub>Watch this part: [14:16 The typical miss shrinks slowly](https://youtu.be/775cpR2pelw?t=856) · [14:39 100× the work for 10× the precision](https://youtu.be/775cpR2pelw?t=879)</sub>

| Dots per batch | 1 | 2 | 8 |
|---|:--:|:--:|:--:|
| Variance | 8 | 4 | 1 |
| Typical miss (√variance) | ≈ 2.8 | 2 | 1 |

**What to notice:** eight times the dots cut the variance eightfold, from 8 to 1, but the typical miss less than threefold, from about 2.8 to 1.

<!--fig new:ep10-batch-noise | Every possible batch average of the W slopes 0, 0, 6, with each dot put back after it is drawn. Every row averages to the full gradient, 2 (the dashed line); with more dots per batch the bars bunch closer to it.-->

<details class="deeper"><summary>Going deeper: why 1/batch size, and putting the dot back</summary>

**Why 1/batch size.** If a batch averages m draws that do not influence one another, the batch average's variance is the variance of one draw divided by m, and its typical miss is the one-draw miss divided by √m. One draw has variance 8 here, which gives 8, 4 and 1; Goodfellow, Bengio and Courville state the same rule for the standard error (§8.1.3). It needs independent picks, which putting the dot back provides. Real training usually shuffles and deals the examples out without putting them back; the variance is then multiplied by (N − m)/(N − 1), a standard sampling correction that the notebook's Step 17 checks exactly. That is 1/2 for pairs from three dots, but for N = 3 billion and m = 256 it is 0.9999999, effectively 1.

</details>

**Check 2.** Slopes 0, 3, 9: the average is 4; the distances are 4, 1, 5; the squares 16, 1, 25 add up to 42; 42 ÷ 3 = 14. Two per batch halves the variance, to 7, but the typical miss only drops from about 3.7 to about 2.6.

<sub>Watch this part: [14:59 Check 2: your turn again](https://youtu.be/775cpR2pelw?t=899) · [15:21 Check 2: the answer](https://youtu.be/775cpR2pelw?t=921)</sub>

**Line B** (W = 1.5, β = 2/3). The per-dot W slopes are 1/3, −4/3 and 1. They add up to 0, yet none of them is 0 on its own.

<sub>Watch this part: [15:53 A surprise at the bottom: the jiggle never stops](https://youtu.be/775cpR2pelw?t=953)</sub>

<details class="deeper"><summary>Going deeper: when the jiggle would vanish</summary>

**When the jiggle would vanish.** At a smooth minimum of the mean loss the per-example slopes always add up to 0: that is what "the full gradient is 0" says. Whether each one is 0 depends on the model. If a model fitted every example exactly, every error would be 0, so every per-example slope would be 0 too, and mini-batch steps would stop there as well; [Episode 13](../Episode%2013%20-%20Generalization/) draws a curve through all three dots. Goodfellow, Bengio and Courville (§8.3.1) write that the noise "does not vanish even when we arrive at a minimum", which is what happens at line B.

</details>

## Key terms

| Term | Meaning |
|---|---|
| Mean | Another word for average. The loss as a mean: the average of the N penalties |
| Error | The dot's height minus the line's height. Negative means the line is too high |
| Step size, η (eta) | The learning rate: how far each step goes (Episode 9) |
| Full batch | All N terms of the loss, used together for one step |
| Mini-batch | A small random handful of the terms, used for one step |
| Stochastic gradient descent | Gradient descent where each step uses a random mini-batch. Stochastic just means random |
| Unbiased | Usually off on any one draw, but right on average |
| Variance | The average squared distance from the mean. Squared, so misses above and below cannot cancel |
| Typical miss | The square root of the variance (the standard deviation; for an average of draws, also called the standard error) |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, prints each line of the worksheet with exact fractions, plots the experiment, the safe limits, the draws and the jiggle at the bottom, and checks every value with an `assert`. Where the video pauses, the notebook says **Predict first**. It runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| 1 | The experiment: one step on the mean, then steps on the sum (plots) | 1/3 → 0.133 · 1.2, 5.95, 31.7 |
| 2 | The per-dot slopes checked against a numerical nudge; the three gradients; the mean and the sum; both steps by hand with exact fractions | (0, 0), (0, 0), (6, 2) · (2, 2/3) · (6, 2) · 4/15, 7/15, −1/3 · 0.8, 1.4, 1 |
| 3 | Why: the steepness of the mean loss, the safe limit for the mean and for the sum, a sweep of η across both limits (plot), the rule "η on the sum = N × η on the mean" as identical walks, and the same limits with ten times the data | ≈ 0.18 · ≈ 0.06 · 0.1 → 0.3 |
| 4 | Check 1: the sum of four copies of 3z² | 12z² · 1/12 ≈ 0.083 · 2.4 · −1.4 |
| 5 | Mini-batches: seeded draws and their running average (plot); every possible mini-batch of one, two and eight listed, with its variance and typical miss (plots); a note on sampling without putting the dot back; 100× the examples | 2 · 8, 4, 1 · ≈ 2.8, 2, 1 · 100× → 10× |
| 6 | Line B: slopes that add up to zero, and mini-batch steps around the bottom with a fixed η against a shrinking η (plots) | 1/3, −4/3, 1 |
| 7 | Check 2: slopes 0, 3, 9 | 4 · 14 · 7 · ≈ 3.7 → ≈ 2.6 |
| 8 | Try it: the mean against the sum at your own η, mini-batches of one, two and eight, and three slopes of your own, each with a self-check | your numbers |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 10 - Gradient Descent, Part 2/notebook.ipynb"
# PASS  Episode 10 - Gradient Descent, Part 2/notebook.ipynb
```

## Try it

A pencil and a quarter of an hour.

1. In the notebook, run line A with the mean and with the sum, and watch one settle and the other explode (`my_eta`, `my_guess_mean`, `my_guess_sum`).
2. Draw mini-batches of one, two and eight, and check that the average stays at 2 while the spread shrinks (`my_sizes`, `my_draws`).
3. Make up three slopes of your own, and work out the variance by hand (`my_slopes`, `my_average`, `my_variance`).

The one mistake to avoid: reusing a learning rate without checking whether the loss is a mean or a sum.

## Check your understanding

1. Why can the gradient of the loss be found one dot at a time?
2. On line A, dot 3 has input 3 and error −1. What are its slopes for W and for β? Why are the slopes of dots 1 and 2 both 0?
3. How do the gradient of the mean and the gradient of the sum compare, in direction and in length?
4. With η = 0.1, why does the step settle on the mean and explode on the sum?
5. Episode 9's valley was f(z) = 3z², and a step size of 0.1 settled there. For the sum of four copies of it: what is the new valley, what is the new safe limit, and what happens at 0.1?
6. A mini-batch of one draws from the slopes 0, 0, 6 and never gives the full gradient, 2. In what sense is it still right?
7. Three examples have slopes 0, 3 and 9. What is the full gradient? What is the variance of a mini-batch of one? With two per batch, is the step twice as accurate?
8. At line B the full gradient is exactly 0. Why does a mini-batch step still move, and what quiets the jiggling?

<details><summary>Answers</summary>

1. Because the loss is an average of penalties, one per dot, and the slope of an average is the average of the slopes. Find each dot's slopes, then combine.
2. For W: −2 × 3 × (−1) = 6. For β: −2 × (−1) = 2. Line A passes exactly through dots 1 and 2, so their errors are 0, and anything times 0 is 0: a dot the line already hits does not pull.
3. The mean is (2, 2/3) and the sum is (6, 2): the same direction, and the sum is exactly N times longer. Here N = 3.
4. Adding multiplies every slope by N, which makes the valley N times as steep, so the safe step is N times smaller: about 0.18 for the mean, about 0.06 for the sum. A step size of 0.1 sits between them. Equivalently, 0.1 on the sum acts like 0.3 on the mean, past 0.18.
5. Four copies of 3z² add up to 12z², so κ = 12 and the safe limit is 1/12 ≈ 0.083. At 0.1: 2 × 0.1 × 12 = 2.4, and 1 − 2.4 = −1.4, bigger than 1 in size. Each step lands on the other side, 1.4 times farther out: it blows up.
6. It is unbiased. Each dot is picked a third of the time, so the long-run average is (0 + 0 + 6)/3 = 2, exactly the full gradient: usually off on any one draw, right on average. It needs the picks to be random.
7. The full gradient is (0 + 3 + 9)/3 = 4. The distances from 4 are 4, 1 and 5; squared, 16, 1 and 25; that is 42, and 42 ÷ 3 = 14. Two per batch halves the variance, to 7, but the step is not twice as accurate: the typical miss only drops from about 3.7 to about 2.6.
8. The per-dot W slopes on line B are 1/3, −4/3 and 1. They add up to 0, but none is 0 on its own, so a handful of dots still gives a slope that is not 0. A step is η × slope, so the only way to quiet the jiggling is to shrink η over time.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"The sum points a different way, so the step went uphill."** The sum looks like a new gradient. But it points the same way as the mean, just 3 times longer for 3 dots, and a longer step overshoots the valley. [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#meansum&m=3)
2. **"100 times the work buys 100 times the precision."** The typical miss only falls by the square root: 100 times the dots buys 10 times the precision. [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#minibatch&m=5)
3. **"Start exactly on the bottom and nothing moves."** The full gradient is 0 there. But a mini-batch step uses just one dot, whose slope is not 0, so the walker jiggles around the bottom. [Try it](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html#jiggle&m=2)

## Further reading

**Start here (beginner)**

- 3Blue1Brown, [Backpropagation, intuitively](https://www.3blue1brown.com/lessons/backpropagation) (*Neural networks*; the video "What is backpropagation really doing?"), the section on stochastic gradient descent.

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), [chapter 8](https://www.deeplearningbook.org/contents/optimization.html): §8.1.3 (batch and minibatch algorithms) and §8.3.1 (stochastic gradient descent).
- PyTorch documentation, [`torch.nn.CrossEntropyLoss`](https://docs.pytorch.org/docs/2.15/generated/torch.nn.CrossEntropyLoss.html) (version 2.15, the version the notebooks pin): the default is `reduction='mean'`.

**The papers**

- Ruder, ["An overview of gradient descent optimization algorithms"](https://arxiv.org/abs/1609.04747), arXiv:1609.04747 (2016), §2.1 (batch) and §2.3 (mini-batch gradient descent).
- Bottou, Curtis and Nocedal, ["Optimization Methods for Large-Scale Machine Learning"](https://arxiv.org/abs/1606.04838), arXiv:1606.04838: a survey of stochastic gradient methods.

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 10".

## Corrections

- Numbering: the video says momentum will come in Episode 11. It now has its own episode, [Episode 12](../Episode%2012%20-%20Momentum%2C%20by%20Hand/); Episode 11 is where gradient descent gets stuck. The [transcript](transcript/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202%20-%20transcript.txt) carries a note.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 10: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/775cpR2pelw

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep10,
  author = {Espinoza, Mark D.},
  title  = {Episode 10: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/775cpR2pelw}
}
```

</details>

---

**Previous:** [Episode 9, Gradient Descent, Part 1: The Learning Rate, by Hand](https://youtu.be/9H0EDfR4wFo) · [episode page](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/)

**Next:** [Episode 11, Where Gradient Descent Gets Stuck](https://youtu.be/eEh0VeqEbX4) · [episode page](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/). Saddles, shaped like a potato chip, a flat stretch where every step is tiny, and valleys that aren't the deepest one. Momentum, the rolling ball this video promises for Episode 11, got an episode of its own: [Episode 12, Momentum, by Hand](../Episode%2012%20-%20Momentum%2C%20by%20Hand/).

[← Back to the course](../README.md)
