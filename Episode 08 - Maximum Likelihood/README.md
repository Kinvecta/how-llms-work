# Episode 8 · Maximum Likelihood, by Hand

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/u1bSbpKfF6g) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2008%20-%20Maximum%20Likelihood/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2008%20-%20Maximum%20Likelihood/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2008%20-%20Maximum%20Likelihood/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2008%20-%20Maximum%20Likelihood%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/nXAHA0oHIo4)

<a href="https://youtu.be/u1bSbpKfF6g"><img src="thumbnail.png" width="560" alt="Watch Episode 8: Maximum Likelihood, by Hand"></a>

**Length:** 10:36 · **Part II:** How Machines Learn · **Math:** Lik(θ) = Π p_θ(xₜ | x<ₜ), −(1/N) ln Lik(θ) = L(θ), −ln p(y) = ½ ln(2πτ²) + (y − ŷ)²/(2τ²) · **Code:** NumPy and matplotlib, runs anywhere

Take two probabilities from Episode 7, 0.30 and 0.60. Multiply them: 0.18. Take minus the log: 1.715. Divide by two: 0.857. That is exactly the loss Episode 7 found by averaging surprisals, but by a completely different road. It's not a coincidence: it's the reason the loss exists. Episode 7 met two losses, squared error for numbers and cross-entropy for words, and they looked like two separate choices. This episode, part 2 of What Learning Means, shows they are one idea wearing two outfits: maximum likelihood. Every step is worked by hand: the likelihood from the chain rule, why a computer can't just multiply (0.5¹⁰⁷⁵ rounds to zero), the four moves from likelihood to loss, the bell curve that hides the square in squared error (0.919, 1.419, and 3.257 versus 2.840 for Episode 7's two lines), and the fine print behind it all.

**Practice and review:** [worksheet](worksheet.md) (pencil and paper, about 20 minutes) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 8 playground](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html): three scenes, *Two roads, one number*, *Logs and the four moves* and *The bell curve*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/08/playground.html"><img src="playground.jpg" width="560" alt="The Episode 8 playground: Two roads, one number · Logs and the four moves · The bell curve"></a>

## Before you watch

> **You will need:** [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/) (the two losses and the numbers 0.30 and 0.60) and [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) (the chain rule for probabilities). Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (23 chapters)</summary>

- [0:00](https://youtu.be/u1bSbpKfF6g?t=0) Intro, then: two roads, one number
- [0:38](https://youtu.be/u1bSbpKfF6g?t=38) Two losses, one idea
- [0:57](https://youtu.be/u1bSbpKfF6g?t=57) Three parts
- [1:23](https://youtu.be/u1bSbpKfF6g?t=83) The likelihood: how probable was what happened?
- [1:43](https://youtu.be/u1bSbpKfF6g?t=103) The chain rule does the work: 0.18 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#roads&m=1)
- [2:05](https://youtu.be/u1bSbpKfF6g?t=125) A second model: higher likelihood, lower loss · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#roads&m=3)
- [2:30](https://youtu.be/u1bSbpKfF6g?t=150) Products shrink, logs add · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#moves&m=3)
- [3:02](https://youtu.be/u1bSbpKfF6g?t=182) The log keeps the winner · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#moves&m=2)
- [3:28](https://youtu.be/u1bSbpKfF6g?t=208) Divide by N, flip the sign: 0.857 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#roads&m=2)
- [3:56](https://youtu.be/u1bSbpKfF6g?t=236) Negative log-likelihood is cross-entropy
- [4:17](https://youtu.be/u1bSbpKfF6g?t=257) Numbers: the Gaussian noise assumption
- [4:38](https://youtu.be/u1bSbpKfF6g?t=278) Where the square hides in the bell curve · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#bell&m=1)
- [5:06](https://youtu.be/u1bSbpKfF6g?t=306) τ = 1 by hand: 0.919 and 1.419 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#bell&m=2)
- [5:33](https://youtu.be/u1bSbpKfF6g?t=333) All three points: 3.257 vs 2.840 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#bell&m=3)
- [6:06](https://youtu.be/u1bSbpKfF6g?t=366) One principle, two losses
- [6:38](https://youtu.be/u1bSbpKfF6g?t=398) The fine print: four assumptions · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#bell&m=5)
- [7:14](https://youtu.be/u1bSbpKfF6g?t=434) Myth: a low training loss means a good model
- [7:37](https://youtu.be/u1bSbpKfF6g?t=457) Why ÷ N matters for the gradient · [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#moves&m=6)
- [8:05](https://youtu.be/u1bSbpKfF6g?t=485) Recap
- [8:33](https://youtu.be/u1bSbpKfF6g?t=513) Your turn
- [8:58](https://youtu.be/u1bSbpKfF6g?t=538) The answer
- [9:33](https://youtu.be/u1bSbpKfF6g?t=573) Try this week
- [10:07](https://youtu.be/u1bSbpKfF6g?t=607) Next: gradient descent

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- What the likelihood is: the probability the model gives to the data that actually happened, with the data fixed and the knobs θ turned
- Why the likelihood of a text is a product of the probabilities we've been using, exactly, by Episode 4's chain rule
- Why a computer can't just multiply the probabilities, and how the log fixes it by turning the product into a sum
- The four moves from likelihood to loss (log, the arg max, divide by N, flip the sign) and why maximizing the likelihood is minimizing the loss
- Where the square in squared error comes from: Gaussian noise with a fixed spread τ
- Why one principle gives both losses: mean squared error for numbers, cross-entropy for words
- The four assumptions behind it, why dividing by N matters for the gradient, and why "a low training loss means a good model" is a myth

## Key ideas

- The likelihood is the probability the model gives to the data that actually happened. The data stay fixed; training turns the knobs θ.
- For text, the chain rule makes the likelihood exactly a product of each word's probability given the words before it. No independence between the words is needed.
- Products of probabilities shrink fast: 0.5¹⁰⁰⁰ ≈ 10⁻³⁰¹, and 0.5¹⁰⁷⁵ rounds to zero on an ordinary computer. The log turns the product into a sum.
- The log only goes up, so it doesn't change the arg max. Dividing by N is rescaling. Flipping the sign turns the biggest into the smallest. So −(1/N) ln Lik(θ) is the mean surprisal, and maximizing the likelihood is minimizing the loss.
- Goodfellow et al. name the cost "the negative log-likelihood, equivalently described as the cross-entropy". Cross-entropy wasn't an arbitrary pick.
- If y = ŷ + Gaussian noise with a fixed spread τ, then −ln p(y) = ½ ln(2πτ²) + (y − ŷ)²/(2τ²): a constant plus the squared error. With τ fixed, the highest likelihood is the least-squares line.
- One principle, two losses. Only the assumed distribution changes: Gaussian for a real number, categorical (the softmax output) for a word.
- Dividing by N doesn't change the winner, but it sets the size of the loss and its gradient, which is why the step size η is set against the mean.

> **In plain words.** Picture the two observed words' probabilities as the sides of a rectangle: 0.30 wide and 0.60 tall. Its area, 0.18, is how likely the model thought it was that both words would turn up. Training turns the knobs θ to make that area bigger, and the loss is minus the log of that area, divided by the number of words, so a bigger area always means a smaller loss.

## Worked by hand

**Two roads, one number** (Episode 7's two observed words, probabilities illustrative).

<sub>Watch this part: [1:23 The likelihood: how probable was what happened?](https://youtu.be/u1bSbpKfF6g?t=83) · [1:43 The chain rule does the work: 0.18](https://youtu.be/u1bSbpKfF6g?t=103)</sub>

> **In plain words.** Road 1 multiplies the two probabilities first, the area of the rectangle, and takes one log at the end. Road 2 first finds each word's surprisal, minus the log of its probability, and then averages. Two ways of reading the same rectangle, and they end on one number.

| Road | Work | Result |
|---|---|---|
| 1: multiply | 0.30 × 0.60 = 0.18; −ln 0.18 = 1.715; ÷ 2 | **0.857** |
| 2: average surprisals | (1.204 + 0.511) / 2 | **0.857** |

**What to notice:** the roads differ only in the order of the moves, and they agree to the last digit.

<!--fig ep08:roads-worked | The two roads drawn out with the episode's numbers: 0.30 and 0.60 multiply to 0.18, whose minus log 1.715 halves to 0.857; the surprisals 1.204 and 0.511 average to the same 0.857.-->

**The likelihood, two models.**

<sub>Watch this part: [2:05 A second model: higher likelihood, lower loss](https://youtu.be/u1bSbpKfF6g?t=125)</sub>

> **In plain words.** Same rectangle picture, a second model. A bigger rectangle means the real data were more probable, and the loss runs the other way.

| Model | Probabilities of the two words | Likelihood | Loss (Episode 7) |
|:--:|:--:|:--:|:--:|
| 1 | 0.30, 0.60 | 0.30 × 0.60 = **0.18** | 0.857 |
| 2 | 0.40, 0.50 | 0.40 × 0.50 = **0.20** | **0.805** |

Higher likelihood, lower loss.

**What to notice:** model 2 lowered one probability, 0.60 to 0.50, and still came out ahead. The likelihood is the product, so what counts is the area of the rectangle, not whether each side went up.

<!--fig new:ep08-likelihood-area | The likelihood as an area, to scale (the full square is probability 1 on each side). Model 1: 0.30 × 0.60 = 0.18, loss 0.857. Model 2: 0.40 × 0.50 = 0.20, loss 0.805. The bigger area has the smaller loss.-->

<details class="deeper"><summary>Going deeper: a likelihood is not a probability of θ</summary>

**Of the data, not of θ.** Lik(θ) is the probability of the fixed data, read as a function of θ. Over the data it is a probability. Over θ it need not add up to 1. Take one word with p_θ(mat) = θ: then Lik(θ) = θ, and ∫₀¹ θ dθ = ½. So maximum likelihood picks the θ that makes the data most probable (Goodfellow, Bengio and Courville, §5.5); it does not say how probable that θ is. Finding it is the job of gradient descent, which starts in [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/).

</details>

**From likelihood to loss.**

<sub>Watch this part: [2:30 Products shrink, logs add](https://youtu.be/u1bSbpKfF6g?t=150) · [3:02 The log keeps the winner](https://youtu.be/u1bSbpKfF6g?t=182) · [3:28 Divide by N, flip the sign: 0.857](https://youtu.be/u1bSbpKfF6g?t=208) · [3:56 Negative log-likelihood is cross-entropy](https://youtu.be/u1bSbpKfF6g?t=236)</sub>

> **In plain words.** Keep multiplying numbers below 1 and the rectangle's area shrinks until the computer rounds it to nothing. Logs turn "times" into "plus", so the sum stays easy to hold. The last two moves only rescale and turn things around, so the best θ stays the best θ.

<!--fig new:ep08-underflow | The product 0.5ⁿ is halved with every word. At n = 1000 it is about 10⁻³⁰¹, still held; at n = 1075 a float64 rounds it to 0. Its log is a sum, an ordinary number.-->

| Step | Work | Result |
|---|---|---|
| The problem | 0.5¹⁰⁰⁰ · 0.5¹⁰⁷⁵ in float64 | **≈ 9.33 × 10⁻³⁰²** (about 10⁻³⁰¹) · **0** |
| Move 1: log, product → sum | ln(0.3 × 0.6) = ln 0.3 + ln 0.6 = −1.204 + (−0.511) | **−1.715** |
| Move 2: the arg max doesn't change | 0.20 > 0.18, and ln 0.20 = −1.609 > ln 0.18 = −1.715 | same winner |
| Move 3: divide by N = 2 | −1.715 / 2 | **−0.857** |
| Move 4: flip the sign | −(−0.857) | **0.857 = the loss** |

**What to notice:** the log and the division by N change the number but never the winner: 0.20 beats 0.18 before the log and after it. Only the sign flip turns the order around, so the largest likelihood becomes the smallest loss.

<!--fig new:ep08-four-moves | The four moves on both models, step by step. Model 2 stays ahead through the likelihood (0.20 against 0.18), the log (−1.609 against −1.715) and the division by N (−0.805 against −0.857); the flip makes it the smaller loss, 0.805 against 0.857.-->

<details class="deeper"><summary>Going deeper: any increasing function keeps the winner</summary>

**Why the arg max survives.** If g is strictly increasing, then g(a) > g(b) exactly when a > b, so arg max g(Lik) = arg max Lik. The log is one such g, and dividing by a fixed N > 0 is another (Goodfellow, Bengio and Courville, §5.5). The sign flip is strictly decreasing, so it turns arg max into arg min. Conditions: N must not depend on θ, and ln needs Lik > 0. The base of the log does not move the winner: log₂ gives bits, the nats divided by ln 2 ([Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/)).

</details>

**The Gaussian case, τ = 1** (Episode 7's dots (1, 2), (2, 4), (3, 5)).

<sub>Watch this part: [4:17 Numbers: the Gaussian noise assumption](https://youtu.be/u1bSbpKfF6g?t=257) · [4:38 Where the square hides in the bell curve](https://youtu.be/u1bSbpKfF6g?t=278) · [5:06 τ = 1 by hand: 0.919 and 1.419](https://youtu.be/u1bSbpKfF6g?t=306) · [5:33 All three points: 3.257 vs 2.840](https://youtu.be/u1bSbpKfF6g?t=333)</sub>

> **In plain words.** For a number instead of a word, the model's guess ŷ sits at the middle of a bell curve, and the true y lands somewhere under it. The farther y lands from the middle, the less likely it was. With τ = 1, the price of that miss is a fixed constant plus half the miss squared, and that is where the square in squared error hides.

| Step | Work | Result |
|---|---|---|
| The constant | ½ ln 2π: 2π ≈ 6.283, ln 6.283 ≈ 1.838, ½ × 1.838 | **0.919** |
| Line A's miss of 1 | 0.919 + 1²/2 = 0.919 + 0.5 | **1.419** |
| A perfect hit | the constant only | **0.919** |
| Three constants | 3 × 0.919 | 2.757 |
| Line A (W = 2, β = 0), squared errors sum to 1 | 2.757 + ½ × 1 | **3.257** |
| Line B (W = 1.5, β = 2/3), squared errors sum to 1/6 | 2.757 + ½ × 1/6 = 2.757 + 0.083 | **2.840** |

The constant is the same for both lines; only half the sum of squared errors differs. So with a fixed τ, the line with the highest likelihood is exactly the least-squares line, line B.

**What to notice:** line B's misses cost one sixth of line A's, 1/12 = 0.083 against 0.5 (the squared errors are 1/6 and 1, each halved). That gap is the whole difference between 3.257 and 2.840.

<!--fig new:ep08-bell-cost | The price of a miss at τ = 1 is 0.919 plus half the miss squared: 0.919 for a perfect hit, 1.419 for a miss of 1. Over the three dots, the constant 2.757 is shared; line A adds 0.5 for a total of 3.257, line B adds 0.083 for 2.840.-->

<details class="deeper"><summary>Going deeper: the Gaussian for N dots</summary>

**For N dots.** For one dot, −ln p(y) = ½ ln(2πτ²) + (y − ŷ)²/(2τ²), where ŷ is the model's prediction. If the noise on each dot is independent and has the same τ, the costs add: Σ −ln p = N · ½ ln(2πτ²) + (1/(2τ²)) Σ (y − ŷ)². Divide by N and the second part is the mean squared error of [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/), over 2τ² (Goodfellow, Bengio and Courville, Eqs. 5.63–5.66). With τ = 1 and N = 3, line A: 3 × 0.919 + ½ × 1 = 3.257. Conditions: independent Gaussian noise, with one τ shared by every dot and held fixed. Learn τ as well and the N ln τ term no longer drops out, so the loss is no longer plain squared error.

</details>

**Two losses, one principle.**

<sub>Watch this part: [6:06 One principle, two losses](https://youtu.be/u1bSbpKfF6g?t=366)</sub>

| Output | Assumed distribution | Maximum likelihood gives |
|---|---|---|
| A real number | Gaussian noise, fixed τ | Mean squared error |
| A word from the vocabulary | Categorical (the softmax output) | Cross-entropy |

<details class="deeper"><summary>Going deeper: likelihood and KL divergence</summary>

**One new point.** Write p for the model's probabilities over the vocabulary and q for the one-hot target of [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/): 1 for the observed word and 0 for every other. The cross-entropy −Σ_w q(w) ln p(w) keeps one term, −ln p(observed word), that word's term of the loss (Goodfellow, Bengio and Courville, §6.2.1.1, Eq. 6.12; Bishop §4.3.4, Eq. 4.108). Seen another way, maximum likelihood minimizes D_KL(p̂_data ‖ p_model), the gap between the training data's own distribution and the model's (Goodfellow, Bengio and Courville §5.5, Eqs. 5.59–5.60).

</details>

**Sum or mean.** The two-word sum, 1.715, has a gradient twice as big as the mean, 0.857 (N = 2). With millions of words, the sum's gradient would be millions of times bigger.

<sub>Watch this part: [7:37 Why ÷ N matters for the gradient](https://youtu.be/u1bSbpKfF6g?t=457)</sub>

## Key terms

| Term | Meaning |
|---|---|
| Likelihood, Lik(θ) | The probability the model gives to the data that actually happened, as a function of the knobs θ |
| Maximum likelihood | Choosing the θ that makes the real data most probable |
| Chain rule | p(sequence) = the product of each word's probability given the words before it (Episode 4); exact |
| Log likelihood | ln Lik(θ): the sum of the log probabilities |
| Negative log likelihood (NLL) | −ln Lik(θ); divided by N, it is the loss |
| Underflow | A product so small the computer rounds it to zero (0.5¹⁰⁷⁵ in float64) |
| Arg max | The θ that gives the largest value; the log doesn't change it |
| Gaussian (bell curve) | The noise distribution behind squared error |
| Spread, τ (tau) | How wide the bell curve is. Goodfellow et al. use another letter; this series saves σ for the sigmoid |
| Categorical distribution | A probability for each word in the vocabulary: the softmax output |
| Generalization | Doing well on data the model has never seen (Episode 13) |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, prints each line of the worksheet, plots the likelihoods, the underflow, the bell curve and the grid search, and checks every value with an `assert`. It runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| 1 | Two roads to one number; the chain rule checked on a made-up joint distribution; two models side by side (plot) | 0.18 → 1.715 → 0.857 · 0.20 · 0.805 |
| 2 | Underflow in float64 (plot); log turns product into sum; the arg max unchanged; divide by N and flip the sign | 9.33 × 10⁻³⁰² · 0 · −1.715 · −1.609 · −0.857 → 0.857 |
| 3 | The Gaussian density and its negative log likelihood with spread τ, checked numerically; τ = 1 by hand; lines A and B (plot); a grid search over W and β where the lowest MSE and the highest likelihood land on the same line (plot); the two-losses table | 0.919 · 1.419 · 3.257 · 2.840 · W 1.5, β 2/3 |
| 4 | The four assumptions; the myth; the gradient of the sum versus the mean, factor N | 1.715 vs 0.857: × 2 |
| 5 | The check question | your answers, checked |
| 6 | Try it: three probabilities two ways, the grid search with your own τ, and line C's Gaussian negative log likelihood, each with a self-check | your numbers |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 08 - Maximum Likelihood/notebook.ipynb"
# PASS  Episode 08 - Maximum Likelihood/notebook.ipynb
```

## Try it

About 15 minutes.

1. Multiply three probabilities, then add their logs, and check you get the same answer both ways (`my_probs`, `my_product`, `my_log_sum`).
2. In the notebook, run the grid search and watch the lowest loss and the highest likelihood land on the same line. Change `my_tau` and check the winner doesn't move.
3. Work out the Gaussian negative log likelihood (τ = 1) for line C from Episode 7: W = 1.5, β = 1/2. Put your answer in `my_nll_C`; the notebook keeps the answer hidden until you do.

The one mistake to avoid: treating a low training loss as proof the model is good. It only says the model fits what it has already seen.

## Check your understanding

1. What does the likelihood measure, and what stays fixed while training turns the knobs?
2. Why is the likelihood of a text a product of the word probabilities, and does that need the words to be independent?
3. Model 1 gives two observed words 0.30 and 0.60; model 2 gives them 0.40 and 0.50. Which has the higher likelihood, and which has the lower loss?
4. Why does a computer work with the log likelihood, and why doesn't taking the log change which θ wins?
5. A batch has three words, with probabilities 0.5, 0.25 and 0.8 on the observed words. What is the likelihood, and what is the mean loss L?
6. With τ = 1, what does a prediction that misses by two pay in negative log likelihood?
7. Where does the square in squared error come from, and what must stay fixed for least squares to be maximum likelihood?
8. True or false: a low training loss means a good model.

<details><summary>Answers</summary>

1. The probability the model gives to the data that actually happened. The data stay fixed; training turns θ and watches that probability change.
2. Episode 4's chain rule: the probability of a sequence is exactly the product of each word's probability given the words before it. No: each factor already conditions on the words before it, so no independence between the words is needed (only between training sequences).
3. Model 2: 0.40 × 0.50 = 0.20 beats 0.30 × 0.60 = 0.18, and its loss, 0.805, is below model 1's 0.857. Higher likelihood, lower loss.
4. Products of many probabilities underflow: 0.5¹⁰⁷⁵ rounds to zero in float64. The log turns the product into a sum. The log only goes up, so the biggest likelihood still has the biggest log likelihood: ln 0.20 = −1.609 beats ln 0.18 = −1.715.
5. 0.5 × 0.25 = 0.125, × 0.8 = 0.1. −ln 0.1 = 2.303, divided by three terms: L = 0.768 nats.
6. The constant ½ ln 2π = 0.919, plus 2²/2 = 2: 2.919.
7. From assuming y = ŷ + Gaussian noise: minus the log of the bell curve's density is a constant, ½ ln(2πτ²), plus the squared error over 2τ². The spread τ must stay fixed, so the constant and the factor 1/(2τ²) don't depend on the knobs.
8. False. The loss is averaged over the training data. A model can memorize those and still stumble on text it has never seen; whether it generalizes is a separate question (Episode 13).

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"A higher likelihood goes with a higher loss."** "Higher" and "lower" sound like a swap. But loss = −ln(likelihood) ÷ N, so the higher likelihood always has the lower loss: 0.40 × 0.50 = 0.20 beats 0.30 × 0.60 = 0.18. [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#roads&m=3)
2. **"Bold probabilities beat even ones (or even ones beat bold ones)."** The loss only sees the product. Model Q's lopsided 0.25 and 0.80 multiply to 0.20, exactly like model P's 0.40 and 0.50, so both have the same loss, 0.805 nats. [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#roads&m=4)
3. **"Dividing by N only rescales the loss, so it does not matter."** It rescales the gradient by the same factor, so a sum and a mean take very different steps. With a million words the factor is a million. [Try it](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html#moves&m=6)

## Further reading

**Start here (beginner)**

- StatQuest with Josh Starmer, [Maximum Likelihood, clearly explained](https://www.youtube.com/watch?v=XepXtl9YKwc) (video).
- 3Blue1Brown, [Gradient descent, how neural networks learn](https://www.3blue1brown.com/lessons/gradient-descent) (*Neural networks*, chapter 2): why a cost function is an average over examples.

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016): [chapter 5](https://www.deeplearningbook.org/contents/ml.html), §5.5 (maximum likelihood, the log and 1/N) and §5.5.1 (conditional log-likelihood and mean squared error, eqs. 5.63–5.66); [chapter 6](https://www.deeplearningbook.org/contents/mlp.html), §6.2.1.1 (cross-entropy as negative log-likelihood, eqs. 6.12–6.13) and §6.2.2.1 (linear units for Gaussian output, eq. 6.17).
- Bishop, [*Pattern Recognition and Machine Learning*](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/) (Springer, 2006; free PDF from Microsoft Research), §1.2.3 (the negative log likelihood as "an error function") and §4.3.4 (multiclass logistic regression).
- Jurafsky and Martin, [*Speech and Language Processing*](https://web.stanford.edu/~jurafsky/slp3/7.pdf), 3rd ed. draft, chapter 7, §7.7 (training with the average cross-entropy loss).

**The paper**

- Fisher, ["On the mathematical foundations of theoretical statistics"](https://doi.org/10.1098/rsta.1922.0009), *Philosophical Transactions of the Royal Society A* 222 (1922): where maximum likelihood is named and developed.

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 8".

## Corrections

- Numbering: the video calls generalization "episode ten". It is now [Episode 13](../Episode%2013%20-%20Generalization/); gradient descent grew to three episodes, 9 to 11, and momentum became Episode 12. The [transcript](transcript/Episode%2008%20-%20Maximum%20Likelihood%20-%20transcript.txt) carries a note.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 8: What Learning Means, Part 2: Maximum Likelihood, by Hand. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/u1bSbpKfF6g

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep08,
  author = {Espinoza, Mark D.},
  title  = {Episode 8: What Learning Means, Part 2: Maximum Likelihood, by Hand},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/u1bSbpKfF6g}
}
```

</details>

---

**Previous:** [Episode 7, What Learning Means, Part 1: The Loss, by Hand](https://youtu.be/ia7aFhn_20k) · [episode page](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/)

**Next:** [Episode 9, Gradient Descent, Part 1: The Learning Rate, by Hand](https://youtu.be/9H0EDfR4wFo) · [episode page](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/). We have a loss and a gradient. Now the model takes thousands of steps, and we meet the learning rate, the one knob that decides whether it settles or blows up.

**Note:** generalization, called "episode ten" in this video, is now [Episode 13](../Episode%2013%20-%20Generalization/): gradient descent became three episodes, 9, 10 and 11, and momentum got an episode of its own, Episode 12.

[← Back to the course](../README.md)
