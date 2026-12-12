# Episode 5 on one page: Derivatives and the Chain Rule

[Episode page](README.md) · [Video](https://youtu.be/gYxNFd3bLk8) · [Practice worksheet](worksheet.md)

## The big idea

A derivative is the slope of a curve at one point, like a speedometer reading: how fast the output changes right now. A model learns by feeling that slope. The calculus chain rule multiplies the slopes of linked steps to give the slope of the whole chain.

## The rules

- Small-change rule: f(z + Δ) ≈ f(z) + Δ · f′(z), for a small Δ.
- Power rule: d/dz zⁿ = n zⁿ⁻¹, so d/dz z² = 2z. Log rule: d/dz ln z = 1/z, so the slope of surprisal −ln p is −1/p.
- Quotient rule: (top ÷ bottom)′ = (top′ · bottom − top · bottom′) ÷ bottom².
- Calculus chain rule: d/dz f(g(z)) = f′(g(z)) · g′(z). Not the same thing as Episode 4's chain rule of probability.

## The worked example

- z² at z = 3: steps of 1, 0.1 and 0.01 give slopes 7, 6.1 and 6.01. The power rule gives exactly 6.
- Mat's surprisal at p = 0.30 is 1.204 nats, and its slope is −1 ÷ 0.30 = −3.33.
- Through softmax, with the other words' weight R = 0.70 held fixed: outer link −3.33, inner link p(1 − p) = 0.30 × 0.70 = 0.21.
- Multiply the links: −3.33 × 0.21 = −0.70, which is −(1 − p).
- Raise mat's score by 0.1: predicted drop 0.070, real drop 0.069. Raise it by 1.0: predicted drop 0.70, real drop only 0.584.

## The mistake to avoid

Treating a slope as a promise for a big step. It is a local guide: it predicts a small nudge almost exactly, and a big step badly, because the curve bends away from the straight line.

## Key terms

Derivative · secant slope · power rule · quotient rule · calculus chain rule · surprisal slope. Definitions: [glossary, Episode 5](../docs/glossary.md#episode-5).

## Where to go next

[Episode 6: The Gradient and the Step](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/). The slopes of many numbers become one arrow, the gradient, and we take a step downhill.
