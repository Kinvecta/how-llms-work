# Episode 5 · Derivatives and the Chain Rule

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/gYxNFd3bLk8) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%2041%20s%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/VlrSOMDDYk0)

<a href="https://youtu.be/gYxNFd3bLk8"><img src="thumbnail.png" width="560" alt="Watch Episode 5: Derivatives and the Chain Rule"></a>

**Practice and review:** [Worksheet](worksheet.md) (pencil and paper, with answers) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 5 playground](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html): four scenes, *The slope, slowly*, *Slope of surprisal*, *The chain rule* and *The chain as a graph*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/05/playground.html"><img src="playground.jpg" width="560" alt="The Episode 5 playground: The slope, slowly · Slope of surprisal · The chain rule · The chain as a graph"></a>

**En español:** [video en español](https://youtu.be/_1gPsO11-Ek) · [página del episodio en español](../es/Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/)

**Length:** 13:09 · **Part I:** Foundations · **Math:** f′(z), the power rule, the quotient rule and the calculus chain rule · **Code:** NumPy and matplotlib, runs anywhere

A hiker stands on a mountainside in thick fog. No map, no view of the valley, only the tilt of the ground under her boots. That one feeling, the tilt, is how a language model learns, and it has a name: the derivative. Episode 4 left mat's surprisal at 1.204 nats; this episode, part 1 of Calculus for Learning, finds which way to nudge the model to make it smaller, and by how much. Every step is worked by hand: a slope the slow way, the power rule proved instead of memorized, the quotient rule written out, and the calculus chain rule pushed all the way through a real softmax to a slope of −0.70.

## Before you watch

> **You will need:** [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) (softmax and surprisal, −ln p) and school algebra: expanding (z + h)². Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (24 chapters)</summary>

- [0:00](https://youtu.be/gYxNFd3bLk8?t=0) Intro, then: a hiker in the fog
- [0:35](https://youtu.be/gYxNFd3bLk8?t=35) The tilt has a name: the derivative
- [1:05](https://youtu.be/gYxNFd3bLk8?t=65) Two parts
- [1:30](https://youtu.be/gYxNFd3bLk8?t=90) A speedometer: rate of change right now
- [1:59](https://youtu.be/gYxNFd3bLk8?t=119) A derivative is a slope · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=2)
- [2:22](https://youtu.be/gYxNFd3bLk8?t=142) By hand: a slope the slow way · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=1)
- [3:11](https://youtu.be/gYxNFd3bLk8?t=191) Proof in 3 lines: why z² has slope 2z · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=4)
- [4:04](https://youtu.be/gYxNFd3bLk8?t=244) The power rule and the log rule
- [4:22](https://youtu.be/gYxNFd3bLk8?t=262) The slope of surprisal, −ln p · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#surprisal&m=1)
- [4:43](https://youtu.be/gYxNFd3bLk8?t=283) Predict, then measure · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#surprisal&m=2)
- [5:13](https://youtu.be/gYxNFd3bLk8?t=313) The calculus chain rule · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#graph&m=3)
- [5:53](https://youtu.be/gYxNFd3bLk8?t=353) By hand: a tiny chain · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=3)
- [6:24](https://youtu.be/gYxNFd3bLk8?t=384) The real chain: score → probability → surprisal
- [7:07](https://youtu.be/gYxNFd3bLk8?t=427) Math Lab: the outer and inner links · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=1)
- [7:36](https://youtu.be/gYxNFd3bLk8?t=456) Where p(1 − p) comes from: the quotient rule
- [8:16](https://youtu.be/gYxNFd3bLk8?t=496) Plug in, cancel, get 0.21
- [8:57](https://youtu.be/gYxNFd3bLk8?t=537) It is just p(1 − p)
- [9:28](https://youtu.be/gYxNFd3bLk8?t=568) Multiply the links: −0.70 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=2)
- [10:04](https://youtu.be/gYxNFd3bLk8?t=604) Testing the prediction, small and big · [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#chain&m=5)
- [10:46](https://youtu.be/gYxNFd3bLk8?t=646) Recap
- [11:16](https://youtu.be/gYxNFd3bLk8?t=676) One question
- [11:38](https://youtu.be/gYxNFd3bLk8?t=698) The answer
- [12:07](https://youtu.be/gYxNFd3bLk8?t=727) Try this week
- [12:41](https://youtu.be/gYxNFd3bLk8?t=761) Next: Part 2, the gradient

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- What a derivative is: a rate of change at one point, like a speedometer, and the small-change rule f(z + Δ) ≈ f(z) + Δ · f′(z)
- How to find a slope the slow way (7, 6.1, 6.01 for z² at 3) and why the power rule gives exactly 6
- How to prove the power rule in three lines, and why the "extra bit" in each secant slope is the step itself
- Why the slope of surprisal, −ln p, is −1/p, and how well it predicts a small nudge (1.137 against the true 1.139)
- The calculus chain rule, d/dz f(g(z)) = f′(g(z)) · g′(z), and why it is not Episode 4's chain rule of probability
- The quotient rule, and how it turns the slope of a softmax probability into p(1 − p)
- How the chain rule runs through softmax: score → probability → surprisal, with slope −(1 − p) = −0.70
- Why a slope is a local guide, not a promise for big steps

## Key ideas

> **In plain words.** A hiker in thick fog cannot see the valley, only feel the tilt of the ground under her boots. That tilt is the derivative: like a speedometer, it says how fast the output is changing right where you are. When one quantity feeds the next, the tilts of the links multiply, which tells us which way to nudge a model's score, but only for a short step, because a tilt describes just the ground near her feet.

<!--fig new:ep05-chain-links | The episode in two chains. Each arrow is a link with its slope, and the slopes multiply: 6 × 3 = 18 for the tiny chain g(z) = 3z, f(u) = u² at z = 1, and (−3.33) × 0.21 = −0.70 for mat's score → probability → surprisal.-->

- The derivative f′(z) is the slope of f at z: how fast the output changes, per unit of input, right at one point. For a small nudge Δ, f(z + Δ) ≈ f(z) + Δ · f′(z).
- The secant slope of z² with step Δ is exactly 2z + Δ. Let the step shrink and 2z is what's left: the power rule, proved.
- Rules save the slow work: d/dz z² = 2z and d/dz ln z = 1/z. So surprisal S(p) = −ln p has slope −1/p.
- The calculus chain rule multiplies the effects along a chain: nudge z, g moves by g′ times the nudge, and f moves by f′ times that.
- Through softmax, with the other words' weight R held fixed, the quotient rule gives the probability of mat a slope of R · eᶻ ÷ (eᶻ + R)², which is p(1 − p). Mat's surprisal then has slope (−1/p) · p(1 − p) = −(1 − p).
- The slope is local: it predicts a small nudge almost exactly, and a big step badly, because the curve bends away from the straight line.

## Worked by hand

**A slope the slow way: f(z) = z² at z = 3** (f(3) = 9).

Watch this part: [2:22 By hand: a slope the slow way](https://youtu.be/gYxNFd3bLk8?t=142)

> **In plain words.** A speedometer does not tell you your average speed over the whole trip, only how fast you are going right now. To read a curve the same way, take the change over a step, divide by the step, and shrink the step: 1, then 0.1, then 0.01. The readings settle onto one number.

| Step | New value | Change | Slope | = 2z + step |
|---|---|---|---|---|
| 1 | f(4) = 16 | 16 − 9 = 7 | 7 ÷ 1 = **7** | 6 + 1 |
| 0.1 | 3.1² = 9.61 | 0.61 | 0.61 ÷ 0.1 = **6.1** | 6 + 0.1 |
| 0.01 | 3.01² = 9.0601 | 0.0601 | 0.0601 ÷ 0.01 = **6.01** | 6 + 0.01 |
| Power rule | d/dz z² = 2z | | 2 × 3 = **6** | step → 0 |

**What to notice:** the Change column shrinks toward 0 (7, then 0.61, then 0.0601), yet Change ÷ Step does not shrink with it: it settles. That settling value is the derivative.

<!--fig new:ep05-secants-close-in | Left: z² near z = 3. The step-1 secant, from z = 3 to z = 4, rises 7 over a run of 1 and leans steeper than the tangent; the 0.1 and 0.01 secants lie on the tangent at this scale. Right: the three secant slopes 7, 6.1 and 6.01 close in on 6.-->

<details class="deeper"><summary>Going deeper: when there is no slope</summary>

**When there is no slope.** The derivative is the number the secant slopes settle on as the step Δ shrinks, and it exists only when they settle on the same number from both sides. For z² they do. For f(z) = |z| at z = 0 they do not: every step to the right gives slope +1 and every step to the left gives −1, so that corner has no slope. The small-change rule f(z + Δ) ≈ f(z) + Δ · f′(z) (Goodfellow, Bengio and Courville, §4.3, p. 81) assumes the slope exists. [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) applies the same idea to several inputs, freezing all but one.

</details>

Watch this part: [3:11 Proof in 3 lines: why z² has slope 2z](https://youtu.be/gYxNFd3bLk8?t=191)

> **In plain words.** Instead of trusting the pattern 7, 6.1, 6.01, we can see where it comes from. Multiply out the height after a step Δ, take away the old height, and divide by the step: the only part that depends on the step is a single Δ, so when the step shrinks to "right now", just 2z is left.

**The power rule, proved.** (z + Δ)² = z² + 2zΔ + Δ². Subtract z²: the change is 2zΔ + Δ². Divide by Δ: **2z + Δ**. As Δ → 0, the slope is 2z; at z = 3, 6.

<!--fig new:ep05-square-grows | The same proof as areas. A square of side 3 grows by a step Δ: the new area is the old 9, plus two strips of 3 × Δ, plus a corner of Δ × Δ. For Δ = 1 the change is 3 + 3 + 1 = 7, so the slope is 6 + 1; for Δ = 0.1 it is 0.3 + 0.3 + 0.01 = 0.61, so the slope is 6 + 0.1.-->

Watch this part: [4:22 The slope of surprisal, −ln p](https://youtu.be/gYxNFd3bLk8?t=262) · [4:43 Predict, then measure](https://youtu.be/gYxNFd3bLk8?t=283)

> **In plain words.** Surprisal has a slope too. Read it at p = 0.30, use it to guess the surprisal after a small nudge to 0.32, and then check the guess against the true value.

Surprisal's slope at p = 0.30 is −1 ÷ 0.30 = −3.33. Nudge p to 0.32: the prediction 1.204 − 0.02 × 3.33 ≈ 1.137; the true −ln 0.32 = 1.139. Off by 0.002.

Watch this part: [5:13 The calculus chain rule](https://youtu.be/gYxNFd3bLk8?t=313) · [5:53 By hand: a tiny chain](https://youtu.be/gYxNFd3bLk8?t=353)

> **In plain words.** Most real functions are chains: first g acts on z, then f acts on what g gives it. Read it as cause and effect: nudge z and g moves; that move in g then moves f. We find how strongly each link passes a nudge along, on its own, and the rule says how to combine them; a tiny example comes first, because we can check it the long way.

**The calculus chain rule.** Tiny example first: g(z) = 3z, f(u) = u², at z = 1, so g = 3, g′ = 3, f′(3) = 6, and 6 × 3 = **18**. The long way: f(g(z)) = 9z², derivative 18z, at 1: 18.

<details class="deeper"><summary>Going deeper: more than two links</summary>

**More than two links.** For three links, d/dz c(f(g(z))) = c′(f(g(z))) · f′(g(z)) · g′(z): one slope per link, each taken at the value that link receives (OpenStax, Key Equations, gives the two-link rule; apply it twice). Every link must have a slope where it is used. Put c(v) = 5v after the tiny chain: the slopes 3, 6 and 5 multiply to 90, and the long way, 5 × 9z² = 45z², has slope 90z, which is 90 at z = 1. Episode 17 (backpropagation) applies this rule link after link; [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) first lets many scores move at once.

</details>

**Math Lab: through softmax.** z is the score for mat; R = 0.20 + 0.15 + 0.35 = 0.70 is held fixed; g(z) = eᶻ ÷ (eᶻ + R) and f(p) = −ln p. Start at z = ln 0.30, so g = 0.30 (these four probabilities are Model A, Episode 4's toy distribution; Episode 1 measured GPT-2 and found floor 7.6%, "mat" 0.40%).

<details class="deeper"><summary>Going deeper: what "R held fixed" means</summary>

**What "R held fixed" means.** R adds up e raised to each other word's score. Only mat's score z moves, so R really is fixed. R = 0.70 equals the other words' probabilities (0.20 + 0.15 + 0.35) only while the bottom, eᶻ + R, is 1, as at the start; after a +0.1 nudge the bottom is 1.032. Episode 4's shift check says adding the same number to every score changes no probability, so we may start from scores where the bottom is 1.

</details>

Watch this part: [7:07 Math Lab: the outer and inner links](https://youtu.be/gYxNFd3bLk8?t=427) · [7:36 Where p(1 − p) comes from: the quotient rule](https://youtu.be/gYxNFd3bLk8?t=456) · [9:28 Multiply the links: −0.70](https://youtu.be/gYxNFd3bLk8?t=568) · [10:04 Testing the prediction, small and big](https://youtu.be/gYxNFd3bLk8?t=604)

> **In plain words.** The model's knob is a score. Softmax turns that score into mat's probability, and surprisal turns the probability into how surprised the model is, so a nudge to the score passes through two links. We find each link's tilt on its own, multiply them, and then test the answer on a small nudge and a big step.

| Link | Work | Result |
|---|---|---|
| Outer: f′(p) = −1/p | −1 ÷ 0.30 | **−3.33** |
| Inner, quotient rule | (top′ · bottom − top · bottom′) ÷ bottom², top = eᶻ, bottom = eᶻ + R, both slopes eᶻ | [eᶻ(eᶻ + R) − eᶻ · eᶻ] ÷ (eᶻ + R)² |
| Cancel eᶻ · eᶻ | R · eᶻ ÷ (eᶻ + R)² | g′(z) |
| Numbers | eᶻ = 0.30, bottom = 0.30 + 0.70 = 1; 0.70 × 0.30 ÷ 1² | **0.21** |
| Rewrite | eᶻ ÷ bottom = p, R ÷ bottom = 1 − p, so p(1 − p) = 0.30 × 0.70 | **0.21** |
| Multiply | (−1 ÷ 0.30) × 0.21 = −(0.21 ÷ 0.30) | **−0.70** |
| Shortcut | (1/p) · p(1 − p) = 1 − p, so −(1 − p) | **−0.70** |
| Nudge z by +0.1 | predicted drop 0.1 × 0.70 = 0.070; p 0.300 → 0.321, S 1.204 → 1.135 | actual drop **0.069** |
| Step z by +1.0 | predicted drop 0.70; p → 0.538, S → 0.620 | actual drop **0.584** |

**What to notice:** the −0.70 comes out twice, once by multiplying the two links and once by the shortcut −(1 − p). The last two rows then compare the straight-line prediction with the real drop, once for a small nudge and once for a big step.

<!--fig new:ep05-nudge-vs-step | Left: mat's surprisal against its score, with the straight line of slope −0.70 from z = ln 0.30. A nudge of +0.1 lands at 1.135 and a step of +1.0 at 0.620. Right: the predicted drop and the real drop are 0.070 and 0.069 for the nudge, 0.70 and 0.584 for the step.-->

<details class="deeper"><summary>Going deeper: the same slope without the quotient rule</summary>

**Without the quotient rule.** Take the log first: S = −ln p = −z + ln(eᶻ + R). The slope of −z is −1, and the slope of ln(eᶻ + R) is eᶻ ÷ (eᶻ + R), which is p (d/dz ln g = g′ ÷ g, OpenStax, Key Equations). So the slope of S is −1 + p = −(1 − p), the same −0.70 at p = 0.30, for any R. This is the route that scales to many words: [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) takes it for all four scores at once. It needs eᶻ + R > 0, which always holds.

</details>

## Key terms

| Term | Meaning |
|---|---|
| Derivative, f′(z) | The slope of f at z: how fast the output changes, per unit of input, at one point |
| Small-change rule | f(z + Δ) ≈ f(z) + Δ · f′(z), good for a small Δ |
| Secant slope | (f(z + Δ) − f(z)) ÷ Δ: the slope measured with a finite step; it closes in on f′(z) as Δ shrinks |
| Power rule | d/dz zⁿ = n zⁿ⁻¹; for z², 2z |
| Quotient rule | (top ÷ bottom)′ = (top′ · bottom − top · bottom′) ÷ bottom² |
| Calculus chain rule | d/dz f(g(z)) = f′(g(z)) · g′(z): multiply the effects along a chain. Not the chain rule of probability |
| Surprisal slope | d/dp (−ln p) = −1/p |
| Softmax slope, p(1 − p) | The slope of a softmax probability with respect to its own score |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, prints each line of the worksheet, plots the curves, and checks every value with an `assert`. It runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| 1 | The speedometer idea; `slope_by_hand` for z² at 3; the power-rule proof checked for several steps; the rules; secants closing in on the tangent (plot) | 7, 6.1, 6.01 → 6 · 2z + Δ |
| 2 | Surprisal's slope and the 0.30 → 0.32 check; −ln p with its tangent (plot) | −3.33 · 1.137 vs 1.139 |
| 3 | `chain_by_hand` for the tiny example; softmax with R held fixed; the quotient rule worked out and checked against finite differences and p(1 − p); multiply the links | 18 · −3.33 · 0.21 · −0.70 |
| 4 | `nudge_by_hand` for +0.1 and +1.0; surprisal against the score with the +1.0 gap (plot) | 0.069 · 0.584 |
| 5 | The check question, by hand and measured on the real chain | your answers, checked |
| 6 | Try it: z³ at 2 with a hint for proving 3z², your own nudge, the quotient rule at p = 0.50 | your answers, checked · your numbers |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 05 - Derivatives and the Chain Rule/notebook.ipynb"
# PASS  Episode 05 - Derivatives and the Chain Rule/notebook.ipynb
```

## Try it

About 15 minutes.

1. Find the slope of z³ at 2 the slow way, with steps of 1, 0.1 and 0.01. Then prove the rule the way the video did for z². Put your answer in the notebook's `my_answer` to check it.
2. In the notebook, nudge mat's score by 0.1 and confirm the drop of about 0.07. Then try a bigger nudge and watch the straight-line prediction drift.
3. Redo the quotient rule with p = 0.50, all on paper, and check your inner link in the notebook's `my_inner`.

## Check your understanding

1. The secant slopes of z² at 3 are 7, 6.1 and 6.01 for steps of 1, 0.1 and 0.01. What is the derivative, and which rule gives it directly?
2. Prove that the secant slope of z² with step Δ is 2z + Δ. What does that say about the 7, 6.1 and 6.01?
3. What is the slope of surprisal, −ln p, at p = 0.30, what does its sign tell you, and how good is the prediction for p = 0.32?
4. With g(z) = eᶻ ÷ (eᶻ + R), R = 0.70 and z = ln 0.30, use the quotient rule to find g′(z). Then check it with p(1 − p).
5. Mat's surprisal has slope −0.70 with respect to mat's score. Roughly how much does surprisal fall if you raise the score by 0.1? Why does the prediction fail for a step of 1.0?
6. Suppose mat's probability were 0.50 instead of 0.30. What are the outer link, the inner link, and the slope of surprisal with respect to mat's score?

<details><summary>Answers</summary>

1. 6. The power rule: d/dz z² = 2z, and 2 × 3 = 6. The secant slopes close in on it as the step shrinks.
2. (z + Δ)² = z² + 2zΔ + Δ²; subtract z² to get 2zΔ + Δ²; divide by Δ to get 2z + Δ. At z = 3: 7 = 6 + 1, 6.1 = 6 + 0.1, 6.01 = 6 + 0.01. The extra bit was always the size of the step, and it vanishes as the step shrinks.
3. −1 ÷ 0.30 = −3.33. Negative: raise mat's probability and its surprisal falls, about 3.33 times as fast. The prediction 1.204 − 0.02 × 3.33 ≈ 1.137 misses the true −ln 0.32 = 1.139 by only 0.002.
4. [eᶻ(eᶻ + R) − eᶻ · eᶻ] ÷ (eᶻ + R)² = R · eᶻ ÷ (eᶻ + R)². With eᶻ = 0.30 and a bottom of 0.30 + 0.70 = 1: 0.70 × 0.30 ÷ 1² = 0.21. And p(1 − p) = 0.30 × 0.70 = 0.21. Same answer, two ways.
5. About 0.1 × 0.70 = 0.070 (the actual drop is 0.069). For a step of 1.0 the prediction says 0.70 but the actual drop is 0.584: the slope is local, and the curve bends away from the straight line.
6. Outer: −1 ÷ 0.50 = −2. Inner: 0.50 × 0.50 = 0.25. Multiply: −2 × 0.25 = −0.50, and the shortcut −(1 − p) agrees.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"The secant slope of z² is 2z − h, or just 2z."** (z + h)² − z² is 2zh + h², so after dividing by h the secant slope is exactly 2z + h: the extra h is added, not taken away. At z = 3 and h = 0.1 it is 6.1; only as h shrinks does it close in on 2z = 6. [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#slope&m=4)
2. **"The straight-line guess for surprisal failed, so the slope must be wrong."** The slope −1 ÷ 0.50 = −2 is right at 0.50. The step from 0.50 to 0.90 is just too big for it: a slope is a local fact (for 0.30 to 0.32 the guess is 1.137 against the true 1.139). [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#surprisal&m=5)
3. **"Add the slopes along a chain."** Each link scales the nudge, so the scalings multiply. For g(z) = 3z and f(u) = u² at z = 1 the slope is 6 × 3 = 18, not 6 + 3 = 9. [Try it](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html#graph&m=3)

## Further reading

**Start here (beginner)**

- 3Blue1Brown, ["The paradox of the derivative"](https://www.3blue1brown.com/lessons/derivatives) and ["Visualizing the chain rule and product rule"](https://www.3blue1brown.com/lessons/chain-rule-and-product-rule), *Essence of calculus*.

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), [chapter 4](https://www.deeplearningbook.org/contents/numerical.html), §4.3 (the derivative and the small-change rule).
- OpenStax, [*Calculus Volume 1*](https://openstax.org/books/calculus-volume-1/pages/3-introduction), chapter 3 (derivatives).

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 5".

## Corrections

None yet.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 5: Calculus for Learning, Part 1: Derivatives and the Chain Rule. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/gYxNFd3bLk8

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep05,
  author = {Espinoza, Mark D.},
  title  = {Episode 5: Calculus for Learning, Part 1: Derivatives and the Chain Rule},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/gYxNFd3bLk8}
}
```

</details>

---

**Previous:** [Episode 4, Probability, Entropy and Perplexity](https://youtu.be/WAzPH6pRwUc) · [episode page](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/)

**Next:** [Episode 6, Calculus for Learning, Part 2: The Gradient and the Step](https://youtu.be/5emurxC67Mw) · [episode page](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/). A real model has millions of numbers, not one. We put all their slopes into one arrow, take a step downhill, and watch a step that's too big send us uphill, from 3 all the way to 19.

[← Back to the course](../README.md)
