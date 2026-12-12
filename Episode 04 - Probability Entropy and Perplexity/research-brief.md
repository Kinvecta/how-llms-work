# Episode 4 research brief: Probability, Entropy, and Perplexity

The facts behind Episode 4, with sources. The [companion notebook](notebook.ipynb) in this folder reproduces the worked numbers, and Transformer Explainer [S72] shows next-token probabilities live in your browser.

## Learning objectives

By the end of this episode, you should be able to:

1. Write the chain rule for a sentence as a product of next-token probabilities, and say what each factor conditions on.
2. Compute a softmax from a list of scores, and explain why its outputs are positive and sum to 1.
3. Compute entropy in nats and bits, and explain it as the average surprisal of a distribution.
4. Compute perplexity as the exponential of the average per-token cross-entropy, and say when "number of choices" is only an intuition.

## Running example

> "The cat sat on the mat because it was tired."

This episode introduces a toy four-word model, **Model A**, for the next word after "The cat sat on the": mat 0.30, floor 0.20, sofa 0.15, other 0.35. These numbers are illustrative, not measured. They are not Episode 1's: there, GPT-2 small gave floor 7.6%, couch 5.4% and mat 0.40% (rank 31). Later episodes reuse Model A exactly. The Episode 3 layer outputs are not probabilities and do not appear here.

## Notation introduced in this episode

| Symbol | Meaning |
|---|---|
| p | A probability distribution over outcomes. For the model, p is p_θ(· \| x<ₜ) from Episode 1 |
| q | A second distribution: the target (data) distribution in cross-entropy |
| ln | Natural logarithm, base e. Bits use log₂ |
| h | The score vector, the input to softmax. This is the Episode 3 symbol h = Wu + β |
| softmax(h)ᵢ | exp(hᵢ) / Σⱼ exp(hⱼ) |
| s | A constant added to every score (Math Lab only) |
| c | Number of equally likely outcomes (uniform case only) |
| H(p) | Entropy: −Σᵢ pᵢ ln pᵢ, in nats |
| H(q, p) | Cross-entropy of q under the model p |
| PP | Perplexity |
| exp(x) | eˣ |

Reused: V, x<ₜ, Σ, i and j, n (sequence length). Avoided: N (Episode 7 mean loss), y and ŷ (labels), and σ (saved for the sigmoid).

## 1. Cold open: which model is more sure?

Take the four candidates of Model A, and a second model that puts 0.97 on one word. Which model is more sure of itself? Both have a tall bar. The question is how to measure the difference.

Shannon's 1951 paper, "Prediction and Entropy of Printed English," estimated how predictable English is [S2]. His 1948 paper defined the measure itself: a single number for any probability distribution, built to capture uncertainty [S30].

## 2. Probability and the chain rule

A probability distribution gives each outcome a number between 0 and 1, and the numbers sum to 1. A conditional probability is the probability of an outcome given some context [S31 §3.6]. In a language model, p(xₜ | x<ₜ) is the distribution over the next token given the prefix.

The chain rule of probability multiplies these factors [S31 Eq. 3.6; S33 Eq. 3.4]:

> P(x₁, …, xₙ) = Π (t = 1 to n) p(xₜ | x<ₜ)

The first factor has an empty prefix (Episode 14: with no start token, the model scores only the later factors). Each later factor conditions on everything before it. In the running example, the factor for "mat" after "The cat sat on the" is 0.30 (Model A; illustrative).

Note: the calculus chain rule (Episode 5) is a different rule with the same name.

## 3. Softmax, from scores to probabilities

The last layer of a language model produces a score vector h, one number per token in the vocabulary V. Scores can be negative and need not sum to anything. Softmax converts them into a distribution [S28 §6.2.2.3, Eq. 6.29]:

> softmax(h)ᵢ = exp(hᵢ) / Σⱼ exp(hⱼ)

Goodfellow calls the same vector z [S28 §6.2.2.3, Eq. 6.28]; this series calls it h. Three properties follow from the formula:

- Every output is positive, since exp is positive.
- The outputs sum to 1, since the denominator is the sum of the numerators.
- The largest score gets the largest probability. Goodfellow notes that softmax is "more closely related to the arg max function than the max function" [S28 §6.2.2.3].

Adding the same number s to every score changes nothing, because exp(s) cancels in the ratio (Math Lab, Step 3). This is why the numerically stable form subtracts the largest score [S28 §6.2.2.3, Eq. 6.33].

## 4. Entropy as average surprise

The surprisal of an outcome with probability p is −ln p. Rare outcomes have high surprisal. Goodfellow defines self-information as I(x) = −ln P(x), in nats, and notes that "learning that an unlikely event has occurred is more informative than learning that a likely event has occurred" [S31 §3.13, Eq. 3.48].

Entropy is the average surprisal under a distribution [S31 Eq. 3.49]:

> H(p) = −Σᵢ pᵢ ln pᵢ

Shannon introduced this measure in 1948 as a measure of choice and uncertainty: H = −K Σ pᵢ log pᵢ, where the constant K "merely amounts to a choice of a unit of measure" [S30]. Base 2 gives bits [S30 §1]. Shannon also writes that "only when we are certain of the outcome does H vanish" [S30]. So H is zero for a certain outcome and grows as the outcomes spread out. The minus sign makes H non-negative, since ln p ≤ 0 for p ≤ 1; the sign is printed in the paper itself: on the rendered page of the MIT CSAIL copy, Theorem 2 reads H = −K Σ pᵢ log pᵢ, and the sentence defining entropy reads H = −Σ pᵢ log pᵢ [S30]. One caution if you check this yourself: when you copy text from the web copies of the paper, the minus sign drops out, so look at the page image, not the copied text.

## 5. Cross-entropy and perplexity

Suppose outcomes come from a target distribution q, but the model says p. The cross-entropy is the average surprisal under the model [S31 Eq. 3.51]:

> H(q, p) = −Σᵢ qᵢ ln pᵢ

It splits into the target's own entropy plus a mismatch term [S31 §3.13, Eqs. 3.50–3.51]:

> H(q, p) = H(q) + D_KL(q ‖ p)

KL divergence is never negative, and it is zero only when p = q [S31 §3.13; S71 §2.6, Eq. 2.46 (Gibbs' inequality)]. So cross-entropy is at least the target's entropy, with equality only when the model matches the target.

For a test text of n tokens, the observed tokens give a per-token cross-entropy, CE = −(1/n) Σₜ ln p(xₜ | x<ₜ). Perplexity is its exponential [S33 Eqs. 3.14, 3.42]:

> PP = exp(CE)

Jurafsky & Martin write the same quantity in bits, PP = 2^H(W), with H(W) = −(1/N) log₂ P(W), where N is our n [S33 §3.7, Eq. 3.42]. The two forms agree because 2^(x / ln 2) = eˣ. We avoid N here because Episode 7 uses it for the mean loss.

Two more points from the same chapter: perplexity can be thought of as the "weighted average branching factor of a language" [S33 §3.3.1], and two models can be compared only if they use identical vocabularies [S33 Ch 3].

## Math Lab

All probabilities are the illustrative Model A values (this episode's toy distribution, not Episode 1's measurements). Logs are natural.

**Step 1, check the distribution.** p = (mat 0.30, floor 0.20, sofa 0.15, other 0.35). The sum is 1.00.

**Step 2, softmax returns it.** Set h = (ln 0.30, ln 0.20, ln 0.15, ln 0.35) ≈ (−1.20, −1.61, −1.90, −1.05). Then exp(hᵢ) = pᵢ, and the denominator is the sum of the pᵢ, which is 1. So softmax(h) = p exactly. A second example: h = (0, 1, 2) gives (0.090, 0.245, 0.665).

**Step 3, the shift check.** Adding s to every score multiplies every numerator and the denominator by exp(s). The ratio is unchanged. Adding 5 to (0, 1, 2) gives (5, 6, 7), and softmax still gives (0.090, 0.245, 0.665).

**Step 4, entropy.** Surprisals: mat 1.20 nats (1.74 bits); floor 1.61 (2.32); sofa 1.90 (2.74); other 1.05 (1.51).
H(p) = 0.30(1.204) + 0.20(1.609) + 0.15(1.897) + 0.35(1.050) = 1.335 nats = 1.93 bits.

**Step 5, perplexity of this distribution.** exp(1.335) = 3.80. That is close to 4 but not 4, because the outcomes are unequal. For c equally likely outcomes, H = ln c and exp(H) = c. For c = 4, H = 1.386 nats (2 bits) and exp(H) = 4.

**Step 6, the lumped bucket.** "Other" stands for many tokens. Splitting it into its tokens gives H_full = 1.335 + 0.35 × H(tokens within "other"), and the added term is zero or more. So 1.335 nats is a lower bound on the entropy over the full vocabulary.

**Step 7, perplexity of one observed token.** If the true next token is "mat," the cross-entropy is −ln 0.30 = 1.204 nats, and PP = exp(1.204) = 3.33 = 1/0.30. A single observed token always gives PP = 1/p.

## Misconception check: "perplexity is the number of choices"

The intuition is partly right. For one distribution, exp(H) is the number of equally likely choices that would give the same entropy. It is exact only for a uniform distribution (Step 5). Three limits:

- **Scope.** For a model evaluated on text, perplexity is exp of the average surprisal of the observed tokens, not exp(H) of the model's own predictions. Since H(q, p) ≥ H(q) [S31; S71], perplexity is at least exp of the target's entropy, and equal to it only when the model matches the target.
- **Confidence is not correctness.** Entropy depends only on the model's probabilities. If the model gives 0.97 to "sofa" and 0.01 to each other word, its entropy is 0.17 nats, which is low. If the observed token is "mat," its perplexity is 1/0.01 = 100 [derived from the definitions].
- **Comparability.** Perplexities compare only on identical vocabularies [S33].

The video's analogy is a weather forecast. One forecaster says 97% rain: peaked, low entropy, about 0.17 nats. Another gives four kinds of weather a quarter each: spread out, high entropy. On the day the unlikely weather arrives, the confident forecaster was low entropy and badly wrong. Peaked means confident; it does not mean correct.

Episode 1's taxi-map result is the same lesson at scale: near-perfect next-token accuracy alongside an implied map that does not match the streets [S6].

In one line: "Perplexity says how surprised the model is by the text it sees. It does not say whether the model is right."

## Recap and check question

**Recap.** The chain rule turns a sentence into a product of next-token probabilities. Softmax turns scores into those probabilities. Entropy is the average surprisal of one distribution. Perplexity is the exponential of the average surprisal of the observed tokens.

**Check question.** A model spreads its probability evenly over four candidate words. (a) What is its entropy, in nats and bits? (b) What is its perplexity? (c) A second model gives "mat" 0.97 and 0.01 to each of the other three. Is its entropy higher or lower than the first model's?

<details><summary>Answer</summary>

(a) ln 4 = 1.39 nats = 2 bits. (b) 4. (c) Lower: 0.17 nats against 1.39.

</details>

**After this, you can explain…**
- Why a sentence's probability is a product of next-token probabilities, and what each factor conditions on.
- How softmax turns scores into probabilities, and why adding a constant to every score changes nothing.
- Entropy as the average surprisal of a distribution, in nats and bits.
- What perplexity measures, why it is exp of cross-entropy, and when "number of choices" is only an intuition.

## Worked in the video

- Chain rule with GPT-2 small's measured factors (Episode 1 notebook): p(on | The cat sat) ≈ 0.22, p(the | The cat sat on) ≈ 0.45, product 0.099; all ten scored tokens ≈ 1.5 × 10⁻¹⁷; average surprisal 3.88 nats, perplexity ≈ 48; two tokens: (1.51 + 0.80) ÷ 2 = 1.16 nats, perplexity ≈ 3.2 = 1 ÷ √0.099.
- Softmax worked in full: e⁰ = 1, e¹ = 2.718, e² = 7.389, sum 11.107; shift +5: 148.4, 403.4, 1096.6, sum 1648.5; stable form (−2, −1, 0): 0.135, 0.368, 1, sum 1.503; all give 0.090, 0.245, 0.665.
- Entropy term by term: uniform 4 × 0.347 = 1.386 nats (2 bits); Model A 0.361 + 0.322 + 0.285 + 0.367 = 1.335 nats (1.93 bits); Model B 0.030 + 3 × 0.046 ≈ 0.17 nats.
- GPT-2 small's entropy over all 50,257 tokens after "The cat sat on the": about 5.4 nats (Episode 1 notebook), far wider than the four-bar picture.

## Sources

Source IDs are course-wide: each ID means the same source in every episode. The [source registry](../docs/sources.md) has the full entry and a stable link for every ID.

| ID | Citation and link | Used for |
|---|---|---|
| S2 | Shannon, "Prediction and Entropy of Printed English," *Bell System Technical Journal* 30(1), 50–64 (1951). https://doi.org/10.1002/j.1538-7305.1951.tb01366.x | Cold open. Also used in Episode 1 |
| S6 | Vafa et al., "Evaluating the World Model Implicit in a Generative Model," NeurIPS 2024, arXiv:2406.03689. https://arxiv.org/abs/2406.03689 | Taxi-map limit. Also used in Episode 1 |
| S10 | Jurafsky and Martin, *Speech and Language Processing*, 3rd edition draft (chapters online). https://web.stanford.edu/~jurafsky/slp3/ | Chapter numbers. A draft edition (Aug 19, 2026): chapter numbers can change between drafts |
| S72 | Polo Club, Transformer Explainer (interactive tool). https://poloclub.github.io/transformer-explainer/ | Live next-token probabilities. An interactive tool, not a paper |
| S30 | Shannon, "A Mathematical Theory of Communication," *Bell System Technical Journal* 27 (1948), 379–423 and 623–656. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x | Entropy as choice and uncertainty; K as a unit; bits; H vanishes when certain. Read in two free web copies (Glasgow, MIT CSAIL). Their copied text drops the minus sign in H = −K Σ pᵢ log pᵢ; the sign is printed on the page image of the MIT CSAIL copy (printed p. 11, Theorem 2 and the entropy definition). Page numbers are from a reprint |
| S31 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 3, §3.6 (Eq 3.6) and §3.13 (Eqs 3.48–3.51). https://www.deeplearningbook.org/contents/prob.html | Chain rule; self-information; entropy; cross-entropy; KL divergence and the identity H(P,Q) = H(P) + D_KL(P‖Q) (stated just before Eq 3.51); KL is non-negative and zero only when P = Q; nats |
| S28 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 6, §6.2.2.3 (Eqs 6.28, 6.29, 6.33). https://www.deeplearningbook.org/contents/mlp.html | Softmax; argmax; stable form. §6.2.2.3 read in full |
| S33 | Jurafsky and Martin, *Speech and Language Processing*, 3rd ed. draft, ch. 3, §§3.3, 3.3.1, 3.7 (Eqs 3.4, 3.14, 3.42). https://web.stanford.edu/~jurafsky/slp3/3.pdf | Perplexity; base-2 form; branching factor; vocabulary caveat. A draft edition: section numbers were taken from the PDF text and can change between drafts |
| S71 | MacKay, *Information Theory, Inference, and Learning Algorithms* (Cambridge University Press, 2003), §2.6 (Eqs 2.45–2.46). https://www.inference.org.uk/itprnn/book.pdf | Gibbs' inequality: D_KL(P‖Q) ≥ 0, with equality only if P = Q. A second source for the statement in S31 |


