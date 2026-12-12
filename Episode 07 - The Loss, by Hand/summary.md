# Episode 7 on one page: The Loss, by Hand

[Episode page](README.md) · [Video](https://youtu.be/ia7aFhn_20k) · [Practice worksheet](worksheet.md)

## The big idea

Learning means turning a model's knobs, θ, to make one number small: the loss. The loss is the mean of one penalty per example: a squared error for a number, a surprisal for a word.

## The rule

- Numbers: MSE = (1/N) Σ (yᵢ − ŷᵢ)², with the prediction ŷ = Wu + β.
- Words: cross-entropy H(q, p) = −Σ q ln p. The target q is one-hot, so only one term survives: −ln p of the observed word, its surprisal.
- The loss for words is the mean surprisal, in nats. Perplexity = e^loss.

## The worked example

Dots (1, 2), (2, 4), (3, 5), so N = 3.

- Line A (W = 2, β = 0) predicts 2, 4, 6. Errors 0, 0, −1; squares 0, 0, 1; **MSE = 1/3**.
- Line B (W = 1.5, β = 2/3) misses every dot, by −1/6, 1/3 and −1/6. Squares 1/36, 4/36, 1/36; **MSE = 1/18**, six times smaller. It is the least-squares fit.
- After "The cat sat on the", mat gets 0.30: −ln 0.30 = ln 10 − ln 3 ≈ 2.303 − 1.099 = **1.204 nats**.
- A second word at 0.60 costs 0.511. The loss is (1.204 + 0.511) ÷ 2 ≈ **0.857 nats**, and the perplexity is e^0.857 ≈ **2.36**.

## The mistake to avoid

Reading the loss as a count of wrong answers. A model whose top choice is the observed word, at 0.45, is right, and it still pays −ln 0.45 = 0.799 nats.

## Key terms

- **Loss, L(θ):** one number, the mean of N penalties, that training pushes down.
- **Training and inference:** training changes θ; inference runs the model with θ held fixed.
- **Mean squared error (MSE):** the loss for numbers.
- **One-hot target:** 1 for the observed word, 0 for every other word.

Full definitions: [glossary, Episode 7](../docs/glossary.md#episode-7).

## Where to go next

[Episode 8: Maximum Likelihood](../Episode%2008%20-%20Maximum%20Likelihood/). Why these two losses? Both come from one idea.
