# Episode 8 on one page: Maximum Likelihood

[Episode page](README.md) · [Video](https://youtu.be/u1bSbpKfF6g) · [Practice worksheet](worksheet.md)

## The big idea

The likelihood is the probability the model gives to the data that actually happened. Make it as big as possible and, after four small moves, you get Episode 7's losses: cross-entropy for words, squared error for numbers.

## The rule

- Likelihood: Lik(θ) = the product of p(each word | the words before it).
- Four moves: take the log (the product becomes a sum); the winner stays the same; divide by N; flip the sign. The result, −(1/N) ln Lik(θ), is the loss L(θ), the mean surprisal.
- Numbers: if y = ŷ + Gaussian noise with a fixed spread τ, then −ln p(y) = ½ ln(2πτ²) + (y − ŷ)² ÷ (2τ²): a constant plus the squared error.

## The worked example

- Two words at 0.30 and 0.60. Road 1: the product is 0.18, −ln 0.18 = 1.715, ÷ 2 = **0.857**. Road 2: the mean of the surprisals 1.204 and 0.511 is the same **0.857**.
- A second model gives 0.40 and 0.50: likelihood **0.20** (more than 0.18), loss **0.805** (less than 0.857). Higher likelihood, lower loss.
- τ = 1: the constant is ½ ln 2π ≈ **0.919**, and a miss of 1 pays 0.919 + 0.5 = **1.419**.
- Episode 7's three dots: line A **3.257**, line B **2.840**. Line B, the least-squares line, has the highest likelihood.

## The mistake to avoid

Treating a low training loss as proof the model is good. It only says the model fits what it has already seen. New text is a separate question (Episode 13).

## Key terms

- **Likelihood:** the probability of the data that actually happened, as a function of θ.
- **Maximum likelihood:** choosing the θ that makes the real data most probable.
- **Negative log likelihood:** −ln Lik(θ); divided by N, it is the loss.
- **Spread, τ:** how wide the bell curve (the Gaussian) is.

Full definitions: [glossary, Episode 8](../docs/glossary.md#episode-8).

## Where to go next

[Episode 9: Gradient Descent, Part 1](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/). Thousands of steps, and the size of each one: the learning rate.
