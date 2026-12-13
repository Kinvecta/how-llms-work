# Episode 13 · Generalization

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/PQ_nZeg30SM) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2013%20-%20Generalization/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2013%20-%20Generalization%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/31u9k0hCwSY)

<a href="https://youtu.be/PQ_nZeg30SM"><img src="thumbnail.png" width="560" alt="Watch Episode 13: Generalization"></a>

**Length:** 20:33 · **Part II:** How Machines Learn · **Math:** a held-out loss by hand (multiply each cost by its count, add, divide), the mean squared error of three models on three dots and on a new dot, reading a validation log, and the bottom of (z − 2)² + λz², which lands at 2 ÷ (1 + λ) · **Code:** NumPy and matplotlib, runs anywhere

Last episode ended with a promise: a low training loss, on its own, proves very little. Here is the proof. Ten training steps on one sentence that ends in "mat" take the training loss from 1.204 to 0.016. On twenty new sentences that start the same way, the loss goes the other way: from 1.335 up to 3.624, more than two and a half times where it started. The model didn't learn more about how sentences end. It learned one sentence by heart. This episode works out, by hand, what does count, in three parts: measuring on sentences the model has never seen; Episode 7's three dots, where a curve with a perfect training score still loses on a new dot; and three sets of data, when to stop training, and a charge on big knobs.

> **How this episode teaches.** This one is built for a pencil. Four times, the video asks a question, shows everything you need on screen, and pauses for a few seconds so you can predict the answer, or work it out, before it is revealed. Two longer checks, one after Part 1 and one after Part 3, ask you to pause and work a full problem. The notebook marks the same moments with **Predict first**.

**Practice and review:** [worksheet](worksheet.md) (pencil and paper, about 25 minutes) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 13 playground](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html): three scenes, *Held-out sentences*, *Three dots* and *The charge*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/13/playground.html"><img src="playground.jpg" width="560" alt="The Episode 13 playground: Held-out sentences · Three dots · The charge"></a>

## Before you watch

> **You will need:** [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/) (the loss and the three dots), [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/) (one big step on one knob) and [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) (entropy). Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (38 chapters)</summary>

- [0:00](https://youtu.be/PQ_nZeg30SM?t=0) Ten steps on one sentence: guess · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=1)
- [0:52](https://youtu.be/PQ_nZeg30SM?t=52) The loss on new sentences went up
- [1:12](https://youtu.be/PQ_nZeg30SM?t=72) Episode 13: generalization
- [1:42](https://youtu.be/PQ_nZeg30SM?t=102) The words so far
- [2:10](https://youtu.be/PQ_nZeg30SM?t=130) Part 1: training set and held-out set
- [2:41](https://youtu.be/PQ_nZeg30SM?t=161) Where the rest of the probability went · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=2)
- [3:18](https://youtu.be/PQ_nZeg30SM?t=198) Twenty held-out sentences
- [3:55](https://youtu.be/PQ_nZeg30SM?t=235) The learner, by hand
- [4:37](https://youtu.be/PQ_nZeg30SM?t=277) The memorizer, by hand
- [5:19](https://youtu.be/PQ_nZeg30SM?t=319) Why training loss fooled us
- [5:40](https://youtu.be/PQ_nZeg30SM?t=340) Check 1 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=3)
- [6:14](https://youtu.be/PQ_nZeg30SM?t=374) Check 1: the answer
- [6:42](https://youtu.be/PQ_nZeg30SM?t=402) Part 2: Episode 7's three dots, three models
- [7:12](https://youtu.be/PQ_nZeg30SM?t=432) The flat line, by hand
- [7:45](https://youtu.be/PQ_nZeg30SM?t=465) Line B and the curve
- [8:21](https://youtu.be/PQ_nZeg30SM?t=501) Your turn: the third dot
- [8:36](https://youtu.be/PQ_nZeg30SM?t=516) Training loss zero · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#dots&m=1)
- [9:11](https://youtu.be/PQ_nZeg30SM?t=551) A new dot: guess · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#dots&m=3)
- [9:32](https://youtu.be/PQ_nZeg30SM?t=572) Line B wins · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#dots&m=2)
- [10:08](https://youtu.be/PQ_nZeg30SM?t=608) Underfitting and overfitting · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#dots&m=4)
- [10:46](https://youtu.be/PQ_nZeg30SM?t=646) Was 8 lucky? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#dots&m=5)
- [11:21](https://youtu.be/PQ_nZeg30SM?t=681) The easy mistake: training loss zero
- [11:49](https://youtu.be/PQ_nZeg30SM?t=709) Part 3: three sets
- [12:20](https://youtu.be/PQ_nZeg30SM?t=740) Choosing uses it up
- [12:53](https://youtu.be/PQ_nZeg30SM?t=773) No peeking at the test set · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=6)
- [13:21](https://youtu.be/PQ_nZeg30SM?t=801) A new run: when to stop? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=4)
- [13:49](https://youtu.be/PQ_nZeg30SM?t=829) Which step would you keep? Guess
- [14:20](https://youtu.be/PQ_nZeg30SM?t=860) Keep step 3 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=5)
- [15:00](https://youtu.be/PQ_nZeg30SM?t=900) Early stopping
- [15:35](https://youtu.be/PQ_nZeg30SM?t=935) A charge on big knobs · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#charge&m=1)
- [16:15](https://youtu.be/PQ_nZeg30SM?t=975) Why small knobs help · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#charge&m=6)
- [16:52](https://youtu.be/PQ_nZeg30SM?t=1012) Check 2: true or false? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#charge&m=4)
- [17:19](https://youtu.be/PQ_nZeg30SM?t=1039) Check 2: the answers
- [17:50](https://youtu.be/PQ_nZeg30SM?t=1070) Myth check
- [18:28](https://youtu.be/PQ_nZeg30SM?t=1108) What today does not prove
- [19:07](https://youtu.be/PQ_nZeg30SM?t=1147) Recap
- [19:38](https://youtu.be/PQ_nZeg30SM?t=1178) Try this week
- [20:05](https://youtu.be/PQ_nZeg30SM?t=1205) Next: turning text into training examples

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- Why a low training loss, on its own, proves very little
- How to work out a held-out loss by hand: the same loss, on sentences the model never trained on
- Why a curve that hits every training dot can still lose on a new one, and what underfitting and overfitting mean
- What the training, validation and test sets are each for, and why choosing with a set uses it up a little
- How early stopping picks when to stop: keep the step with the lowest validation loss
- How a charge on big knobs pulls them toward zero, and why too much of it makes a model underfit
- Why a small gap between training and held-out loss doesn't prove nothing was memorized

## Key ideas

> **In plain words.** Think of a student who memorizes the answers to her homework: her homework score is perfect, and it tells you almost nothing about the exam. The held-out loss is a score on questions kept out of the homework, honest only because the model never saw them while turning its knobs. The rest of the episode is how to get an honest score, and how to make memorizing less tempting.

- A model is a function with knobs (parameter is the formal word for a knob). The loss is the mean of one penalty per example; for a word, the penalty is the surprisal, minus the log of the probability the model gave to the word that came next.
- The sentences used to turn the knobs are the **training set**. Sentences kept aside are **held out**. The **held-out loss** is the very same loss, worked out on them. No step is ever taken on them; they're only for measuring. Goodfellow, Bengio and Courville: "The ability to perform well on previously unobserved inputs is called generalization."
- The cold open's ten steps, with learning rate 5, take p(mat) from 0.30 to 0.984. Only mat's score moved, so floor, sofa and other split the leftover 0.016 in their old ratio. Floor goes from 1 chance in 5 to less than 1 in 200.
- Twenty held-out sentences in the toy language's mix: 6 end in mat, 4 in floor, 3 in sofa and 7 in something else. The model before the ten steps, **the learner**, gives exactly the language's numbers and scores 1.335, Episode 4's entropy of this mix: no model can score lower on these sentences. The model after them, **the memorizer**, scores 3.624. Six sentences got cheaper; fourteen got far more expensive, about five each.
- Episode 7's three dots, (1, 2), (2, 4) and (3, 5), with three models: the flat line (one knob), line B (two knobs) and a bending curve, a parabola (three knobs). By training loss alone the curve wins: 14/9, 1/18, 0. A bending curve with three knobs can always pass through three dots, as long as their inputs differ.
- On a new dot, (4, 8), line B misses by 4/3 and the curve by 3. Squared, 1.78 against 9: about five times line B's. As knobs were added, the training loss only went down (1.56, 0.056, 0); the new dot's loss went down, then up (18.8, 1.78, 9). The flat line underfits; the curve overfits. It fit the noise, and noise doesn't repeat on new data.
- The easy mistake: reading a training loss of zero as a perfect model. With as many knobs as examples, zero can come for free. The largest GPT-2 has 1.5 billion knobs.
- Three sets, like a student's work: the **training set** is the homework (it turns the knobs), the **validation set** is the practice exam (it makes choices: which model, which learning rate, when to stop), and the **test set** is the final exam (read once, at the very end). Settings that training itself doesn't learn are **hyperparameters**.
- Choosing with a set uses it up a little: the winner was picked partly because it got lucky, so its score flatters it. "Validation chooses. Test reports, once."
- **Early stopping**: in a new run that starts out wrong, the training loss falls every step, from 2.303 to 0.477, but the validation loss is lowest at step 3 (1.336) and then climbs. Keep step 3.
- **A charge on big knobs**: add λz² to the loss. It's often called a penalty, but it never looks at an example, only at the knob. For (z − 2)² the bottom moves to 2 ÷ (1 + λ): 2, 1.6, 1, 0.2 for λ = 0, ¼, 1, 9. λ = 9 underfits. In training, the charge shrinks the knobs a little before each usual step: **weight decay**.
- The myth: if the training loss and the held-out loss are close, nothing was memorized. Carlini and colleagues found GPT-2's training loss only roughly 10% smaller than its test loss, yet of the 1,800 generated pieces most likely to be memorized, 604 were training text, word for word. An average can hide a few texts learned by heart.

## Worked by hand

> **In plain words.** Probability is a pie that always totals 1. Ten steps on one "mat" sentence hand almost the whole pie to mat, and floor, sofa and other shrink to slivers. The one sentence it practiced looks great; most of the twenty new ones now end in a word with only a sliver.

**The cold open.** Context "The cat sat on the"; one training example, ending in mat. Ten steps of Episode 9's slider with learning rate 5:

| | Before the ten steps | After the ten steps |
|---|:--:|:--:|
| p(mat) | 0.30 | 0.984 |
| Training loss (the one "mat" sentence) | 1.204 | 0.016 |
| Held-out loss (twenty new sentences) | 1.335 | **3.624** |

3.624 is more than two and a half times 1.335.

<sub>Watch this part: [0:00 Ten steps on one sentence: guess](https://youtu.be/PQ_nZeg30SM?t=0) · [0:52 The loss on new sentences went up](https://youtu.be/PQ_nZeg30SM?t=52)</sub>

**What to notice:** read each row on its own. Training loss: 1.204 down to 0.016. Held-out loss: 1.335 up to 3.624, and 3.624 ÷ 1.335 ≈ 2.71: that ratio is the "more than two and a half times" above.

**Where the rest went.** Mat has 0.984, which leaves 1 − 0.984 = 0.016 for floor, sofa and other. Only mat's score moved, so the other three split the leftover in their old ratio. Together they had 0.70; floor had 0.20 of it, two sevenths. Two sevenths of 0.016 is about **0.0046**. Sofa gets about **0.0034**. Other had half, so it gets **0.008**. Floor went from 1 chance in 5 to less than 1 in 200.

<sub>Watch this part: [2:41 Where the rest of the probability went](https://youtu.be/PQ_nZeg30SM?t=161)</sub>

> **In plain words.** Pricing twenty sentences does not need twenty separate sums. Sentences that end the same way cost the same, so price each ending once, multiply by how many sentences have it, add the four totals and divide by twenty, like a shopping receipt with quantities.

**Twenty held-out sentences.** The toy language's mix is 0.30, 0.20, 0.15 and 0.35 (Episodes 1 and 4), so 6 sentences end in mat, 4 in floor, 3 in sofa and 7 in something else. Sentences that end the same way cost the same, so the held-out loss is

(6 × cost of mat + 4 × cost of floor + 3 × cost of sofa + 7 × cost of other) ÷ 20.

<sub>Watch this part: [3:18 Twenty held-out sentences](https://youtu.be/PQ_nZeg30SM?t=198)</sub>

**The learner, by hand.** It gives exactly the language's numbers. Mat's surprisal is Episode 7's 1.204; a calculator gives the rest.

| Word | Count | p | Surprisal | Count × surprisal |
|---|:--:|:--:|:--:|:--:|
| mat | 6 | 0.30 | 1.204 | 7.224 |
| floor | 4 | 0.20 | 1.609 | 6.436 |
| sofa | 3 | 0.15 | 1.897 | 5.691 |
| other | 7 | 0.35 | 1.050 | 7.350 |
| **total** | 20 | | | **26.701** |

26.701 ÷ 20 ≈ **1.335**.

<sub>Watch this part: [3:55 The learner, by hand](https://youtu.be/PQ_nZeg30SM?t=235)</sub>

**What to notice:** sofa has the biggest cost per sentence, 1.897, but the smallest total, 5.691. A cost counts as many times as its ending occurs.

**The memorizer, by hand.** The surprisals are rounded to two decimals and the products to one decimal, as in the video.

| Word | Count | p | Surprisal | Count × surprisal |
|---|:--:|:--:|:--:|:--:|
| mat | 6 | 0.984 | 0.016 | about 0.1 |
| floor | 4 | 0.0046 | 5.39 | about 21.6 |
| sofa | 3 | 0.0034 | 5.68 | about 17.0 |
| other | 7 | 0.008 | 4.83 | about 33.8 |
| **total** | 20 | | | **72.5** |

72.5 ÷ 20 = **3.625**. Unrounded, it's the cold open's **3.624**. Six sentences got cheaper; fourteen got far more expensive. (To three decimals the three big surprisals are 5.388, 5.675 and 4.828. The notebook explains a last-digit detail for floor if you recompute from the rounded 0.0046.)

<sub>Watch this part: [4:37 The memorizer, by hand](https://youtu.be/PQ_nZeg30SM?t=277) · [5:19 Why training loss fooled us](https://youtu.be/PQ_nZeg30SM?t=319)</sub>

**What to notice:** same four endings and same counts as the learner; only the probabilities changed. Mat's total fell from 7.224 to about 0.1, while floor (6.436 to 21.6), sofa (5.691 to 17.0) and other (7.350 to 33.8) each grew to roughly three to five times what it was.

<!--fig new:ep13-held-out-costs | Each bar is a count times a surprisal, the products of the two tables above. Learner: 7.224, 6.436, 5.691 and 7.350, total 26.701, ÷ 20 = 1.335. Memorizer: about 0.1, 21.6, 17.0 and 33.8, total 72.5, ÷ 20 = 3.625 (3.624 unrounded). Mat got cheaper; the other three got far more expensive.-->

<details class="deeper"><summary>Going deeper: counting by ending</summary>

**Counting by ending.** For N held-out sentences, the held-out loss is (1/N) × the sum of −ln p(the word that came next). Group sentences that end alike and it becomes the sum, over endings, of (count ÷ N) × (−ln p of that ending): each ending's cost, weighted by its share of the set. Call the share q, as [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) does for what actually happens, and this is the cross-entropy H(q, p); [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/) reaches the same number with a one-hot target per sentence. The grouping works here because all twenty sentences share one context, "The cat sat on the". In real text each predicted word has its own context and its own p, so the sum runs over the predicted words one at a time.

</details>

**Check 1.** A held-out set of two sentences: one ends in mat, one in floor. Learner: (1.204 + 1.609) ÷ 2 = 2.813 ÷ 2 ≈ **1.41**. Memorizer: (0.016 + 5.388) ÷ 2 = 5.404 ÷ 2 ≈ **2.70**. The learner wins, even on this tiny set.

<sub>Watch this part: [5:40 Check 1](https://youtu.be/PQ_nZeg30SM?t=340) · [6:14 Check 1: the answer](https://youtu.be/PQ_nZeg30SM?t=374)</sub>

> **In plain words.** A ruler held level has one knob, its height; a ruler you can tilt has two; a wire with one bend has three. The video lays all three over Episode 7's three dots, then puts down a fourth dot that none of them was fitted to, and sees who lands closest.

**The flat line.** Episode 7's three dots: input 1, label 2; input 2, label 4; input 3, label 5. On screen, u = input. The flat line's best height is the mean of the labels: (2 + 4 + 5) ÷ 3 = 11/3 ≈ 3.67.

| Input | Label | Error (label − 11/3) | Squared |
|:--:|:--:|:--:|:--:|
| 1 | 2 | −5/3 | 25/9 |
| 2 | 4 | 1/3 | 1/9 |
| 3 | 5 | 4/3 | 16/9 |

Sum 42/9; divide by 3: **14/9 ≈ 1.56**. It can't tilt, so it misses all three dots.

<sub>Watch this part: [6:42 Part 2: Episode 7's three dots, three models](https://youtu.be/PQ_nZeg30SM?t=402) · [7:12 The flat line, by hand](https://youtu.be/PQ_nZeg30SM?t=432)</sub>

**What to notice:** the errors have both signs, and squaring makes them all positive. The first dot's squared miss alone, 25/9, is more than half of the 42/9 total.

**Line B and the curve.** Line B, from Episode 7: ŷ = 1.5u + 2/3 (W = 1.5, β = 2/3), training loss **1/18 ≈ 0.056**. Its errors on the dots are −1/6, +1/3, −1/6. The curve: ŷ = −½u² + 3½u − 1. Those three numbers are its three knobs; the notebook shows where they come from.

| Input | −½u² | + 3½u | − 1 | Curve | Label |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | −½ | + 3½ | − 1 | **2** | 2 |
| 2 | −2 | + 7 | − 1 | **4** | 4 |
| 3 (your turn) | −4½ | + 10½ | − 1 | **5** | 5 |

Every error is zero, so the curve's training loss is **0**. By training loss alone the ranking is 14/9, 1/18, 0: the curve wins.

<sub>Watch this part: [7:45 Line B and the curve](https://youtu.be/PQ_nZeg30SM?t=465) · [8:21 Your turn: the third dot](https://youtu.be/PQ_nZeg30SM?t=501) · [8:36 Training loss zero](https://youtu.be/PQ_nZeg30SM?t=516)</sub>

**A new dot.** Input 4, label 8, never trained on.

| Model | Knobs | Prediction at 4 | Miss | Squared | Training loss |
|---|:--:|:--:|:--:|:--:|:--:|
| Flat line | 1 | 11/3 | 13/3 | 169/9 ≈ 18.8 | 14/9 ≈ 1.56 |
| Line B | 2 | 6 + 2/3 = 20/3 | 4/3 | 16/9 ≈ **1.78** | 1/18 ≈ 0.056 |
| The curve | 3 | −8 + 14 − 1 = 5 | 3 | **9** | 0 |

As knobs are added, the training loss only goes down; the new dot's loss goes down, then up. The curve's 9 is about five times line B's.

<sub>Watch this part: [9:11 A new dot: guess](https://youtu.be/PQ_nZeg30SM?t=551) · [9:32 Line B wins](https://youtu.be/PQ_nZeg30SM?t=572) · [10:08 Underfitting and overfitting](https://youtu.be/PQ_nZeg30SM?t=608)</sub>

**What to notice:** squaring makes a big miss cost far more than a small one. A miss of 3 costs 9; a miss of 4/3 costs only 16/9.

<!--fig new:ep13-dots-new-dot | Episode 7's three dots with the flat line, line B and the curve, and the new dot (4, 8). At input 4 the flat line predicts 11/3 and misses by 13/3, line B predicts 20/3 and misses by 4/3, and the curve predicts 5 and misses by 3.-->

<details class="deeper"><summary>Going deeper: a floor under the new dot</summary>

**A floor under the new dot.** [Episode 8](../Episode%2008%20-%20Maximum%20Likelihood/) pictures each label as the model's prediction plus noise of spread τ, independent from dot to dot. A new dot then arrives with noise of its own, which no knob can predict. If the noise has mean 0, even a model that knew the exact prediction behind each label (a line's prediction plus noise makes the label) would have an expected squared miss of τ² on it, and any other model's is τ² plus the square of its own gap from that prediction. So, averaged over many new dots, the squared miss cannot fall below τ², however good the knobs; any one dot can still land closer by luck. Nothing here says these three dots came from a line plus noise; the picture shows what to expect, not what happened.

</details>

**Was 8 lucky?** Label 7: line B misses by 1/3, the curve by 2. Label 9: line B by 7/3 (2⅓), the curve by 4. Line B wins either way, as long as the new dot keeps climbing like the first three: it beats the curve for any label above 35/6 ≈ 5.83, halfway between the curve's 5 and line B's 20/3.

<sub>Watch this part: [10:46 Was 8 lucky?](https://youtu.be/PQ_nZeg30SM?t=646) · [11:21 The easy mistake: training loss zero](https://youtu.be/PQ_nZeg30SM?t=681)</sub>

**Choosing uses it up.** These numbers are made up, to show the idea. Three equally good models would each score exactly 2 on all the text in the world. On a small validation set, luck nudges their scores to 1.9, 2.1 and 2.0. We keep the 1.9, but it isn't better: its score flatters it.

<sub>Watch this part: [11:49 Part 3: three sets](https://youtu.be/PQ_nZeg30SM?t=709) · [12:20 Choosing uses it up](https://youtu.be/PQ_nZeg30SM?t=740) · [12:53 No peeking at the test set](https://youtu.be/PQ_nZeg30SM?t=773)</sub>

**When to stop.** A new run of the same model: mat starts at 0.10, the others keep the language's ratio (0.257, 0.193, 0.450), so the model starts out wrong. It trains on the one "mat" sentence with learning rate η = 0.5, and the twenty sentences are now the validation set.

| Step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| p(mat) | 0.100 | 0.148 | 0.211 | **0.284** | 0.362 | 0.438 | 0.508 | 0.569 | 0.621 |
| Training loss | 2.303 | 1.908 | 1.558 | 1.260 | 1.017 | 0.826 | 0.677 | 0.564 | 0.477 |
| Validation loss | 1.489 | 1.409 | 1.357 | **1.336** | 1.344 | 1.375 | 1.424 | 1.483 | 1.546 |

Keep step 3. Its p(mat), 0.284, is close to mat's share of the validation sentences, 6 of 20 = 0.30. Every step pushed mat up, toward the one training sentence; up to step 3 that also moved the model toward the language, and after that, away. From step 4 on, the model was memorizing. Step 3's validation score was used to choose, so it flatters it a little: a fair final score needs a test set.

<sub>Watch this part: [13:21 A new run: when to stop?](https://youtu.be/PQ_nZeg30SM?t=801) · [13:49 Which step would you keep? Guess](https://youtu.be/PQ_nZeg30SM?t=829) · [14:20 Keep step 3](https://youtu.be/PQ_nZeg30SM?t=860) · [15:00 Early stopping](https://youtu.be/PQ_nZeg30SM?t=900)</sub>

**What to notice:** the three rows do not move together. Training loss falls at all eight steps and p(mat) rises at all eight, while the validation loss falls for three steps and rises for five.

<!--fig new:ep13-early-stop | The new run, steps 0 to 8. The training loss falls at every step, from 2.303 to 0.477. The validation loss is lowest at step 3, 1.336, where p(mat) is 0.284, and climbs to 1.546 by step 8.-->

> **In plain words.** A charge on big knobs is like a spring tied to each knob: it tugs the knob back toward zero, and the stiffer the spring (the bigger λ), the closer to zero the knob settles. The data pulls the other way, toward its own bottom, and the knob stops where the two pulls balance.

**A charge on big knobs.** The data alone gives one knob z the loss (z − 2)², with its bottom at 2. Add the charge λz². Episode 5 gives the slopes: 2·z − 4 for the data and 2·λ·z for the charge. With λ = 1 they add up to 4·z − 4, which is zero at z = 1: the charge pulled the bottom halfway to zero. In general the bottom lands at 2 ÷ (1 + λ):

| λ | 0 | ¼ | 1 | 9 |
|---|:--:|:--:|:--:|:--:|
| Bottom, 2 ÷ (1 + λ) | 2 | 1.6 | **1** | 0.2 (underfits) |

Why small knobs help: the curve bends because the knob in front of u² is −½. Line B is the same rule with that knob at 0. Charge that knob, and the curve bends only as far as the data pays for.

<sub>Watch this part: [15:35 A charge on big knobs](https://youtu.be/PQ_nZeg30SM?t=935) · [16:15 Why small knobs help](https://youtu.be/PQ_nZeg30SM?t=975)</sub>

**What to notice:** the bottom moves the fraction λ ÷ (1 + λ) of the way from 2 to 0: a fifth for λ = ¼, a half for λ = 1, nine tenths for λ = 9. It never reaches 0 for any finite λ.

<!--fig new:ep13-charge-bottoms | The loss (z − 2)² + λz² for λ = 0, ¼, 1 and 9, each with its bottom marked. The bottoms land at z = 2, 1.6, 1 and 0.2. The λ = 9 curve climbs off the top of the chart.-->

<details class="deeper"><summary>Going deeper: more than one knob</summary>

**More than one knob.** A real model charges many knobs at once, λ(z₁² + z₂² + …), usually leaving the biases alone. Each knob's charged slope is still [Episode 5](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/)'s 2λz, so each is pulled toward zero. That is why training with the charge is called weight decay: Goodfellow, Bengio and Courville (§7.1.1) describe it as a way "to multiplicatively shrink the weight vector by a constant factor on each step". Early stopping and the charge are both regularization in the sense of §5.2.2: changes to a learning algorithm "intended to reduce its generalization error but not its training error". The bottoms in the table belong to this one-knob toy.

</details>

**Check 2.** True or false, with a reason. (1) "A model with a training loss of zero is the best model." False: the curve had a training loss of 0 and scored 9 on the new dot, against line B's 1.78. (2) "Once you've picked a model with the validation set, its validation loss is a fair final score." False: choosing flatters the winner; the fair final score comes from the test set, read once. (3) "Too big a λ can make a model underfit." True: λ = 9 pulled the bottom from 2 down to 0.2.

<sub>Watch this part: [16:52 Check 2: true or false?](https://youtu.be/PQ_nZeg30SM?t=1012) · [17:19 Check 2: the answers](https://youtu.be/PQ_nZeg30SM?t=1039)</sub>

**Myth check.** Carlini and colleagues had GPT-2 write a lot of text, picked the 1,800 pieces most likely to be memorized, and checked them: 604 were training text, word for word. And yet its training loss was only roughly 10% smaller than its test loss.

<sub>Watch this part: [17:50 Myth check](https://youtu.be/PQ_nZeg30SM?t=1070) · [18:28 What today does not prove](https://youtu.be/PQ_nZeg30SM?t=1108)</sub>

<details class="deeper"><summary>Going deeper: what 604 of 1,800 does and doesn't say</summary>

**What 604 of 1,800 says.** Carlini and colleagues generated 600,000 samples from GPT-2, kept the 1,800 judged most likely to be memorized (the top 100 from each of 3 × 6 ways of generating and ranking), and checked them against the training text (§§6.1–6.2). So 604 of 1,800 is not a rate over all text: it counts how many of the likeliest suspects were copies. The roughly 10% gap (§2.1) is another kind of number, an average loss over the whole training and test sets. Both describe GPT-2, whose largest version has 1.5 billion knobs, and neither tells you about another model.

</details>

## Key terms

| Term | Meaning |
|---|---|
| Knob, parameter | A number the model can turn. Parameter is the formal word |
| Loss | The mean of one penalty per example (Episode 7) |
| Surprisal | The penalty for a word: −ln of the probability the model gave to the word that came next |
| Training set, training loss | The examples used to turn the knobs, and the loss on them |
| Held out, held-out loss | Examples kept aside, and the same loss worked out on them. No step is ever taken on them |
| Generalization | Doing well on data the model has never seen: "the ability to perform well on previously unobserved inputs" |
| The learner, the memorizer | The model before the ten steps (it gives exactly the language's numbers, and is our yardstick), and the model after them |
| Validation set | The practice exam: held out, and used to make choices (which model, which learning rate, when to stop) |
| Test set | The final exam: held out, and read once, at the very end |
| Hyperparameter | A setting that training itself doesn't learn: which model, the learning rate, when to stop, λ |
| Underfitting | The model can't even fit what it trains on (the flat line) |
| Overfitting | Too big a gap between the training error and the error on new data (the curve) |
| Test error, generalization error | The error on new data |
| Early stopping | Check the validation loss every so often, save a copy of the knobs at each new low, and hand back the best copy, not the last |
| Regularization | Any change to how a model learns that is meant to lower its error on new data, but not its training error |
| The charge, λz² | An extra term on a big knob. Often called a penalty, but it looks only at the knob, never at an example |
| λ (lambda) | How hard we charge. A hyperparameter, chosen with the validation set |
| Weight decay | The charge in training: it shrinks the knobs a little before each usual step |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, in the same order and with the same names (the learner, the memorizer, the flat line, line B, the curve, the charge). It prints each line of the hand tables, solves for the curve's three knobs from the three dots, plots the early-stopping run, and checks every value with an `assert`. Where the video pauses, the notebook says **Predict first**. A **Going further** section at the end works four extras the video skips: perplexity, bias and variance, more on the charge, and dropout. It runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| Cold open | Episode 9's slider, ten steps with learning rate 5 on one "mat" sentence, then twenty new sentences | 0.30 → 0.984 · 1.204 → 0.016 · 1.335 → 3.624 |
| 1 | Where the leftover went; the twenty held-out sentences; both held-out losses by hand; why the training loss fooled us | 0.0046, 0.0034, 0.008 · 26.701 ÷ 20 ≈ 1.335 · 72.5 ÷ 20 = 3.625 |
| Check 1 | A held-out set of two sentences | 1.41 · 2.70 |
| 2 | Episode 7's three dots: the flat line, line B and the curve (with its three knobs solved from the dots), the new dot, and was 8 lucky | 14/9 · 1/18 · 0 · 169/9, 16/9, 9 · 35/6 |
| 3 | Three sets, peeking, the early-stopping run (plot), and the charge on a big knob | 1.9, 2.1, 2.0 · 2.303 → 0.477 · step 3: 1.336 · 2, 1.6, 1, 0.2 |
| Check 2 | Three statements, each tested in code | false, false, true |
| Myth check | Carlini et al.'s funnel | 1,800 → 604 |
| Try it | The three "try this week" exercises as open cells that wait for your prediction. The answers sit behind a cell marked **Answers** | your numbers |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 13 - Generalization/notebook.ipynb"
# PASS  Episode 13 - Generalization/notebook.ipynb
```

## Try it

A pencil and a quarter of an hour.

1. By hand, give the new dot the label 6 instead of 8, and find which model misses it least (`my_misses`).
2. In the notebook, copy the memorizer's loop, run three steps instead of ten, and work out both losses. A copy is ready for you (`my_steps`, `my_guess`).
3. By hand, find the bottom of (z − 2)² + λz² with λ = 1/3 (`my_bottom`).

The answers are in the notebook, behind the cell marked **Answers**.

The one mistake to avoid: making any choice with the test set.

## Check your understanding

1. What is the difference between the training loss and the held-out loss? Is a step ever taken on the held-out sentences?
2. Ten steps on one "mat" sentence took the training loss from 1.204 to 0.016. What happened to the loss on the twenty new sentences, and why?
3. After the ten steps, mat has 0.984. Where did the rest of the probability go, and what happened to floor?
4. Why is the learner's 1.335 a yardstick? Could any model score lower on these twenty sentences?
5. On Episode 7's three dots, the curve has a training loss of 0. Why is that no accident, and why doesn't it make the curve the best model?
6. On the new dot (4, 8), which model misses by the least? Which model underfits, and which overfits?
7. What is each of the three sets for? Which one makes choices, and which one is read once?
8. Why does choosing with a set use it up a little? What does "the score flatters it" mean?
9. In the early-stopping run, the training loss falls every step. Which step do you keep, and why? Is its validation loss a fair final score?
10. Where is the bottom of (z − 2)² + λz²? What happens with λ = 9, and who chooses λ?
11. "If the training loss and the held-out loss are close, the model memorized nothing." What do Carlini and colleagues' numbers say?

<details><summary>Answers</summary>

1. Both are the same loss, the mean of one penalty per example. The training loss is worked out on the sentences used to turn the knobs; the held-out loss on sentences kept aside. No step is ever taken on the held-out sentences: they're only for measuring.
2. It went up, from 1.335 to 3.624, more than two and a half times where it started. The model didn't learn more about how sentences end; it learned one sentence by heart. The training loss was measured on the one sentence it trained on.
3. Only mat's score moved, so floor, sofa and other split the leftover 0.016 in their old ratio: floor about 0.0046 (two sevenths of it), sofa about 0.0034, other 0.008 (half). Floor went from 1 chance in 5 to less than 1 in 200, so every floor sentence now costs about five.
4. The learner gives exactly the language's numbers. Its 1.335 is Episode 4's entropy of this mix, and no model can score lower on these sentences. It was never trained; it is there to measure against.
5. A bending curve with three knobs can always pass through three dots, as long as their inputs differ. Zero only says the model fits the examples it saw. With as many knobs as examples, zero can come for free: the curve bent through the dots' small errors, which look like noise, and noise doesn't repeat on new data.
6. Line B: it misses by 4/3 (squared about 1.78). The curve misses by 3 (squared 9) and the flat line by 13/3 (squared about 18.8). The flat line underfits: it can't even fit what it trains on. The curve overfits: 0 on the dots it saw, 9 on the new one.
7. The training set (the homework) turns the knobs. The validation set (the practice exam) makes choices: which model, which learning rate, when to stop. The test set (the final exam) is read once, at the very end.
8. When you pick the best score, you pick partly the one that got lucky. In the made-up example, three equally good models (true score 2) score 1.9, 2.1 and 2.0; we keep the 1.9, but it isn't better. Its score looks better than the model really is. That's why a fair final score needs a test set that made no choices.
9. Step 3, where the validation loss is lowest (1.336); after that it climbs, to 1.546 at step 8, while the model memorizes the one training sentence. It is not a fair final score: step 3 was chosen because of that number, so it flatters it a little. A fair final score needs a test set.
10. At 2 ÷ (1 + λ): 2, 1.6, 1 and 0.2 for λ = 0, ¼, 1 and 9. With λ = 9 the charge drowns out the data and the model underfits. λ is a hyperparameter, chosen with the validation set.
11. A small gap does mean new text goes about as well as old, on average. But GPT-2's training loss was only roughly 10% smaller than its test loss, and of the 1,800 generated pieces most likely to be memorized, 604 were training text, word for word. An average can hide a few texts learned by heart.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"The training loss fell, so the model learned."** It fell from 1.204 to 0.016. But that loss counts only the one training sentence. The probability mat gained came out of floor, sofa and other, and 14 of the 20 held-out sentences end in one of those, so the held-out loss rose from 1.335 to 3.624. [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=1)
2. **"Choose the model by its test score: the final exam is the most official."** Every choice made with the test set uses it up a little. Validation chooses; the test set is kept sealed for the one final report. [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=6)
3. **"A bigger charge on the knobs can only help."** The charge fights overfitting, so it feels like it can only help. But at λ = 9 the bottom sits at 0.2, far from the data's 2: the data lost, and the model underfits. [Try it](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#charge&m=4)

## Further reading

**Start here (beginner)**

- Google for Developers, [Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting) (Machine Learning Crash Course).

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016): [chapter 5](https://www.deeplearningbook.org/contents/ml.html), §5.2 (capacity, overfitting and underfitting), §5.2.2 (regularization) and §5.3 (validation sets); [chapter 7](https://www.deeplearningbook.org/contents/regularization.html), §7.1.1 (weight decay) and §7.8 (early stopping).

**The papers**

- Carlini et al., ["Extracting Training Data from Large Language Models"](https://arxiv.org/abs/2012.07805), arXiv:2012.07805, §2.1 and §6.
- Belkin, Hsu, Ma and Mandal, ["Reconciling modern machine-learning practice and the classical bias–variance trade-off"](https://arxiv.org/abs/1812.11118), arXiv:1812.11118; *PNAS* (2019), doi:10.1073/pnas.1903070116.

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 13".

## Corrections

None yet.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 13: Generalization: Overfitting, Validation, Regularization. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/PQ_nZeg30SM

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep13,
  author = {Espinoza, Mark D.},
  title  = {Episode 13: Generalization: Overfitting, Validation, Regularization},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/PQ_nZeg30SM}
}
```

</details>

---

**Previous:** [Episode 12, Momentum, by Hand](https://youtu.be/NdmZ15SWEsU) · [episode page](../Episode%2012%20-%20Momentum%2C%20by%20Hand/)

**Next:** Episode 14, Turning Text into Training Examples. Our running sentence, "The cat sat on the mat because it was tired," becomes many next-word questions; more examples, and more varied ones, make memorizing much harder. Coming next; the get-ahead notebook is ready: [Episode 14 - Training Examples](../notebooks/Episode%2014%20-%20Training%20Examples.ipynb).

[← Back to the course](../README.md)
