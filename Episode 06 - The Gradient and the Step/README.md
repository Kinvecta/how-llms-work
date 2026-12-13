# Episode 6 · The Gradient and the Step

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/5emurxC67Mw) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2006%20-%20The%20Gradient%20and%20the%20Step%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%2047%20s%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/QMFLrOGVr0o)

<a href="https://youtu.be/5emurxC67Mw"><img src="thumbnail.png" width="560" alt="Watch Episode 6: The Gradient and the Step"></a>

**Practice and review:** [Worksheet](worksheet.md) (pencil and paper, with answers) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 6 playground](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html): three scenes, *The gradient*, *Directions* and *The step*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/06/playground.html"><img src="playground.jpg" width="560" alt="The Episode 6 playground: The gradient · Directions · The step"></a>

**En español:** [video en español](https://youtu.be/SQzDj2jtptc) · [página del episodio en español](../es/Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/)

**Length:** 11:31 · **Part I:** Foundations · **Math:** ∂f/∂z₁, ∇f, ∇f · a = ‖∇f‖ cos φ and z − η∇f · **Code:** NumPy and matplotlib, runs anywhere

You stand in a valley shaped like a bowl, at height 3. You take one step, straight downhill, and land at height 19. Same direction, just a bigger step. Episode 5 found one slope, −0.70 for mat's score; a real model has millions of numbers. This episode, part 2 of Calculus for Learning, puts all their slopes into one arrow, the gradient, steps against it, and finds exactly when that step backfires. Every step is worked by hand: the four-word softmax gradient, a gradient and three directions on a bowl, two steps, one down to 1.36 and one up to 19, and the curve 3 − 20η + 36η² derived line by line. Then the myth: the steepest way down misses the bottom by 18.4°.

## Before you watch

> **You will need:** [Episode 5](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/) (a slope, the power rule and the chain rule) and [Episode 2](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/) (the dot product and the cosine). Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (23 chapters)</summary>

- [0:00](https://youtu.be/5emurxC67Mw?t=0) Intro, then: one step downhill, land higher?
- [0:32](https://youtu.be/5emurxC67Mw?t=32) From one slope to millions
- [0:59](https://youtu.be/5emurxC67Mw?t=59) Three parts
- [1:25](https://youtu.be/5emurxC67Mw?t=85) Partial derivatives and the gradient
- [1:44](https://youtu.be/5emurxC67Mw?t=104) Your first real gradient: softmax scores
- [2:17](https://youtu.be/5emurxC67Mw?t=137) A stretched bowl · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#gradient&m=3)
- [2:39](https://youtu.be/5emurxC67Mw?t=159) By hand: the gradient at (1, 1) · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#gradient&m=1)
- [3:11](https://youtu.be/5emurxC67Mw?t=191) By hand: slopes in three directions · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#directions&m=1)
- [3:50](https://youtu.be/5emurxC67Mw?t=230) Why the gradient points uphill · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#directions&m=4)
- [4:24](https://youtu.be/5emurxC67Mw?t=264) The gradient step
- [4:43](https://youtu.be/5emurxC67Mw?t=283) By hand: a small step (η = 0.1) · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=1)
- [5:14](https://youtu.be/5emurxC67Mw?t=314) By hand: a greedy step (η = 1) · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=2)
- [5:35](https://youtu.be/5emurxC67Mw?t=335) Curvature sets the limit · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=3)
- [6:11](https://youtu.be/5emurxC67Mw?t=371) Deriving 3 − 20η + 36η² · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=6)
- [7:03](https://youtu.be/5emurxC67Mw?t=423) By hand: the limit 0.556 and the best step 0.278 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=4)
- [7:40](https://youtu.be/5emurxC67Mw?t=460) The hiker in the fog
- [8:05](https://youtu.be/5emurxC67Mw?t=485) Myth check: the gradient points to the bottom? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#gradient&m=5)
- [8:45](https://youtu.be/5emurxC67Mw?t=525) Why it misses: stretched contours · [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#gradient&m=4)
- [9:10](https://youtu.be/5emurxC67Mw?t=550) Recap
- [9:41](https://youtu.be/5emurxC67Mw?t=581) One question
- [10:02](https://youtu.be/5emurxC67Mw?t=602) The answer
- [10:31](https://youtu.be/5emurxC67Mw?t=631) Try this week
- [11:01](https://youtu.be/5emurxC67Mw?t=661) Next: what learning means

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- What a partial derivative is, and how the gradient collects all of them into one vector
- Your first real gradient, from softmax: −0.70, +0.20, +0.15, +0.35, adding to zero
- How to compute a gradient by hand: ∇f = (2, 4) at (1, 1) on the bowl z₁² + 2z₂², with length √20 ≈ 4.47
- How to test directions by hand (2, 4 and 4.47), and why the gradient points steepest uphill
- The gradient step z − η∇f: why a small step goes down to 1.36 and a big one goes up to 19
- How to derive the height along the step, f(η) = 3 − 20η + 36η², and read its limits: 0.556, 0.278, 0.222
- Why "the gradient points to the bottom" is a myth

## Key ideas

> **In plain words.** Picture yourself on a foggy hill, trying to get lower, where every knob the model can turn is one direction you can walk. Move along one direction while the others stay put, and you feel one slope; the gradient is the list of all those slopes, and it points the steepest way up. Step the opposite way, but keep the step short: a long stride can carry you over the valley floor and up the far side.

<!--fig new:ep06-freeze-one-knob | Freeze one knob and the bowl becomes an ordinary curve. Through (1, 1), freezing z₂ leaves z₁² + 2, with slope 2; freezing z₁ leaves 1 + 2z₂², with slope 4. Together they make ∇f = (2, 4).-->

- The partial derivative ∂f/∂z₁ measures how f changes when only z₁ moves, with everything else frozen. The gradient ∇f is the vector of all the partials.
- For mat's surprisal under softmax, the partial with respect to each score is that word's probability minus its target: mat −0.70, floor +0.20, sofa +0.15, other +0.35. They add to zero.
- The slope in a unit direction a is ∇f · a = ‖∇f‖ cos φ, largest at φ = 0. So ∇f points steepest uphill and −∇f steepest downhill (for a smooth f, a nonzero gradient and ordinary Euclidean distance).
- A gradient step z ← z − η∇f lowers f only for a small enough η, small compared with the curvature. Too big, and the step moves uphill.
- Along the step from (1, 1), the height is 3 − 20η + 36η²: the 20 is ∇f · ∇f, the downhill pull; the 36η² is the curvature term, and it grows fast.
- The gradient is local: it tells you which way is down from here, not where the bottom is.

## Worked by hand

**The four-word softmax gradient** (slope of mat's surprisal with respect to each score; the four probabilities are Model A, Episode 4's toy distribution, not Episode 1's measured GPT-2 numbers).

Watch this part: [1:44 Your first real gradient: softmax scores](https://youtu.be/5emurxC67Mw?t=104)

> **In plain words.** The model does not set probabilities directly. It sets a score for each word, and softmax turns the scores into probabilities that add to 1. So for each score we ask: nudge it up, and does mat's surprisal (how surprised the model is to see mat) go up or down, and how fast?

| Word | Probability | Target | Slope |
|---|---|---|---|
| mat | 0.30 | 1 | 0.30 − 1 = **−0.70** |
| floor | 0.20 | 0 | **+0.20** |
| sofa | 0.15 | 0 | **+0.15** |
| other | 0.35 | 0 | **+0.35** |
| Sum | | | **0** |

**What to notice:** the four slopes add to zero, and only mat's is negative. Raising mat's score is the one nudge that lowers its surprisal.

<!--fig new:ep06-softmax-slopes | Each slope is probability minus target. Mat's is 0.30 − 1 = −0.70; the other three add to +0.20 + 0.15 + 0.35 = +0.70, so all four cancel to zero.-->

<details class="deeper"><summary>Going deeper: any vocabulary</summary>

**Any vocabulary.** Write h for the scores, p = softmax(h), and q for the target: 1 for the observed word k and 0 for every other word (Episode 4's target distribution). The surprisal is S = −ln pₖ = −hₖ + ln Σⱼ exp(hⱼ). Its partial with respect to the score hⱼ is pⱼ − qⱼ, so the whole gradient is p − q. Mat's entry is Episode 5's −(1 − p); every other word gets +pⱼ. The slopes always add to Σⱼ pⱼ − Σⱼ qⱼ = 1 − 1 = 0, whether there are 4 words or GPT-2's 50,257. This pattern comes back in Episode 17, as backpropagation.

</details>

**The bowl f(z₁, z₂) = z₁² + 2z₂² at (1, 1).**

Watch this part: [2:39 By hand: the gradient at (1, 1)](https://youtu.be/5emurxC67Mw?t=159) · [3:11 By hand: slopes in three directions](https://youtu.be/5emurxC67Mw?t=191)

> **In plain words.** Now a landscape you can picture: a bowl stretched into an oval, with its bottom at (0, 0). Standing at (1, 1) in the fog, we work out how high we are, how steep the ground is along each knob, and which direction is the steepest of all.

| Step | Work | Result |
|---|---|---|
| Height | 1² + 2 × 1² = 1 + 2 | **3** |
| Gradient | ∂f/∂z₁ = 2z₁ = 2 · ∂f/∂z₂ = 4z₂ = 4 | **∇f = (2, 4)** |
| Steepness | √(2² + 4²) = √(4 + 16) = √20 | **≈ 4.47** |
| Direction (1, 0) | 2 × 1 + 4 × 0 | **2** |
| Direction (0, 1) | 2 × 0 + 4 × 1 | **4** |
| Direction (2, 4)/√20 | (2 × 2 + 4 × 4) ÷ 4.47 = 20 ÷ 4.47 | **4.47**, steeper than both |

**What to notice:** the slope depends on which way you face. Facing along the gradient gives the biggest, 4.47, the gradient's own length.

<!--fig new:ep06-directional-slopes | Left: from (1, 1), ∇f points square to the contour line. Right: the slope in a unit direction is the shadow of ∇f = (2, 4) on that direction: 2 along (1, 0), 4 along (0, 1), and the full length 4.47 along the gradient itself.-->

<details class="deeper"><summary>Going deeper: why ∇f · a</summary>

**Why ∇f · a.** For a small distance t along a unit vector a, Episode 5's small-change rule (first-order Taylor) gives f(z + ta) ≈ f(z) + t ∇f · a. So the slope that way is D_a f = ∇f · a = ‖∇f‖ cos φ (Goodfellow, Bengio and Courville, Eq. 4.4). It is largest (4.47 here) at φ = 0 and smallest (−4.47) at φ = 180°. Three conditions: f is smooth at the point; ∇f is not zero, because a flat point such as a saddle has no first-order steepest direction ([Episode 11](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/)); and "unit" means ordinary Euclidean length.

</details>

**Two steps, and the curve behind them.**

Watch this part: [4:43 By hand: a small step (η = 0.1)](https://youtu.be/5emurxC67Mw?t=283) · [5:14 By hand: a greedy step (η = 1)](https://youtu.be/5emurxC67Mw?t=314) · [6:11 Deriving 3 − 20η + 36η²](https://youtu.be/5emurxC67Mw?t=371) · [7:03 By hand: the limit 0.556 and the best step 0.278](https://youtu.be/5emurxC67Mw?t=423) · [8:05 Myth check: the gradient points to the bottom?](https://youtu.be/5emurxC67Mw?t=485) · [8:45 Why it misses: stretched contours](https://youtu.be/5emurxC67Mw?t=525)

> **In plain words.** A step means walking against the gradient, and η sets how far. From height 3, a short step (η = 0.1) lands lower, at 1.36, while a long one (η = 1) sails over the valley floor and lands higher on the far slope, at 19. One formula then gives the height for every step size at once, and a last check shows that the steepest way down does not point at the bottom.

| Step | Work | Result |
|---|---|---|
| η = 0.1 | (1, 1) − (0.2, 0.4) = (0.8, 0.6); 0.64 + 2 × 0.36 = 0.64 + 0.72 | **1.36** (down) |
| η = 1 | (1, 1) − (2, 4) = (−1, −3); 1 + 2 × 9 = 1 + 18 | **19** (up) |
| The point after η | (1 − 2η, 1 − 4η) | |
| First term | (1 − 2η)² = 1 − 4η + 4η² | |
| Second term, doubled | 2(1 − 4η)² = 2 − 16η + 32η² | |
| Add | | **f(η) = 3 − 20η + 36η²** |
| Check | η = 0.1: 3 − 2 + 0.36 · η = 1: 3 − 20 + 36 | **1.36** · **19** |
| Back to 3 | 36η² = 20η, so η = 20/36 | **0.556** |
| Best step | halfway: 20/72; 3 − 5.56 + 2.78 | η ≈ **0.278** → f ≈ **0.222** |
| The myth | −∇f = (−2, −4) vs (−1, −1): 6 ÷ (√20 × √2) = 6 ÷ 6.325 = 0.949 | angle ≈ **18.4°** |

**What to notice:** one formula gives both steps, and it can stay below 3 for some step sizes and not for others.

<!--fig ep06:step-downhill | From (1, 1), η = 0.1 lands at height 1.36 and η = 1 at 19. The curve f(η) = 3 − 20η + 36η² is below 3 until η = 0.556 and lowest at 0.278, and the steepest way down misses the bottom by 18.4°.-->

<details class="deeper"><summary>Going deeper: the exact step limit</summary>

**The exact limit.** Write C for the curvature matrix of second partials (the Hessian, usually H, but H is entropy in this series); here it has 2 and 4 on the diagonal. The second-order expansion f(z − η∇f) ≈ f(z) − η ∇f · ∇f + ½η² ∇fᵀC∇f (Goodfellow, Bengio and Courville, Eq. 4.9) is exact for a quadratic like this bowl. So when ∇fᵀC∇f > 0, the step lands lower exactly when 0 < η < 2(∇f · ∇f) ÷ (∇fᵀC∇f). Here ∇fᵀC∇f = 2 × 2² + 4 × 4² = 72: the limit is 40/72 ≈ 0.556, and the best step is half that, 20/72 ≈ 0.278 (Eq. 4.10). Repeated steps have a tighter limit: Try it 2 lets you find it, and [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/) works it out.

</details>

## Key terms

| Term | Meaning |
|---|---|
| Partial derivative, ∂f/∂z₁ | How f changes when only z₁ moves, with everything else frozen |
| Gradient, ∇f | The vector of all partial derivatives; points steepest uphill |
| Directional derivative, D_a f | The slope in a unit direction a: ∇f · a = ‖∇f‖ cos φ |
| Contour line | A curve where f has one value; on this bowl, ellipses around (0, 0) |
| Gradient step | z ← z − η∇f |
| Step size, η | How far each step moves against the gradient; Episode 9 calls it the learning rate |
| Curvature | How fast the slope itself changes; in f(η) = 3 − 20η + 36η² it is the 36η² term that makes big steps go uphill |
| Gradient descent | Taking gradient steps over and over |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, prints each line of the worksheet, plots the bowl and the curves, and checks every value with an `assert`. It runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| 1 | The four-word softmax gradient, checked by nudging each score; the bowl's height, gradient and length | −0.70, +0.20, +0.15, +0.35 · 3 · (2, 4) · √20 ≈ 4.47 |
| 2 | Three directions by hand, each measured; the steepest of 3,600 unit directions | 2 · 4 · 4.47 |
| 3 | `gradient_step_by_hand` for η = 0.1 and η = 1; the curve 3 − 20η + 36η² expanded line by line and checked against the bowl; the limits; f(η) with the decrease zone (plot) | 1.36 · 19 · 0.556 · 0.278 → 0.222 |
| 4 | The myth's angle; the bowl's contours with ∇f, −∇f, the way to the bottom and both landing points (plot); the check question | 18.4° · the check question (answers hidden) |
| 5 | Try it: η = 0.5 and 0.6, a gradient-descent loop with your own η (plot), and the slope along (1, 1)/√2 | your predictions and slope, checked |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 06 - The Gradient and the Step/notebook.ipynb"
# PASS  Episode 06 - The Gradient and the Step/notebook.ipynb
```

## Try it

About 15 minutes.

1. From (1, 1), try η = 0.5 and η = 0.6 with the formula 3 − 20η + 36η², and see which side of 3 each lands on.
2. In the notebook, run gradient descent with your own step size and watch it settle, or blow up.
3. Find the slope in the direction (1, 1)/√2 by hand. Put your answer in the notebook's `my_slope` to check it.

## Check your understanding

1. Mat's surprisal under softmax has slopes −0.70, +0.20, +0.15 and +0.35 with respect to the four scores. What do they add to, and why can't you push one probability up on its own?
2. On the bowl f = z₁² + 2z₂², what are the height, the gradient and the gradient's length at (1, 1)?
3. At (1, 1), what is the slope in the directions (1, 0), (0, 1) and (2, 4)/√20? Why is the last one the steepest?
4. From (1, 1), a step with η = 1 lands at (−1, −3). Is f higher or lower than where it started, and why?
5. Same bowl, at (2, 1). What is the gradient, which unit direction lowers f fastest, and roughly how much does f fall per unit of distance that way?
6. True or false: the negative gradient points to the bottom of the bowl.

<details><summary>Answers</summary>

1. Zero. Under softmax the probabilities always add to 1, so if mat goes up the others must go down. The knob is the score, and raising mat's score lowers its surprisal while raising any other score raises it.
2. Height 1 + 2 = 3. Gradient (2 × 1, 4 × 1) = (2, 4). Length √(4 + 16) = √20 ≈ 4.47.
3. 2, 4 and 20 ÷ 4.47 = 4.47. The slope in a unit direction is ∇f · a = ‖∇f‖ cos φ, largest when the angle φ to the gradient is zero.
4. Higher: 1 + 2 × 9 = 19, up from 3. Along that line f(η) = 3 − 20η + 36η², which is below the starting height of 3 only for 0 < η < 0.556. At η = 1 the curvature term wins.
5. ∇f = (4, 4). Fastest decrease: (−1, −1)/√2. It falls at about ‖∇f‖ = √32 = 4√2 ≈ 5.66 per unit distance.
6. False. At (1, 1), −∇f = (−2, −4) and the direction to the bottom is (−1, −1); the angle between them is about 18.4°. Steepest-down is square to the contour line, and these contours are stretched ellipses.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"The gradient points along the contour line."** The gradient is at right angles to the contour. Walking along the contour does not change f, so the slope there is 0, and the angle with the gradient is exactly 90°. [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#gradient&m=4)
2. **"Minus the gradient points at the bottom of the bowl."** It points steepest downhill from here. At (1, 1) that is (−2, −4), while the bottom is in direction (−1, −1): about 18.4° off, because the bowl is stretched. [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#gradient&m=5)
3. **"A step against the gradient always lands lower."** Only a small enough step. From height 3, η = 0.1 lands at 1.36; η = 1 lands at 19. [Try it](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#step&m=3)

<details class="deeper"><summary>Going deeper: when −∇f does point at the bottom</summary>

**When does −∇f point at the bottom?** On this bowl, −∇f at (z₁, z₂) is (−2z₁, −4z₂), while the bottom lies in the direction (−z₁, −z₂). They agree only at special points (try [Mission 6, *Aim at the bottom*](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html#gradient&m=6)). On a round bowl, z₁² + z₂², −∇f = (−2z₁, −2z₂) always points at the bottom. So the miss comes from unequal curvature, 2 along z₁ and 4 along z₂: −∇f is square to the contour, and at most places on an oval the contour is not square to the line to its center. [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/) shows what a badly stretched bowl does to repeated steps, and [Episode 12](../Episode%2012%20-%20Momentum%2C%20by%20Hand/) adds momentum to help.

</details>

## Further reading

**Start here (beginner)**

- 3Blue1Brown, ["Gradient descent, how neural networks learn"](https://www.3blue1brown.com/lessons/gradient-descent) (video and lesson).

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), [chapter 4](https://www.deeplearningbook.org/contents/numerical.html), §4.3 (gradient-based optimization) and §4.3.1 (curvature, and why a gradient step can move uphill).
- OpenStax, [*Calculus Volume 3*](https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient), §4.6 (directional derivatives and the gradient).

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 6".

## Corrections

- Numbering: the video says backpropagation is "episode fourteen". It is now Episode 17, Deep Networks and Backpropagation. The [transcript](transcript/Episode%2006%20-%20The%20Gradient%20and%20the%20Step%20-%20transcript.txt) carries a note.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 6: Calculus for Learning, Part 2: The Gradient and the Step. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/5emurxC67Mw

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep06,
  author = {Espinoza, Mark D.},
  title  = {Episode 6: Calculus for Learning, Part 2: The Gradient and the Step},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/5emurxC67Mw}
}
```

</details>

---

**Previous:** [Episode 5, Calculus for Learning, Part 1: Derivatives and the Chain Rule](https://youtu.be/gYxNFd3bLk8) · [episode page](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/)

**Next:** [Episode 7, What Learning Means, Part 1: The Loss, by Hand](https://youtu.be/ia7aFhn_20k) · [episode page](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/). Mat's surprisal is one term; training averages thousands of them into a single number, the loss.

[← Back to the course](../README.md)
