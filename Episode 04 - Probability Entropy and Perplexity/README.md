# Episode 4 · Probability, Entropy and Perplexity

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/WAzPH6pRwUc) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt) [![Short](https://img.shields.io/badge/watch-the%2048%20s%20Short-red?logo=youtube&logoColor=white)](https://youtu.be/0p3KPutSE9c)

<a href="https://youtu.be/WAzPH6pRwUc"><img src="thumbnail.png" width="560" alt="Watch Episode 4: Probability, Entropy and Perplexity"></a>

**Practice and review:** [Worksheet](worksheet.md) (pencil and paper, with answers) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 4 playground](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html): four scenes, *Softmax*, *Surprise and entropy*, *Perplexity* and *Draw from it*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/04/playground.html"><img src="playground.jpg" width="560" alt="The Episode 4 playground: Softmax · Surprise and entropy · Perplexity · Draw from it"></a>

**En español:** [video en español](https://youtu.be/eG2uJ_21SJU) · [página del episodio en español](../es/Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/)

**Length:** 18:33 · **Part I:** Foundations · **Math:** softmax, −Σ p ln p, e to the average surprise · **Code:** NumPy and matplotlib, runs anywhere

Two models finish "The cat sat on the…". One says mat 30%, floor 20%, sofa 15%. The other says sofa 97%. Both have a tallest bar, but one is far more sure of itself. In 1948 Claude Shannon defined the number that measures how sure, and language models are still graded with it. Episode 4 works every step by hand: the chain rule with GPT-2's real probabilities, softmax four times with every exponential written out, entropy term by term for three models, and perplexity for one token, two tokens and a whole sentence. Then the myth: a model can be 97% sure and still score a perplexity of 100.

## Before you watch

> **You will need:** [Episode 1](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/) (a probability for every next token) and [Episode 3](../Episode%2003%20-%20Matrices%20as%20Machines/) (a layer's output h = Wu + β), plus what a natural logarithm is. Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (29 chapters)</summary>

- [0:00](https://youtu.be/WAzPH6pRwUc?t=0) Intro, then: two models, which is more sure?
- [0:39](https://youtu.be/WAzPH6pRwUc?t=39) One number for uncertainty
- [1:02](https://youtu.be/WAzPH6pRwUc?t=62) Four parts
- [1:32](https://youtu.be/WAzPH6pRwUc?t=92) Probability: numbers that add to one
- [2:07](https://youtu.be/WAzPH6pRwUc?t=127) The chain rule: a sentence is a product
- [2:29](https://youtu.be/WAzPH6pRwUc?t=149) By hand: multiply two real factors
- [3:06](https://youtu.be/WAzPH6pRwUc?t=186) Why we use logs
- [3:33](https://youtu.be/WAzPH6pRwUc?t=213) Scores are not probabilities
- [3:52](https://youtu.be/WAzPH6pRwUc?t=232) Softmax: exponentiate, then divide
- [4:20](https://youtu.be/WAzPH6pRwUc?t=260) By hand: softmax of (0, 1, 2) · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#softmax&m=1)
- [5:34](https://youtu.be/WAzPH6pRwUc?t=334) The shift check: add 5 to every score · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#softmax&m=2)
- [6:10](https://youtu.be/WAzPH6pRwUc?t=370) How real code does it · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#softmax&m=6)
- [6:41](https://youtu.be/WAzPH6pRwUc?t=401) Softmax of ln p gives p back
- [7:26](https://youtu.be/WAzPH6pRwUc?t=446) Surprisal: rare means surprising
- [8:08](https://youtu.be/WAzPH6pRwUc?t=488) Nats and bits · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#entropy&m=5)
- [8:34](https://youtu.be/WAzPH6pRwUc?t=514) Entropy: average surprise · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#entropy&m=2)
- [9:05](https://youtu.be/WAzPH6pRwUc?t=545) By hand: entropy, three models · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#entropy&m=1)
- [11:08](https://youtu.be/WAzPH6pRwUc?t=668) The lumped bucket · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#entropy&m=7)
- [11:34](https://youtu.be/WAzPH6pRwUc?t=694) The weather forecast
- [12:09](https://youtu.be/WAzPH6pRwUc?t=729) Cross-entropy: model versus target
- [12:48](https://youtu.be/WAzPH6pRwUc?t=768) By hand: perplexity of one token · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#perplexity&m=1)
- [13:28](https://youtu.be/WAzPH6pRwUc?t=808) Perplexity: e to the average surprise
- [13:50](https://youtu.be/WAzPH6pRwUc?t=830) By hand: GPT-2 on "on the" · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#perplexity&m=4)
- [14:26](https://youtu.be/WAzPH6pRwUc?t=866) The whole sentence: perplexity 48 · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#perplexity&m=5)
- [15:00](https://youtu.be/WAzPH6pRwUc?t=900) Myth check: perplexity = number of choices? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#perplexity&m=7)
- [16:13](https://youtu.be/WAzPH6pRwUc?t=973) Recap
- [16:38](https://youtu.be/WAzPH6pRwUc?t=998) One question, and the answer
- [17:28](https://youtu.be/WAzPH6pRwUc?t=1048) Try this week
- [17:59](https://youtu.be/WAzPH6pRwUc?t=1079) Next: calculus for learning

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- What a probability distribution is, and how the chain rule turns a sentence into a product of next-token probabilities
- Why those products shrink so fast (≈ 1.5 × 10⁻¹⁷ for our sentence on GPT-2 small), and why we switch to logs
- Softmax by hand: exponentiate, add, divide; why adding the same number to every score changes nothing; and the stable form real code uses
- Surprisal, −ln p, in nats and bits
- Entropy as average surprise, worked for four equal outcomes, Model A (a toy four-word model made up for this episode) and a confident model
- Cross-entropy, KL divergence, and why a model can tie the target's entropy but never beat it
- Perplexity: 1/p for one token, ≈ 3.2 for two GPT-2 tokens, ≈ 48 for the whole sentence
- Why "perplexity is the number of choices" is exact only for a uniform distribution, and why confident is not correct

## Key ideas

> **In plain words.** Think of the video's weather forecast: one forecaster says 97% rain, another gives four kinds of weather a quarter each. Probability is how a forecaster splits one whole between the outcomes, and surprisal is how startled you are when one happens, bigger the longer the shot. Entropy is the startle a forecaster expects on average; perplexity turns the average startle on what actually happened into "about this many equally likely choices", so a sure forecaster can still score badly.

<!--fig new:ep04-chain-slices | The chain rule drawn to scale. After "The cat sat", the factor 0.22 keeps a slice of 0.22 of all the probability, and the factor 0.45 keeps 0.45 of that slice, 0.099 in all. The other six factors leave about 2 × 10⁻¹⁰ of it, far too thin to draw; all ten factors, "cat" and "sat" included, give the sentence 1.5 × 10⁻¹⁷. Their logs add instead.-->

- A distribution gives every outcome a number from 0 to 1, and the numbers add to 1. A language model's distribution is conditional: the next token, given the prefix.
- The chain rule: P(x₁, …, xₙ) = Π p(xₜ | x<ₜ). Every factor is below 1, so long texts get tiny probabilities; logs turn the product into a sum.
- Softmax(h)ᵢ = exp(hᵢ) / Σⱼ exp(hⱼ). Outputs are positive, sum to 1, and keep the order of the scores. Only differences between scores matter, so real code subtracts the largest score first.
- Surprisal is −ln p (nats) or −log₂ p (bits). Rare outcomes surprise more; a certain outcome surprises not at all.
- Entropy H(p) = −Σ pᵢ ln pᵢ is the average surprisal. It is 0 when one outcome is certain and largest (ln c) when c outcomes are equally likely.
- Cross-entropy H(q, p) = H(q) + D_KL(q ‖ p) ≥ H(q). Perplexity is e to the average surprisal of the tokens the model actually saw: one over the geometric mean of their probabilities.
- Perplexity says how surprised a model is by the text. It does not say whether the model is right, and it compares only across identical vocabularies.

<details class="deeper"><summary>Going deeper: the chain rule needs no independence</summary>

**The chain rule is exact.** For any distribution, P(x₁, …, xₙ) = Π p(xₜ | x<ₜ) (Goodfellow, Bengio and Courville, Eq. 3.6; Jurafsky and Martin, Eq. 3.4). Each token is conditioned on everything before it, so no independence is assumed and the product is exact, not an approximation. The first factor has an empty prefix, and with no start token the model does not score it: our sentence has 11 GPT-2 tokens ([Episode 1](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/)) but 10 scored factors, and "The" has none. Episode 14 builds its training examples the same way. The name is shared with the calculus chain rule of [Episode 5](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/), which is a different rule.

</details>

## Worked by hand

**Softmax of h = (0, 1, 2).**

Watch this part: [4:20 By hand: softmax of (0, 1, 2)](https://youtu.be/WAzPH6pRwUc?t=260) · [5:34 The shift check: add 5 to every score](https://youtu.be/WAzPH6pRwUc?t=334) · [6:10 How real code does it](https://youtu.be/WAzPH6pRwUc?t=370)

> **In plain words.** A model's last layer hands out raw scores, which can be any size and either sign. Softmax turns them into shares of one whole: raising e to each score makes every number positive and keeps the biggest score on top, and dividing by the total makes the shares add to 1.

| Step | Work | Result |
|---|---|---|
| Exponentiate | e⁰ = 1 · e¹ = 2.718 · e² = 7.389 | |
| Add | 1 + 2.718 = 3.718; 3.718 + 7.389 | **11.107** |
| Divide | 1 ÷ 11.107 · 2.718 ÷ 11.107 · 7.389 ÷ 11.107 | **0.090 · 0.245 · 0.665** |
| Shift by +5 | e⁵ = 148.4 · e⁶ = 403.4 · e⁷ = 1096.6; sum 1648.5 | same three numbers |
| Stable form, −2 | e⁻² = 0.135 · e⁻¹ = 0.368 · e⁰ = 1; sum 1.503 | same three numbers |

**What to notice:** every probability is its own exponential over the same total, so the three must add to 1 (0.090 + 0.245 + 0.665 = 1.000), and the biggest score keeps the biggest share.

<!--fig ep04:softmax | Softmax of (0, 1, 2), panel by panel: the scores 0, 1, 2; their exponentials 1, 2.718 and 7.389, which add to 11.107; and each one divided by that sum, 0.090, 0.245 and 0.665, which add to 1.-->

<details class="deeper"><summary>Going deeper: softmax in general</summary>

**Softmax in general.** With two or more finite scores h = Wu + β ([Episode 3](../Episode%2003%20-%20Matrices%20as%20Machines/)'s layer output), every output lies strictly between 0 and 1, so softmax never says "impossible" or "certain" (formula: Goodfellow, Bengio and Courville, Eq. 6.29). It is a soft arg max: the biggest score gets the biggest share, not all of it. Feed it ln p (for a p with no zeros) and you get p back exactly, because exp(ln p) = p and the p's add to 1. [Episode 5](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/) pushes the chain rule through this softmax, and [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) writes the slope for every score: the probability minus its target.

</details>

**Entropy, term by term** (probability × surprisal; Model A is a toy distribution introduced in this episode, not Episode 1's measured GPT-2 numbers, where floor is 7.6% and "mat" is 0.40%, rank 31).

Watch this part: [9:05 By hand: entropy, three models](https://youtu.be/WAzPH6pRwUc?t=545)

> **In plain words.** Surprisal is how startled you are when a word turns up, and the rarer the word, the bigger the startle. Entropy is your average startle, with each word's startle counted as often as that word happens. Each row below adds up those counted startles.

| Model | Terms | H (nats) | H (bits) |
|---|---|---|---|
| Four equal outcomes | 4 × (0.25 × 1.386 = 0.347) | **1.386** | 2 |
| Model A: mat 0.30, floor 0.20, sofa 0.15, other 0.35 | 0.361 + 0.322 + 0.285 + 0.367 | **1.335** | 1.93 |
| Model B: sofa 0.97, the rest 0.01 | 0.030 + 3 × 0.046 | **≈ 0.17** | 0.24 |

**What to notice:** Model A's probabilities are not equal (0.15 to 0.35), so its total sits a little under the four-equal 1.386; the video's words: "because the bars aren't equal". In Model B the sure word adds only 0.030, and the three rare words add 0.138 of its ≈ 0.17.

<!--fig new:ep04-entropy-terms | Left (top on a phone): the surprisal curve −ln p. A rare word sits high (Model B's 0.01 at 4.605), a likely one low (Model B's 0.97 at 0.030). Right (below): each word's term p × (−ln p), laid end to end; the bar's length is the entropy.-->

<details class="deeper"><summary>Going deeper: Shannon's entropy and its units</summary>

**Shannon's entropy and its units.** Shannon (1948) wrote H = −K Σ pᵢ log pᵢ, where the constant K "merely amounts to a choice of a unit of measure": base-2 logs give bits, natural logs give nats. H is never negative, since ln p ≤ 0 for p ≤ 1, and it vanishes only when one outcome is certain. A single term p × (−ln p) is small for a near-certain word and for a very rare one; its largest possible value is 1/e ≈ 0.368, at p = 1/e, and Model A's "other" (0.35, term 0.367) sits almost at that peak.

</details>

**Perplexity.**

Watch this part: [12:48 By hand: perplexity of one token](https://youtu.be/WAzPH6pRwUc?t=768) · [13:50 By hand: GPT-2 on "on the"](https://youtu.be/WAzPH6pRwUc?t=830) · [14:26 The whole sentence: perplexity 48](https://youtu.be/WAzPH6pRwUc?t=866)

> **In plain words.** Perplexity takes the average startle over the words that really came and turns it back into a head-count: 48 means the model was, on average, as surprised as if it were choosing among about 48 equally likely words at every step. Each row below runs that same recipe on different text.

| Text | Average surprisal | Perplexity |
|---|---|---|
| One token, "mat" under Model A | −ln 0.30 = 1.204 nats | e^1.204 = **3.33** = 1 ÷ 0.30 |
| Two tokens, GPT-2 small: "on" 0.22, "the" 0.45 | (1.51 + 0.80) ÷ 2 = 1.16 nats | ≈ **3.2** = 1 ÷ √0.099 |
| Whole sentence, GPT-2 small, 10 tokens | 3.88 nats | ≈ **48** |
| "mat" under Model B (0.01) | 4.605 nats | **100** |

The GPT-2 small probabilities were measured in the [Episode 1 notebook](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb).

**What to notice:** with a single token the average is just that token's surprisal, so its perplexity is 1 ÷ p. With two tokens, average the surprisals before taking e: e^1.16 ≈ 3.2 is 1 ÷ √0.099, one over the geometric mean of 0.22 and 0.45, not the plain average of 1 ÷ 0.22 and 1 ÷ 0.45 (3.38).

<!--fig new:ep04-perplexity-rows | Perplexity is e to the average surprisal, so it is a curve, PP = eˣ. The four rows of the table sit on it: 1.204 nats gives 3.33, 1.16 gives about 3.2, 3.88 gives about 48, 4.605 gives 100. A small rise in average surprisal multiplies the perplexity: going from 3.88 to 4.605 nats, a rise of 0.73, roughly doubles it.-->

<details class="deeper"><summary>Going deeper: cross-entropy and KL divergence</summary>

**Cross-entropy and KL divergence.** Write q for what actually happens and p for the model. The cross-entropy H(q, p) = −Σ qᵢ ln pᵢ splits into H(q) + D_KL(q ‖ p), and D_KL is never negative and zero only when p = q (Goodfellow, Bengio and Courville, §3.13; MacKay, Eq. 2.46). So a model can tie the target's entropy but not beat it. [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/) builds the training loss from this cross-entropy. Perplexity on text is e to this cross-entropy, so in expectation it cannot fall below e^H(q) (Jurafsky and Martin, Eqs. 3.14, 3.42).

</details>

## Key terms

| Term | Meaning |
|---|---|
| Probability distribution | A number from 0 to 1 for every outcome; together they sum to 1 |
| Conditional probability, p(xₜ \| x<ₜ) | The next token's distribution, given the prefix |
| Chain rule of probability | P(x₁, …, xₙ) = Π p(xₜ \| x<ₜ) |
| Score vector, h | The last layer's output, one number per vocabulary token (Episode 3's h = Wu + β) |
| Softmax | exp(hᵢ) / Σⱼ exp(hⱼ): turns any scores into a distribution |
| Stable softmax | Subtract the largest score first; same answer, no overflow |
| Surprisal | −ln p (nats) or −log₂ p (bits) |
| Entropy, H(p) | −Σ pᵢ ln pᵢ: the average surprisal of one distribution |
| Cross-entropy, H(q, p) | −Σ qᵢ ln pᵢ: surprise measured with the model's probabilities, averaged over what really happens |
| KL divergence, D_KL(q ‖ p) | H(q, p) − H(q); never negative, zero only when p = q |
| Perplexity | e to the average per-token cross-entropy of the observed text; 2^H in bits |

## Run the notebook

The [companion notebook](notebook.ipynb) works every calculation the way the video does, prints each line of the worksheet, plots the distributions, and checks every value with an `assert`. No model download; it runs in seconds.

| Part | What it shows | Matches the video |
|:--:|---|---|
| 1 | The distribution adds to 1; the chain rule with GPT-2's factors; the shrinking product (plot) | 1.00 · 0.099 · ≈ 1.5 × 10⁻¹⁷ |
| 2 | `softmax_by_hand` for (0, 1, 2), +5 and −2; naive vs stable softmax on (1000, 1001, 1002); ln p back to p | 0.090, 0.245, 0.665 |
| 3 | Surprisal in nats and bits; `entropy_by_hand` for three models; entropy vs spread (plot); the lumped bucket | 1.386 · 1.335 · 0.17 |
| 4 | One-token perplexity; cross-entropy ≥ entropy; two GPT-2 tokens and the whole sentence (plot) | 3.33 · ≈ 3.2 · ≈ 48 |
| 5 | Confident is not correct; the check question | 0.17 nats, perplexity 100 |
| 6 | Try it: your own scores and distribution, with self-checks | your numbers |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 04 - Probability Entropy and Perplexity/notebook.ipynb"
# PASS  Episode 04 - Probability Entropy and Perplexity/notebook.ipynb
```

## Try it

About 15 minutes.

1. Pick three scores of your own and softmax them by hand. Then add 10 to each and do it again. Put your answer in the notebook's `my_answer` to check it.
2. In the notebook, even out the four probabilities in `my_dist` and watch the entropy climb toward ln 4 = 1.39 nats.
3. Compute the sentence's perplexity of 48 yourself from its ten per-token probabilities (they're in the notebook's Setup cell, in the dictionary named `gpt2`).

## Check your understanding

1. Why does the probability of a whole sentence get so small, and what do we do about it?
2. Softmax (0, 1, 2) and softmax (5, 6, 7): same or different? Why?
3. What is the surprisal of an outcome with probability 1?
4. A model spreads its probability evenly over four words. What are its entropy (nats and bits) and its perplexity?
5. A second model gives "mat" 0.97 and 0.01 to each of the other three. Is its entropy higher or lower than the first model's?
6. That second model sees the word "floor" next. What is its perplexity on that token?

<details><summary>Answers</summary>

1. It is a product of many probabilities, each below 1, so it shrinks with every token (≈ 1.5 × 10⁻¹⁷ for our ten tokens on GPT-2 small). Taking logs turns the product into a sum.
2. The same: 0.090, 0.245, 0.665. Adding 5 multiplies every numerator and the denominator by e⁵, which cancels. Only differences between scores matter.
3. Zero: −ln 1 = 0. A certain outcome carries no surprise.
4. ln 4 = 1.39 nats = exactly 2 bits; perplexity 4.
5. Lower: about 0.17 nats against 1.39. Entropy depends only on the shape of the distribution, not on which word is on top.
6. 1 ÷ 0.01 = 100. Very sure, and very wrong: low entropy is not accuracy.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"Adding 5 to every score changes the probabilities."** Softmax reads only the gaps between scores. (0, 1, 2) and (5, 6, 7) both give 0.090, 0.245, 0.665. [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#softmax&m=2)
2. **"A model that is 97% sure must be doing well."** Low entropy is not accuracy. Model B has entropy of about 0.17 nats, but if the next word is "mat" (0.01), its perplexity on that token is 1 ÷ 0.01 = 100. [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#perplexity&m=2)
3. **"Perplexity is the number of choices the model is picking from."** That is exact only for equal choices (six equal outcomes give 6). For (0.5, 0.25, 0.25) it is about 2.83, not 3. [Try it](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html#perplexity&m=7)

## Further reading

**Start here (beginner)**

- StatQuest, ["Entropy (for data science) Clearly Explained"](https://www.youtube.com/watch?v=YtebGVx-Fxw) (video).
- StatQuest, ["Neural Networks Part 5: ArgMax and SoftMax"](https://www.youtube.com/watch?v=KpKog-L9veg) (video).

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016): [chapter 3](https://www.deeplearningbook.org/contents/prob.html) §3.6 and §3.13 (chain rule, information theory) and [chapter 6](https://www.deeplearningbook.org/contents/mlp.html) §6.2.2.3 (softmax and its stable form).
- Jurafsky and Martin, [*Speech and Language Processing*, 3rd edition draft](https://web.stanford.edu/~jurafsky/slp3/), chapter 3, [N-gram Language Models](https://web.stanford.edu/~jurafsky/slp3/3.pdf) (perplexity).
- MacKay, [*Information Theory, Inference, and Learning Algorithms*](http://www.inference.org.uk/itprnn/book.pdf) (2003), chapter 2.

**The papers**

- Shannon, ["A Mathematical Theory of Communication"](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *Bell System Technical Journal* 27 (1948).
- Shannon, ["Prediction and Entropy of Printed English"](https://doi.org/10.1002/j.1538-7305.1951.tb01366.x), *Bell System Technical Journal* 30 (1951).

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 4".

## Corrections

- The video calls the toy probabilities after "The cat sat on the" (mat 0.30, floor 0.20, sofa 0.15, other 0.35) "episode one's distribution". They are the toy four-word model (Model A) introduced in this episode; Episode 1 measured GPT-2's real probabilities (floor 7.6%, "mat" 0.40%), which are different. Every number in this episode is unchanged. The [transcript](transcript/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity%20-%20transcript.txt) carries notes.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 4: Probability, Entropy and Perplexity. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/WAzPH6pRwUc

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep04,
  author = {Espinoza, Mark D.},
  title  = {Episode 4: Probability, Entropy and Perplexity},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/WAzPH6pRwUc}
}
```

</details>

---

**Previous:** [Episode 3, Matrices as Machines](https://youtu.be/RwVAxe58lqE) · [episode page](../Episode%2003%20-%20Matrices%20as%20Machines/)

**Next:** [Episode 5, Calculus for Learning, Part 1: Derivatives and the Chain Rule](https://youtu.be/gYxNFd3bLk8) · [episode page](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/). Mat's surprisal was 1.204 nats; we nudge the score for mat and watch that surprisal fall.

[← Back to the course](../README.md)
