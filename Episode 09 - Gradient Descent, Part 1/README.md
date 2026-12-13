# Episode 9 · Gradient Descent, Part 1: The Learning Rate, by Hand

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/9H0EDfR4wFo) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2009%20-%20Gradient%20Descent%2C%20Part%201%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/xgkeDlXSpdU)

<a href="https://youtu.be/9H0EDfR4wFo"><img src="thumbnail.png" width="560" alt="Watch Episode 9: Gradient Descent, Part 1: The Learning Rate, by Hand"></a>

**Length:** 16:44 · **Part II:** How Machines Learn · **Math:** θ ← θ − η ∇_θ L(θ), z ← (1 − 2ηκ) z, settles exactly when 0 < η < 1/κ · **Code:** NumPy and matplotlib, runs anywhere

Three hikers stand at the top of the same foggy hill. All three feel the same slope and walk the same way. The first takes tiny steps and is still near the top at sunset. The second takes giant leaps and is flung up the far side. The third takes steps that are just right, and is soon standing at the bottom. The only difference is the size of the stride, and when a language model learns, that stride has a name: the learning rate. Episode 6 took one step down a bowl (from height 3 to 1.36 with a step of 0.1, up to 19 with a step of 1). Training takes thousands. This episode, part 1 of Gradient Descent, repeats the step by hand: the update rule read piece by piece, a valley with one knob where every step multiplies your distance from the bottom by the same factor, 1 − 2ηκ, six learning rates that slide in, land in one step, hop, bounce and blow up, and the bowl from Episode 6, where the steepest direction sets the speed limit and the best repeated step is 1/3, not Episode 6's 0.278.

**Practice and review:** [worksheet](worksheet.md) (pencil and paper, about 20 minutes) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 9 playground](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html): four scenes, *The valley*, *Two knobs*, *The stretched bowl* and *Four walkers*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/09/playground.html"><img src="playground.jpg" width="560" alt="The Episode 9 playground: The valley · Two knobs · The stretched bowl · Four walkers"></a>

## Before you watch

> **You will need:** [Episode 5](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/) (the slope of z²), [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) (the gradient and one step down a bowl) and [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/) (the loss). Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (33 chapters)</summary>

- [0:00](https://youtu.be/9H0EDfR4wFo?t=0) Intro, then: three hikers, one slope
- [0:44](https://youtu.be/9H0EDfR4wFo?t=44) The stride decides everything
- [1:06](https://youtu.be/9H0EDfR4wFo?t=66) One step, then thousands
- [1:32](https://youtu.be/9H0EDfR4wFo?t=92) Three parts
- [2:05](https://youtu.be/9H0EDfR4wFo?t=125) A quick reminder: what a gradient is
- [2:31](https://youtu.be/9H0EDfR4wFo?t=151) The update rule, one piece at a time
- [3:01](https://youtu.be/9H0EDfR4wFo?t=181) Again and again: steps shrink by themselves
- [3:24](https://youtu.be/9H0EDfR4wFo?t=204) Two ways to fail
- [3:52](https://youtu.be/9H0EDfR4wFo?t=232) The simplest valley: f(z) = κz²
- [4:23](https://youtu.be/9H0EDfR4wFo?t=263) One step, slowly: the factor 1 − 2ηκ
- [4:53](https://youtu.be/9H0EDfR4wFo?t=293) What the factor means
- [5:21](https://youtu.be/9H0EDfR4wFo?t=321) η = 0.1 by hand: slowly · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#valley&m=1)
- [5:52](https://youtu.be/9H0EDfR4wFo?t=352) η = 0.25: halving
- [6:16](https://youtu.be/9H0EDfR4wFo?t=376) η = 0.5: one step · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#valley&m=2)
- [6:44](https://youtu.be/9H0EDfR4wFo?t=404) η = 0.75: hop and shrink
- [7:13](https://youtu.be/9H0EDfR4wFo?t=433) η = 1: bounce forever · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#valley&m=3)
- [7:34](https://youtu.be/9H0EDfR4wFo?t=454) η = 1.25: blow up · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#four-walkers&m=2)
- [7:59](https://youtu.be/9H0EDfR4wFo?t=479) The whole story: one number line for η · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#four-walkers&m=3)
- [8:29](https://youtu.be/9H0EDfR4wFo?t=509) How slow is safe? Counting steps · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#valley&m=4)
- [8:55](https://youtu.be/9H0EDfR4wFo?t=535) The bowl: two knobs, two steepnesses
- [9:23](https://youtu.be/9H0EDfR4wFo?t=563) Each knob, its own factor: 1.36
- [10:02](https://youtu.be/9H0EDfR4wFo?t=602) The steepest direction sets the limit · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#bowl&m=1)
- [10:36](https://youtu.be/9H0EDfR4wFo?t=636) One good step isn’t enough · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#bowl&m=2)
- [11:09](https://youtu.be/9H0EDfR4wFo?t=669) The best repeated step: η = 1/3 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#bowl&m=3)
- [11:54](https://youtu.be/9H0EDfR4wFo?t=714) Stretched bowls are slow · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#stretched&m=1)
- [12:25](https://youtu.be/9H0EDfR4wFo?t=745) A skateboarder in a half-pipe
- [12:50](https://youtu.be/9H0EDfR4wFo?t=770) Not every loss is a bowl
- [13:33](https://youtu.be/9H0EDfR4wFo?t=813) Myth: a smaller learning rate is always safer · [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#four-walkers&m=1)
- [14:08](https://youtu.be/9H0EDfR4wFo?t=848) Recap
- [14:37](https://youtu.be/9H0EDfR4wFo?t=877) Your turn
- [15:03](https://youtu.be/9H0EDfR4wFo?t=903) The answer
- [15:41](https://youtu.be/9H0EDfR4wFo?t=941) Try this week
- [16:13](https://youtu.be/9H0EDfR4wFo?t=973) Next: mean vs sum, and mini-batches

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- How to read the update rule θ ← θ − η ∇_θ L(θ), piece by piece, and why the steps shrink by themselves near the bottom
- Why every step in the valley f(z) = κz² multiplies your distance from the bottom by the same factor, 1 − 2ηκ
- What each learning rate does: slide in, land in one step, hop and shrink, bounce forever, or blow up, and why it settles exactly when 0 < η < 1/κ
- How slow "safe" is: 228 steps at η = 0.01, 7 at 0.25, 1 at 0.5
- Why, in a bowl with two directions, the steepest direction sets the speed limit for everyone
- Why the best single step is not the best step to repeat, and why a stretched bowl is slow for every η
- Why mat's surprisal from Episode 5 has no bottom to overshoot, and why "a smaller learning rate is always safer" is a myth

## Key ideas

> **In plain words.** Think of the foggy hill from Episode 6: you feel the slope, step downhill, and η sets how long your stride is. In a one-knob valley, every stride multiplies your distance from the bottom by the same number, so that one number tells you whether you slide in, hop across, or get flung up the far side. In a bowl with two knobs, the steeper ground decides how long a stride you can risk.

- Gradient descent repeats one rule: θ ← θ − η ∇_θ L(θ). θ is all the knobs, the gradient is the list of slopes, the minus sign turns us downhill, and η is the learning rate, "a positive scalar determining the size of the step" (Goodfellow, Bengio and Courville). Repeat until the gradient is zero or very close.
- The step is η × slope, so even with a fixed η the steps shrink as the ground flattens near the bottom.
- In the valley f(z) = κz², the slope is 2κz (Episode 5), and one step gives z − η · 2κz = (1 − 2ηκ) z. After k steps, z = (1 − 2ηκ)^k · z₀. A factor of 0.8 keeps 80% of the distance every step.
- The zones: 0 < η < 1/(2κ) slides in from one side; η = 1/(2κ) lands in one step; between 1/(2κ) and 1/κ it hops and shrinks; η = 1/κ bounces forever; above 1/κ it blows up. Gradient descent settles exactly when 0 < η < 1/κ.
- Small is safe but slow: for small η the step count is roughly 2.3 / η. Ten times smaller η, about ten times longer.
- In the bowl f = z₁² + 2z₂², each knob gets its own factor, 1 − 2η and 1 − 4η. Both must stay smaller than 1 in size, so the limit is 0.5, set by the steeper direction.
- One step is not the walk. Episode 6's one step goes down for any η below 0.556, but repeated, η = 0.52 goes 3, 2.334, 2.721. The best repeated step makes both factors the same size: η = 1/3.
- A stretched bowl is slow for every η. Stretched 50 to 1, the best factor is 0.961 and it takes 116 steps; Episode 7's loss for the three dots is stretched about 46 to 1 (best factor 0.958, about 107 steps). Goodfellow et al.: ill-conditioning can leave SGD "stuck".
- Not every loss is a bowl. On mat's surprisal, bigger η was faster in every run checked: the loss keeps falling toward zero and never reaches it, so there is no bottom to fly past.

## Worked by hand

**The update rule, piece by piece.**

<sub>Watch this part: [2:31 The update rule, one piece at a time](https://youtu.be/9H0EDfR4wFo?t=151)</sub>

> **In plain words.** One stride of the hike: feel the slope under your feet, turn to face downhill, and walk η times that slope. The rule just says to do it again, and again.

| Piece | Meaning |
|---|---|
| θ | All the knobs |
| ∇_θ L(θ) | The gradient: the list of slopes, one per knob; points uphill the fastest |
| − | The minus sign: turns us around, so we walk downhill |
| η | The learning rate: how far to go |

**One step in the valley f(z) = κz².** The slope is 2κz, so the new z is z − η · 2κz = **(1 − 2ηκ) · z**. The bracket is the factor.

<sub>Watch this part: [4:23 One step, slowly: the factor 1 − 2ηκ](https://youtu.be/9H0EDfR4wFo?t=263) · [4:53 What the factor means](https://youtu.be/9H0EDfR4wFo?t=293)</sub>

> **In plain words.** In a valley with one knob you can only go left or right, and the ground is steepest far from the bottom. Each stride turns your distance from the bottom into a fixed multiple of itself, the factor: with 0.8 you keep 80% of the way still to go, and a negative factor carries you across the bottom to the other side.

<!--fig ep09:valley | The video's first row: from z = 1 with η = 0.1 and κ = 1, each step keeps 80% of the distance to the bottom, so z goes 0.8, 0.64, 0.512.-->

**Six learning rates** (κ = 1, start at z = 1).

<sub>Watch this part: [5:21 η = 0.1 by hand: slowly](https://youtu.be/9H0EDfR4wFo?t=321) · [5:52 η = 0.25: halving](https://youtu.be/9H0EDfR4wFo?t=352) · [6:16 η = 0.5: one step](https://youtu.be/9H0EDfR4wFo?t=376) · [6:44 η = 0.75: hop and shrink](https://youtu.be/9H0EDfR4wFo?t=404) · [7:13 η = 1: bounce forever](https://youtu.be/9H0EDfR4wFo?t=433) · [7:34 η = 1.25: blow up](https://youtu.be/9H0EDfR4wFo?t=454)</sub>

> **In plain words.** These are the video's rows: the first hiker's tiny steps (η = 0.1), the second hiker's giant leaps (η = 1.25), and four in between. Same hill, same slope; only the stride length differs.

| η | Factor 1 − 2η | z after steps 1, 2, 3 | What happens |
|:--:|:--:|---|---|
| 0.1 | 0.8 | 0.8, 0.64, 0.512 | slides in slowly (the first hiker) |
| 0.25 | 0.5 | 0.5, 0.25, 0.125 | halves every step |
| 0.5 | 0 | 0, 0, 0 | lands in one step (the third hiker): the slope at z = 1 is 2, and 0.5 × 2 = 1, the distance |
| 0.75 | −0.5 | −0.5, 0.25, −0.125 | hops sides, shrinks |
| 1 | −1 | −1, 1, −1 | bounces forever |
| 1.25 | −1.5 | −1.5, 2.25, −3.375 | diverges (the second hiker) |

**What to notice:** every negative factor makes z alternate between the two sides of the bottom.

<!--fig new:ep09-six-walks | The six learning rates as walks, z against the step on one scale. The factors 0.8 and 0.5 slide in; 0 lands in one step; −0.5 hops and shrinks; −1 bounces between 1 and −1; −1.5 grows, to −3.375 by step 3.-->

**Steps to get within 0.01 of the bottom** (κ = 1, from z = 1).

<sub>Watch this part: [8:29 How slow is safe? Counting steps](https://youtu.be/9H0EDfR4wFo?t=509)</sub>

| η | 0.01 | 0.25 | 0.5 |
|---|:--:|:--:|:--:|
| Steps | **228** | **7** | **1** |

For small η, the count is roughly 2.3 / η.

**What to notice:** η grows 25 times from 0.01 to 0.25, and the count falls about 33 times, from 228 to 7: a bit more than the 25 times that 1/η alone would give.

<details class="deeper"><summary>Going deeper: where 2.3/η comes from</summary>

**Counting steps.** For 0 < ηκ < ½ the factor is positive, so after k steps the distance is (1 − 2ηκ)ᵏ times the start, and reaching 0.01 from distance 1 takes the first k with (1 − 2ηκ)ᵏ ≤ 0.01, that is k ≥ ln 100 ÷ ln(1/(1 − 2ηκ)). For small ηκ, ln(1/(1 − 2ηκ)) ≈ 2ηκ, so k ≈ ln 100 ÷ 2ηκ ≈ 2.3 ÷ ηκ, which is 2.3/η when κ = 1. This is derived here, and the notebook checks it within 2% for η ≤ 0.01. At η = 0.01 it gives 230 against the exact 228; at η = 0.25 it gives 9.2 against the true 7, so keep it for small steps.

</details>

**The bowl f = z₁² + 2z₂²**, start (1, 1), height 3. The gradient is (2z₁, 4z₂); the factors are 1 − 2η for z₁ and 1 − 4η for z₂.

<sub>Watch this part: [8:55 The bowl: two knobs, two steepnesses](https://youtu.be/9H0EDfR4wFo?t=535) · [9:23 Each knob, its own factor: 1.36](https://youtu.be/9H0EDfR4wFo?t=563) · [10:02 The steepest direction sets the limit](https://youtu.be/9H0EDfR4wFo?t=602) · [10:36 One good step isn’t enough](https://youtu.be/9H0EDfR4wFo?t=636)</sub>

> **In plain words.** Each knob is its own little valley with its own factor, so the walk is two valley-walks side by side, and a step size has to suit both.

| η | Heights after 0, 1, 2, 3 steps | |
|:--:|---|---|
| 0.1 | 3, 1.36, 0.669, 0.355 | factors 0.8 and 0.6: 0.8² + 2 × 0.6² = 0.64 + 0.72 = 1.36, exactly Episode 6's step |
| 1/3 | 3, 0.333, 0.037, 0.004 | both factors 1/3: the height divides by 9 every step (3/9^k); 5 steps bring both knobs within 0.01 |
| 0.278 | 3, 0.222, 0.039, 0.008 | Episode 6's best single step: ahead after step 1, behind by step 2 |
| 0.5 | 3, 2, 2, 2 | the limit: z₂ flips between −1 and 1, stuck at 2 |
| 0.52 | 3, 2.334, 2.721 | down, then back up |
| 1 | 3, 19, 163, 1459 | blows up |

**What to notice:** each row's first step is Episode 6's single step at that η (1.36 at η = 0.1, 19 at η = 1); repeating it is what splits them: η = 0.5 stalls at 2, η = 0.52 goes down and then back up, and η = 1 explodes.

<details class="deeper"><summary>Going deeper: why the repeated limit is tighter</summary>

**Why the repeated limit is tighter.** Let C be the curvature matrix (the Hessian; not H, which is entropy), diagonal here with 2 and 4, that is 2κ for each knob. Repeating the rule multiplies each knob by 1 − η × its curvature: 1 − 2η and 1 − 4η. On a quadratic bowl with positive curvatures, repeated steps settle exactly when 0 < η < 2 ÷ (largest curvature) = 0.5. [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/)'s one-step limit, 40/72 ≈ 0.556, is 2 ÷ an average of the curvatures weighted by the gradient's squared pieces, (2 × 2² + 4 × 4²) ÷ 20 = 3.6, so it is never below 0.5. After one step at η = 0.52 the gradient is (−0.08, −4.32), so the one-step limit there is 2 ÷ 3.9993 ≈ 0.5001, below 0.52, and the next step goes up.

</details>

**The best repeated step.** Make both factors the same size: 1 − 2η = −(1 − 4η), so **η = 1/3**.

<sub>Watch this part: [11:09 The best repeated step: η = 1/3](https://youtu.be/9H0EDfR4wFo?t=669)</sub>

<!--fig new:ep09-bowl-factors | The size of each knob's factor on the bowl, for four step sizes. The larger bar, in bold, sets the pace. It is smallest at η = 1/3, where both are 1/3; it reaches 1 at the limit 0.5; at 0.52 the steep knob's is 1.08.-->

<details class="deeper"><summary>Going deeper: any stretch</summary>

**Any stretch.** For f = κ₁z₁² + κ₂z₂² with 0 < κ₁ < κ₂, the factors are 1 − 2ηκ₁ and 1 − 2ηκ₂, and the best repeated η makes them equal in size and opposite in sign. With r = κ₂/κ₁ the best factor is 1/3 for r = 2 and ≈ 0.961 for r = 50. [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/)'s loss for the three dots has r ≈ 46 along its two main directions, hence 0.958. This is exact for quadratics only; a real loss looks like one only near a bottom (Goodfellow, Bengio and Courville, §8.2.1, on ill-conditioning). [Episode 12](../Episode%2012%20-%20Momentum%2C%20by%20Hand/) adds momentum.

</details>

**Mat's surprisal** (Episode 5: slope −0.70, so each step raises mat's score by 0.70 × η). One step from p(mat) = 0.30:

<sub>Watch this part: [12:50 Not every loss is a bowl](https://youtu.be/9H0EDfR4wFo?t=770)</sub>

> **In plain words.** Every valley so far had a floor to fly past. Mat's surprisal does not: raise mat's score and the surprisal only falls, flattening toward zero without ever touching it. So in this one-score toy, a longer stride just goes further down the same slope.

| η | 0.1 | 1 | 5 |
|---|:--:|:--:|:--:|
| p(mat) | 0.315 | 0.463 | **0.934** |

**What to notice:** a longer stride goes further down the same slope: p(mat) rises from 0.30 to 0.315, 0.463 and 0.934 as η grows, and none of the three passes a bottom, because there is none.

<!--fig new:ep09-mat-curve | Left: the valley has a floor, and η = 1.25 flies past it from z = 1 to z = −1.5, onto the far wall (height 2.25). Right: mat's surprisal has no bottom, so a longer step, η = 1 or η = 5, only goes further down the same curve, to p = 0.463 and 0.934.-->

<details class="deeper"><summary>Going deeper: no bottom to overshoot</summary>

**No bottom to overshoot.** Write p = e^z ÷ (e^z + R) with R = 0.70, so the surprisal is L = −ln p and its slope is dL/dz = −(1 − p), negative for every z. So every step raises z and lowers L, whatever η > 0 is. That a bigger η is also further ahead is derived for one step only; after 10 steps it was checked numerically (η from 0.01 to 1000), not proved. And this toy has one knob: in a real model z comes from many weights (Episode 17), where bottoms, and overshooting them, can return.

</details>

## Key terms

| Term | Meaning |
|---|---|
| Gradient descent | Repeating θ ← θ − η ∇_θ L(θ) until the gradient is zero or very close |
| Learning rate, η (eta) | The step size: how far each step goes. Goodfellow et al. write it with another Greek letter; this series uses η, like Ruder |
| Steepness, κ (kappa) | How steep the valley f(z) = κz² is; κ > 0 |
| The factor, 1 − 2ηκ | What every step multiplies the distance from the bottom by |
| Converge (settle) | The steps close in on the bottom: the factor is smaller than 1 in size |
| Diverge | The numbers run away and grow without end: the factor is larger than 1 in size |
| Stretched bowl (ill-conditioned) | A bowl much steeper in one direction than another; the steep direction sets the limit and the gentle one pays for it |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, prints each line of the worksheet, plots the walks, the η number line, the step counts and the bowl, and checks every value with an `assert`. It runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| 1 | The update rule; one step on Episode 6's bowl; steps that shrink by themselves with a fixed η | 1.36 · 19 |
| 2 | The valley κz²: the slope 2κz, the factor 1 − 2ηκ checked on random cases, six learning rates (plots), the zones on a number line (plot), and steps to 0.01 against η (plot) | 0.8, 0.64, 0.512 · −1.5, 2.25, −3.375 · 228 / 7 / 1 · 2.3 / η |
| 3 | The bowl z₁² + 2z₂²: two factors, the limit 0.5, Episode 6's one-step numbers, the best repeated step, and the race (plots) | 1.36, 0.669, 0.355 · 2, 2, 2 · 19, 163, 1459 · 2.334, 2.721 · 3/9^k · 5 steps |
| 4 | A bowl stretched 50 to 1; Episode 7's three dots as a stretched bowl (the half-pipe, plot); mat's surprisal (plot) | 0.961, 116 · about 46 to 1, 0.958, about 107 · 0.315, 0.463, 0.934 |
| 5 | The myth: step counts, a fixed step budget on the bowl, and a nearly flat valley | 228 vs 7 · 1/3 |
| 6 | The check question | your answers, checked |
| 7 | Try it: your own κ's one-step η, sliding η across 1/κ, and the race between 0.278 and 1/3, each with a self-check | your numbers |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 09 - Gradient Descent, Part 1/notebook.ipynb"
# PASS  Episode 09 - Gradient Descent, Part 1/notebook.ipynb
```

## Try it

A pencil and a quarter of an hour.

1. Pick your own κ, find the η that lands in one step, and check it with a pencil (`my_kappa`, `my_eta_one_step`).
2. In the notebook, slide η across 1/κ and watch the steps flip from settling to blowing up (`slide_kappa`, `slide`).
3. On the bowl, run five steps at 0.278 and five steps at 1/3, and see which one wins (`my_race`, `my_winner`).

The one mistake to avoid: judging a learning rate by a single step. One step can go down while the next ten go up.

## Check your understanding

1. In θ ← θ − η ∇_θ L(θ), what does each piece do, and why does the minus sign matter?
2. Why do the steps shrink near the bottom even when η stays the same?
3. In the valley f(z) = κz², what does one step multiply z by, and what is z after k steps?
4. With κ = 1 and z = 1, what happens at η = 0.75? At η = 1? At η = 1.25?
5. On the bowl z₁² + 2z₂², why is the limit 0.5 and not 1?
6. Episode 6's best single step was about 0.278. Why is the best step to repeat 1/3 instead?
7. Take f(z) = 3z². For which η does gradient descent settle? Starting from z = 1 with η = 0.1, what are z and f after one step? Which η lands at the bottom in a single step?
8. True or false: a smaller learning rate is always safer.

<details><summary>Answers</summary>

1. θ is all the knobs; the gradient is the list of slopes and points uphill the fastest; the minus sign turns us around so we walk downhill; η, the learning rate, says how far to go. Without the minus sign, we would climb.
2. The step is η × slope. Near the bottom the ground flattens, so the slope shrinks, and the step shrinks with it.
3. The factor 1 − 2ηκ, since z − η · 2κz = (1 − 2ηκ) z. After k steps, z = (1 − 2ηκ)^k · z₀.
4. η = 0.75: the factor is −0.5, so z goes −0.5, 0.25, −0.125: it hops sides but shrinks, and still arrives. η = 1: the factor is −1, so z goes −1, 1, −1 forever. η = 1.25: the factor is −1.5, so z goes −1.5, 2.25, −3.375: it diverges.
5. Each knob has its own factor: 1 − 2η for z₁ needs η < 1, but 1 − 4η for z₂ needs η < 0.5. Both must settle, so the steeper direction sets the limit: 0.5.
6. 0.278 is the best for one step only. Repeated, the best step makes both factors the same size: 1 − 2η = −(1 − 4η) gives η = 1/3, and both factors become 1/3. The race: 0.278 is ahead after one step (0.222 against 0.333), behind by step 2, and about twice as high by step 3 (0.008 against 0.004).
7. κ = 3, so 0 < η < 1/3. The factor is 1 − 2 × 0.1 × 3 = 1 − 0.6 = 0.4, so z = 0.4 and f = 3 × 0.4² = 3 × 0.16 = 0.48, down from 3. The one-step landing is half of 1/3: η = 1/6.
8. False. Anything between 0 and 1/κ settles, and too large can blow up. But smaller is slower: 228 steps at 0.01 against 7 at 0.25. Where the ground is nearly flat, a tiny η crawls; on the bowl the best step was 1/3, not the smallest; and real training runs have a budget that can run out before you arrive.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"A small step is the careful, safe choice."** Small feels careful. But with η = 0.01 the factor is 0.98 per step, which still leaves 0.55 of the distance after 30 steps. [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#four-walkers&m=1)
2. **"A big step covers more ground, so η = 1 is fastest."** With η = 1 the factor is −1: the walker only flips sign and never gets closer. [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#valley&m=3)
3. **"Bigger still is better: η = 1.25."** Past η = 1 the factor is −1.5, which puts the walker 1.5 times farther away on every step. [Try it](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html#four-walkers&m=2)

## Further reading

**Start here (beginner)**

- 3Blue1Brown, [Gradient descent, how neural networks learn](https://www.3blue1brown.com/lessons/gradient-descent) (*Neural networks*, chapter 2): overshooting and oscillating.
- Andrej Karpathy, [The spelled-out intro to neural networks and backpropagation: building micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0) (video, a code-along that trains a tiny network by gradient descent).

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016): [chapter 4](https://www.deeplearningbook.org/contents/numerical.html), §4.3 (gradient-based optimization: the update rule, eq. 4.5, and the learning rate) and [chapter 8](https://www.deeplearningbook.org/contents/optimization.html), §8.2.1 (ill-conditioning).

**The paper**

- Ruder, ["An overview of gradient descent optimization algorithms"](https://arxiv.org/abs/1609.04747), arXiv:1609.04747 (2016), §2 (gradient descent variants) and §3 (challenges: choosing the learning rate).

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 9".

## Corrections

None yet.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 9: Gradient Descent, Part 1: The Learning Rate, by Hand. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/9H0EDfR4wFo

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep09,
  author = {Espinoza, Mark D.},
  title  = {Episode 9: Gradient Descent, Part 1: The Learning Rate, by Hand},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/9H0EDfR4wFo}
}
```

</details>

---

**Previous:** [Episode 8, What Learning Means, Part 2: Maximum Likelihood, by Hand](https://youtu.be/u1bSbpKfF6g) · [episode page](../Episode%2008%20-%20Maximum%20Likelihood/)

**Next:** [Episode 10, Gradient Descent, Part 2: Mean vs Sum, and Mini-batches](https://youtu.be/775cpR2pelw) · [episode page](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/). Why the very same η can be fine on an average and explode on a sum, and mini-batches: why real training never uses all its data for a single step, and why that turns out to be a feature, not a bug.

[← Back to the course](../README.md)
