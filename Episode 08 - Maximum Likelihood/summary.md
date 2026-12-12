# Episode 8 on one page: Maximum Likelihood, by Hand

[Episode page](README.md) · [Video](https://youtu.be/u1bSbpKfF6g) · [Practice worksheet](worksheet.md)

## The big idea

The likelihood is the probability the model gives to the data that actually happened. Make it as big as possible and, after four small moves, you get Episode 7's losses: cross-entropy for words, squared error for numbers.

## The rules

- Likelihood: Lik(θ) = the product of p(each word | the words before it).
- Four moves: take the log (the product becomes a sum); the winner stays the same; divide by N; flip the sign. The result, −(1/N) ln Lik(θ), is the loss L(θ), the mean surprisal.
- Numbers: if y = ŷ + Gaussian noise with a fixed spread τ, then −ln p(y) = ½ ln(2πτ²) + (y − ŷ)² ÷ (2τ²): a constant plus the squared error.

## The worked example

Two words get the probabilities 0.30 and 0.60. Find the loss by both roads.

1. **Road 1, the likelihood.** The product is 0.30 × 0.60 = **0.18**. Then −ln 0.18 = **1.715**, and dividing by N = 2 gives **0.857**.
2. **Road 2, the loss.** The surprisals are 1.204 and 0.511. Their mean is **0.857**.
3. The two roads meet. The four moves (log, same winner, divide by N, flip the sign) change the number but not which θ is best.

**Numbers from the episode.** A second model gives 0.40 and 0.50: likelihood 0.20 (more than 0.18), loss 0.805 (less than 0.857). With τ = 1 the constant is ½ ln 2π ≈ 0.919, and a miss of 1 pays 0.919 + 0.5 = 1.419. Episode 7's three dots: line A 3.257, line B 2.840, so the least-squares line has the highest likelihood.

## The mistake to avoid

Treating a low training loss as proof the model is good. It only says the model fits what it has already seen. New text is a separate question (Episode 13).

## Key terms

Likelihood · maximum likelihood · negative log likelihood · spread (τ). Definitions: [glossary, Episode 8](../docs/glossary.md#episode-8).

## Where to go next

[Episode 9: Gradient Descent, Part 1: The Learning Rate, by Hand](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/). Thousands of steps, and the size of each one: the learning rate.
