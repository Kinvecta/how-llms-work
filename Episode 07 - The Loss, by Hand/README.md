# Episode 7 · The Loss, by Hand

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/ia7aFhn_20k) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2007%20-%20The%20Loss%2C%20by%20Hand%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/qzDae9gvggc)

<a href="https://youtu.be/ia7aFhn_20k"><img src="thumbnail.png" width="560" alt="Watch Episode 7: The Loss, by Hand"></a>

**Length:** 11:21 · **Part II:** How Machines Learn · **Math:** ŷ = Wu + β, L(θ) = (1/N) Σ (yᵢ − ŷᵢ)², H(q, p) = −Σ q ln p and perplexity = e^L · **Code:** NumPy and matplotlib, runs anywhere

Three dots on a grid. Two straight lines through them. One line misses a single dot by one; the other misses all three, but only a little. Which line is better? You probably have a gut feeling. A computer needs a number, and not just "better": how much better. Episode 6 learned to step downhill; this episode, part 1 of What Learning Means, names the height we step down on: the loss. Every step is worked by hand: the mean squared error of two lines (1/3 and 1/18, six times smaller), a third line for good measure, cross-entropy for a word that collapses to one term, ln 0.30 from ln 3 and ln 10, and a two-word loss of 0.857 nats. Then the myth: a model that is right can still pay.

**Practice and review:** [worksheet](worksheet.md) (pencil and paper, about 20 minutes) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 7 playground](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html): three scenes, *Lines and squares*, *The loss landscape* and *The loss for words*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/07/playground.html"><img src="playground.jpg" width="560" alt="The Episode 7 playground: Lines and squares · The loss landscape · The loss for words"></a>

## Before you watch

> **You will need:** [Episode 3](../Episode%2003%20-%20Matrices%20as%20Machines/) (the linear layer ŷ = Wu + β), [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) (surprisal and perplexity) and [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) (stepping downhill). Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (24 chapters)</summary>

- [0:00](https://youtu.be/ia7aFhn_20k?t=0) Intro, then: two lines, which is better?
- [0:35](https://youtu.be/ia7aFhn_20k?t=35) The height of what? The loss
- [1:01](https://youtu.be/ia7aFhn_20k?t=61) Three parts
- [1:28](https://youtu.be/ia7aFhn_20k?t=88) A model is a function with knobs
- [1:48](https://youtu.be/ia7aFhn_20k?t=108) Training vs inference
- [2:11](https://youtu.be/ia7aFhn_20k?t=131) Three examples
- [2:37](https://youtu.be/ia7aFhn_20k?t=157) Line A by hand: predictions and errors · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=2)
- [3:06](https://youtu.be/ia7aFhn_20k?t=186) Square, add, divide: MSE = 1/3 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=6)
- [3:34](https://youtu.be/ia7aFhn_20k?t=214) Line B by hand · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=4)
- [4:07](https://youtu.be/ia7aFhn_20k?t=247) Line B’s loss: 1/18 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#landscape&m=3)
- [4:31](https://youtu.be/ia7aFhn_20k?t=271) A little off everywhere wins (least squares, line C) · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=3)
- [5:09](https://youtu.be/ia7aFhn_20k?t=309) Darts: a picture for squared error · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=7)
- [5:30](https://youtu.be/ia7aFhn_20k?t=330) The loss for words
- [5:55](https://youtu.be/ia7aFhn_20k?t=355) Cross-entropy: only one term survives
- [6:27](https://youtu.be/ia7aFhn_20k?t=387) −ln 0.30 by hand = 1.204 nats · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=1)
- [7:00](https://youtu.be/ia7aFhn_20k?t=420) One term vs the loss: 0.857 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=2)
- [7:37](https://youtu.be/ia7aFhn_20k?t=457) Loss and perplexity · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=3)
- [7:54](https://youtu.be/ia7aFhn_20k?t=474) A bet: the penalty for words · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=6)
- [8:27](https://youtu.be/ia7aFhn_20k?t=507) Myth: the loss counts wrong answers · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=5)
- [8:58](https://youtu.be/ia7aFhn_20k?t=538) Recap
- [9:29](https://youtu.be/ia7aFhn_20k?t=569) Your turn · [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=4)
- [9:51](https://youtu.be/ia7aFhn_20k?t=591) The answer
- [10:25](https://youtu.be/ia7aFhn_20k?t=625) Try this week
- [10:53](https://youtu.be/ia7aFhn_20k?t=653) Next: why these two losses?

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- What learning changes: the knobs θ (here W and β; millions in a language model), and the difference between training and inference
- How to compute mean squared error by hand: predict, take the error, square, add, divide by N
- Why the line that misses every dot (1/18) beats the line that is perfect twice and wrong once (1/3), and why it is the least-squares fit
- Why cross-entropy against a one-hot target keeps only one term: the surprisal of the observed word
- How to work −ln 0.30 = 1.204 nats by hand, and why one term is not the loss: the loss is the mean, 0.857 nats
- Why the loss and perplexity are the same measurement in two units: e^0.857 ≈ 2.36
- Why "the loss counts wrong answers" is a myth

## Key ideas

> **In plain words.** Think of a round of darts where each throw pays the square of its miss from the bullseye, and the loss is the average payment. Training is practice, turning the model's knobs until that average is as small as it will go. A word is paid for differently: the payment is how surprised the model was by the word that really came.

- A model is a function with knobs. Learning means turning the knobs θ to make one number small: the loss. Training changes θ; inference runs the model with θ held fixed.
- The loss is a mean over N terms. For a number, each term is a squared error: L(θ) = (1/N) Σ (yᵢ − ŷᵢ)².
- Squaring stops a miss above and a miss below from cancelling, and makes a big miss expensive.
- For a word, the target q is one-hot (1 for the observed word, 0 for the rest), so the cross-entropy H(q, p) = −Σ q ln p is just −ln p of the observed word: its surprisal.
- The loss for words is the mean surprisal, L(θ) = (1/N) Σ −ln p_θ(observed token). Perplexity is e^L: push one down and the other follows.
- The loss is a penalty that training pushes down. It is not a count of mistakes: a right answer at 0.45 still pays 0.799 nats.

## Worked by hand

**The data and the model.** Three examples (u, y): (1, 2), (2, 4), (3, 5), so N = 3. The model: ŷ = Wu + β, two knobs.

<sub>Watch this part: [1:28 A model is a function with knobs](https://youtu.be/ia7aFhn_20k?t=88) · [2:11 Three examples](https://youtu.be/ia7aFhn_20k?t=131)</sub>

> **In plain words.** Picture a ruler laid across three dots, with two dials: one sets how steeply the ruler tilts (W), the other how high it sits (β). Each dot is one example: an input u and the right answer y.

**Line A: W = 2, β = 0.**

<sub>Watch this part: [2:37 Line A by hand: predictions and errors](https://youtu.be/ia7aFhn_20k?t=157) · [3:06 Square, add, divide: MSE = 1/3](https://youtu.be/ia7aFhn_20k?t=186)</sub>

> **In plain words.** Treat each dot as a bullseye and the line's prediction as a dart. The miss is the gap between them, and each dart pays that gap squared. Add the three payments and divide by N = 3.

| u | Label y | Prediction ŷ | Error y − ŷ | Square |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 2 | 2 × 1 = 2 | 0 | 0 |
| 2 | 4 | 2 × 2 = 4 | 0 | 0 |
| 3 | 5 | 2 × 3 = 6 | 5 − 6 = −1 | (−1)² = 1 |
| | | | Sum | 1 |
| | | | ÷ N = 3 | **MSE = 1/3 ≈ 0.333** |

**What to notice:** two of the three errors are exactly 0, so the column of squares reads 0, 0, 1 and only the third dot adds to the sum.

**Line B: W = 1.5, β = 2/3** (the least-squares fit).

<sub>Watch this part: [3:34 Line B by hand](https://youtu.be/ia7aFhn_20k?t=214) · [4:07 Line B’s loss: 1/18](https://youtu.be/ia7aFhn_20k?t=247)</sub>

> **In plain words.** Now tilt and lift the ruler into line B and read off three new gaps. This time none of them is zero, so every dart pays a little.

| u | Label y | Prediction ŷ | Error y − ŷ | Square |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 2 | 1.5 + 2/3 = 13/6 | −1/6 | 1/36 |
| 2 | 4 | 3 + 2/3 = 11/3 | +1/3 | 1/9 = 4/36 |
| 3 | 5 | 4.5 + 2/3 = 31/6 | −1/6 | 1/36 |
| | | | Sum | 6/36 = 1/6 |
| | | | ÷ N = 3 | **MSE = 1/18 ≈ 0.056** |

**What to notice:** none of the three errors is 0, and the signs differ: the dot at u = 2 sits above the line (+1/3) and the other two sit below it (−1/6 each). The three squares share the denominator 36, so they add as 1/36 + 4/36 + 1/36 = 6/36.

<!--fig new:ep07-squares | Lines A and B on the three dots, each miss drawn as a real square on the same scale. Line A's one miss of 1 is a square of area 1. Line B's three misses are squares of area 1/36, 4/36 and 1/36, together 1/6. Divide each total by N = 3: 1/3 against 1/18.-->

Line B misses every dot, and its loss is six times smaller than line A's. No other W and β does better. One more: **line C**, W = 1.5, β = 1/2, predicts 2, 3.5 and 5; the errors are 0, 1/2 and 0, and the MSE is **1/12 ≈ 0.083**, still worse than line B.

<sub>Watch this part: [4:31 A little off everywhere wins (least squares, line C)](https://youtu.be/ia7aFhn_20k?t=271)</sub>

<details class="deeper"><summary>Going deeper: squares or absolute values?</summary>

**Squares or absolute values?** Taking the absolute value of each miss would also stop a miss above and a miss below from cancelling. Squaring does more: a big miss counts more than in proportion, so a miss of 1 costs 36 times a miss of 1/6, not 6 times. On these dots line A's mean absolute miss is 1/3 and line B's 2/9, only 1.5 times worse; squared, it is 1/3 against 1/18, six times worse. With absolute values, line C wins (mean absolute miss 1/6, against 2/9 for line B), so the choice of loss decides which line is best. Goodfellow, Bengio and Courville write the training-set mean squared error as Eq. 5.66 (§5.5.1). [Episode 8](../Episode%2008%20-%20Maximum%20Likelihood/) takes up where the square comes from.

</details>

**The loss for words** (after "The cat sat on the"; the probabilities are the toy four-word Model A from Episode 4, and are illustrative; the observed word is mat).

<sub>Watch this part: [5:55 Cross-entropy: only one term survives](https://youtu.be/ia7aFhn_20k?t=355) · [6:27 −ln 0.30 by hand = 1.204 nats](https://youtu.be/ia7aFhn_20k?t=387) · [7:00 One term vs the loss: 0.857](https://youtu.be/ia7aFhn_20k?t=420) · [7:37 Loss and perplexity](https://youtu.be/ia7aFhn_20k?t=457)</sub>

> **In plain words.** A word has no distance to square: the model hands out probabilities, and the data reveal one word. Only the probability on that word counts, and the payment is its surprisal, −ln p. Average the payments over the words and you have the loss.

| Step | Work | Result |
|---|---|---|
| Four terms | −(1 · ln 0.30 + 0 · ln 0.20 + 0 · ln 0.15 + 0 · ln 0.35) | −ln 0.30 |
| By hand | ln 0.3 = ln 3 − ln 10 ≈ 1.099 − 2.303 = −1.204 | **1.204 nats** |
| Second word, p = 0.60 | −(ln 6 − ln 10) = −(1.792 − 2.303) | **0.511 nats** |
| The loss, N = 2 | (1.204 + 0.511) / 2 = 1.715 / 2 | **0.857 nats** |
| Perplexity | e^0.857 | **≈ 2.36** |

**What to notice:** only −ln 0.30 is left of the four terms.

<!--fig new:ep07-one-term | The target is 1 for mat and 0 for the rest. Target times −ln p gives the four terms 1.204, 0, 0 and 0, which add to −ln 0.30 = 1.204.-->

<details class="deeper"><summary>Going deeper: targets that are not one-hot</summary>

**Targets that are not one-hot.** The cross-entropy H(q, p) = −Σ q ln p is defined for any target distribution q (Goodfellow, Bengio and Courville, §3.13, Eq. 3.51; see [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/)). A one-hot q is the special case that leaves one term. If q gave mat 0.5 and floor 0.5, Model A would pay 0.5 × (−ln 0.30) + 0.5 × (−ln 0.20) ≈ 1.407 nats. The formula needs p > 0 wherever q > 0, since −ln 0 is infinite. In exact arithmetic softmax never outputs 0, so the loss stays finite; code works with log-softmax so it stays finite in floating point too.

</details>

One term is not the loss. The loss, 0.857, sits between the two surprisals, 1.204 and 0.511, because it is their mean, and perplexity is e raised to that one number.

<!--fig new:ep07-mean-loss | The loss is the mean of the terms. Mat's surprisal is 1.204 and the next word's is 0.511; their mean, 0.857 nats, sits half way between the tops of the two bars. Perplexity is e raised to it, about 2.36.-->

<details class="deeper"><summary>Going deeper: what the mean runs over</summary>

**What the mean runs over.** Each term is one predicted token, conditioned on the tokens before it: L(θ) = (1/N) Σₜ −ln p_θ(xₜ | x<ₜ), where N counts the tokens in the batch (Jurafsky and Martin, §7.7, Eqs. 7.54–7.55). Perplexity (§7.7.1, Eq. 7.57) is the exponential of that mean (Eq. 7.58), so the base of the exponential must match the base of the log. With natural logs the loss is in nats and perplexity is e^L; with logs base 2 the loss is in bits and perplexity is 2^L, the same value. [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) introduced nats, bits and perplexity.

</details>

**The bet, the myth and the check question.**

<sub>Watch this part: [7:54 A bet: the penalty for words](https://youtu.be/ia7aFhn_20k?t=474) · [8:27 Myth: the loss counts wrong answers](https://youtu.be/ia7aFhn_20k?t=507) · [9:29 Your turn](https://youtu.be/ia7aFhn_20k?t=569) · [9:51 The answer](https://youtu.be/ia7aFhn_20k?t=591)</sub>

> **In plain words.** Picture the probabilities as one stack of chips spread over the four words. The true word is revealed, and you pay −ln of the share that was on it. The bill is a payment, not a tally of right and wrong answers.

| Step | Work | Result |
|---|---|---|
| Bet: share on the true word | 0.9 · 0.5 · 0.1 · 0.01, you pay −ln(share) | **0.105 · 0.693 · 2.303 · 4.605** |
| Myth: right at 0.45 | −ln 0.45 | **0.799 nats** |
| Check: two terms | −ln 0.25 · −ln 0.50 | **1.386 · 0.693** |
| Check: the loss | (1.386 + 0.693) / 2 | **1.040 nats** |
| Check: first rises to 0.40 | −ln 0.40 = 0.916; (0.916 + 0.693) / 2 | **0.805 nats**, down |

**What to notice:** in the bet row, a share ten times smaller costs a fixed extra amount: from 0.1 to 0.01 the bill goes from 2.303 to 4.605, which is about ln 10 ≈ 2.30 more.

<!--fig new:ep07-bet-bills | What the bet pays, to scale: 0.105, 0.693, 2.303 and 4.605 nats for shares 0.9, 0.5, 0.1 and 0.01 on the true word. The last bar is the myth's case: the true word is the top choice at 0.45, and it still pays 0.799.-->

## Key terms

| Term | Meaning |
|---|---|
| Parameters, θ | The model's knobs: W and β here, millions in a language model |
| Training | Changing θ to make the loss small |
| Inference | Running the model with θ held fixed |
| Label, y | The right answer for one example |
| Prediction, ŷ | What the model outputs: ŷ = Wu + β |
| Loss, L(θ) | One number, the mean of N per-term penalties, that training pushes down |
| Mean squared error (MSE) | The loss for numbers: (1/N) Σ (yᵢ − ŷᵢ)² |
| Least-squares fit | The W and β with the smallest MSE: line B here |
| One-hot target, q | 1 for the observed word, 0 for every other word |
| Cross-entropy, H(q, p) | −Σ q ln p; with a one-hot q, the surprisal of the observed word |
| Surprisal | −ln p of the word that actually came next, in nats (Episode 4) |
| Perplexity | e raised to the loss: the same measurement in another unit |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, prints each line of the worksheet with exact fractions, plots the lines, the gaps and their squares, and checks every value with an `assert`. It runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| 1 | The knobs ŷ = Wu + β and the three data points | (1, 2), (2, 4), (3, 5) · N = 3 |
| 2 | `mse_by_hand` for lines A, B and C; line B checked with `np.polyfit` and a grid of 150,801 knob settings; the three lines with their gaps and squares (plot) | 1/3 ≈ 0.333 · 1/18 ≈ 0.056 · 1/12 ≈ 0.083 |
| 3 | Cross-entropy written as four terms; ln 0.30 = ln 3 − ln 10; the second word; the mean; perplexity, checked as 1/√0.18; the probabilities and the two penalty bars (plot) | 1.204 · 0.511 · 0.857 · 2.36 |
| 4 | The bet payouts on the curve −ln p (plot); the myth; the check question | 0.105 · 0.693 · 2.303 · 4.605 · 0.799 · 1.040 → 0.805 |
| 5 | Try it: your own W and β, your own probability on mat, and three words of your choice, each with a self-check | your numbers |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 07 - The Loss, by Hand/notebook.ipynb"
# PASS  Episode 07 - The Loss, by Hand/notebook.ipynb
```

## Try it

About 15 minutes.

1. Pick your own W and β for the three dots and compute the mean squared error by hand. Can you beat 1/18? Put your knobs and your answer in the notebook's `my_W`, `my_beta` and `my_mse` to check.
2. In the notebook, change the probability on mat (`my_p_mat`) and watch its surprisal change.
3. Compute the loss for three words you choose, then e to that loss, and check it against perplexity (`my_probs`, `my_loss`, `my_perplexity`).

The one mistake to avoid: reading the loss as an error count. A model that's right at 0.45 still pays.

## Check your understanding

1. What does training change, and what does inference do with it?
2. Line A (W = 2, β = 0) predicts 2, 4 and 6 for the labels 2, 4 and 5. What is its mean squared error, step by step?
3. Line B misses every dot and line A hits two exactly. Why does line B have the smaller loss, and can any other W and β beat it?
4. The model gives mat 0.30, floor 0.20, sofa 0.15 and other 0.35, and the observed word is mat. Why does only one term of the cross-entropy survive, and what is it?
5. A batch has two terms. The model gives the observed word probability 0.25 the first time and 0.50 the second. What is each term's surprisal, what is the loss, and does raising the first probability to 0.40 lower it?
6. True or false: the loss counts wrong answers.

<details><summary>Answers</summary>

1. Training changes the parameters θ (the knobs, here W and β) to make the loss small. Inference runs the model with θ held fixed.
2. Errors 0, 0, −1; squares 0, 0, 1; sum 1; divide by N = 3: MSE = 1/3 ≈ 0.333.
3. Squaring makes the big miss expensive. Line A's one miss of 1 costs 1; line B's misses of 1/6, 1/3 and 1/6 cost 1/36 + 4/36 + 1/36 = 1/6 in total, so its MSE is 1/18 ≈ 0.056, six times smaller. No: line B is the least-squares fit, so no other W and β gives a smaller MSE for these three points.
4. The target q is one-hot: 1 for mat, 0 for the rest, so every other term is multiplied by zero. What is left is −ln 0.30 = −(ln 3 − ln 10) ≈ −(1.099 − 2.303) = 1.204 nats, mat's surprisal.
5. 1.386 and 0.693 nats; the loss is their mean, 1.040 nats. Yes: −ln 0.40 = 0.916, so the loss becomes (0.916 + 0.693) / 2 = 0.805 nats.
6. False. A perfect fit has zero squared error, and all probability on the observed word gives zero cross-entropy, but a model whose top choice at 0.45 is the observed word still pays −ln 0.45 = 0.799 nats. The loss is a penalty that training pushes down, not a count of mistakes.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"Line A is better: it hits two dots exactly."** Two perfect hits sound better than three misses. But one miss of 1 squares to 1, which is more than all three of line B's small misses together. Line A's loss is 1/3; line B's is 1/18. [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=3)
2. **"Add up the misses and you have the loss."** Line B's raw misses, −1/6 + 1/3 − 1/6, add to exactly 0: misses above and below cancel. That is why each miss is squared first. The 1/6 you get after squaring is still to be divided by N = 3. [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=6)
3. **"A bigger probability on the right word raises the loss."** A bigger number feels like a bigger loss. But the cost is −ln p, which falls as p rises: moving the first term from 0.25 to 0.40 takes the loss from 1.040 down to 0.805. [Try it](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=4)

## Further reading

**Start here (beginner)**

- 3Blue1Brown, [Gradient descent, how neural networks learn](https://www.3blue1brown.com/lessons/gradient-descent) (*Neural networks*, chapter 2): the cost of one example, then the average over the training examples.
- Google for Developers, [Linear regression: Loss](https://developers.google.com/machine-learning/crash-course/linear-regression/loss) (Machine Learning Crash Course): mean squared error in a few screens.

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016): [chapter 5](https://www.deeplearningbook.org/contents/ml.html), §5.5.1 (mean squared error, eq. 5.66) and [chapter 3](https://www.deeplearningbook.org/contents/prob.html), §3.13 (cross-entropy).
- Jurafsky and Martin, [*Speech and Language Processing*](https://web.stanford.edu/~jurafsky/slp3/7.pdf), 3rd ed. draft, chapter 7: §7.6 (decoding) and §7.7 (training with the average cross-entropy loss, and perplexity in §7.7.1).

**The paper**

- Bengio, Ducharme, Vincent and Jauvin, ["A Neural Probabilistic Language Model"](https://www.jmlr.org/papers/v3/bengio03a.html), *Journal of Machine Learning Research* 3 (2003): an early neural language model trained on next-word probabilities.

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 7".

## Corrections

- The video says the toy probabilities after "The cat sat on the" (mat 0.30, floor 0.20, sofa 0.15, other 0.35) come from "episode one". They are the toy four-word model (Model A) introduced in Episode 4; Episode 1 measured GPT-2's real probabilities, which are different. Every number in this episode is unchanged. The [transcript](transcript/Episode%2007%20-%20The%20Loss%2C%20by%20Hand%20-%20transcript.txt) carries a note.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 7: What Learning Means, Part 1: The Loss, by Hand. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/ia7aFhn_20k

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep07,
  author = {Espinoza, Mark D.},
  title  = {Episode 7: What Learning Means, Part 1: The Loss, by Hand},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/ia7aFhn_20k}
}
```

</details>

---

**Previous:** [Episode 6, Calculus for Learning, Part 2: The Gradient and the Step](https://youtu.be/5emurxC67Mw) · [episode page](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/)

**Next:** [Episode 8, What Learning Means, Part 2: Maximum Likelihood, by Hand](https://youtu.be/u1bSbpKfF6g) · [episode page](../Episode%2008%20-%20Maximum%20Likelihood/). Why these two losses, and not some other? Multiply 0.30 by 0.60, take a log, and something surprising falls out.

[← Back to the course](../README.md)
