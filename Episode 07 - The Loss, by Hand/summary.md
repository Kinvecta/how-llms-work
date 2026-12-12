# Episode 7 on one page: The Loss, by Hand

[Episode page](README.md) · [Video](https://youtu.be/ia7aFhn_20k) · [Practice worksheet](worksheet.md)

## The big idea

Learning means turning a model's knobs, θ, to make one number small: the loss. The loss is the mean of one penalty per example: a squared error for a number, a surprisal for a word.

## The rules

- Numbers: MSE = (1/N) Σ (yᵢ − ŷᵢ)², with the prediction ŷ = Wu + β.
- Words: cross-entropy H(q, p) = −Σ q ln p. The target q is one-hot, so only one term survives: −ln p of the observed word, its surprisal.
- The loss for words is the mean surprisal, in nats. Perplexity = e<sup>loss</sup>.

## The worked example

Two observed words: after "The cat sat on the", the model gives "mat" 0.30, and it gives the next observed word 0.60. The loss is the mean surprisal.

1. The surprisal of mat: −ln 0.30 = ln 10 − ln 3 ≈ 2.303 − 1.099 = **1.204 nats**.
2. The surprisal of the second word: −ln 0.60 ≈ **0.511 nats**.
3. The loss is the mean: (1.204 + 0.511) ÷ 2 ≈ **0.857 nats**.
4. The perplexity is e<sup>0.857</sup> ≈ **2.36**.

**Numbers from the episode.** Dots (1, 2), (2, 4), (3, 5): line A (W = 2, β = 0) has errors 0, 0, −1, so MSE = 1/3; line B (W = 1.5, β = 2/3) misses by −1/6, 1/3 and −1/6, so MSE = 1/18, six times smaller (the least-squares line).

## The mistake to avoid

Reading the loss as a count of wrong answers. A model whose top choice is the observed word, at 0.45, is right, and it still pays −ln 0.45 = 0.799 nats.

## Key terms

Loss, L(θ) · training and inference · mean squared error (MSE) · one-hot target. Definitions: [glossary, Episode 7](../docs/glossary.md#episode-7).

## Where to go next

[Episode 8: Maximum Likelihood, by Hand](../Episode%2008%20-%20Maximum%20Likelihood/). Why these two losses? Both come from one idea.
