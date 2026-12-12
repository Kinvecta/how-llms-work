# Episode 6 on one page: The Gradient and the Step

[Episode page](README.md) · [Video](https://youtu.be/5emurxC67Mw) · [Practice worksheet](worksheet.md)

## The big idea

The gradient collects the slope for every number the model can turn into one arrow, and that arrow points steepest uphill. Stepping against it lowers the function, but only if the step is small compared with the curvature.

## The rules

- Partial derivative ∂f/∂z₁: how f changes when only z₁ moves, with everything else frozen.
- Gradient ∇f: the vector of all the partial derivatives.
- Slope in a unit direction a: ∇f · a = ‖∇f‖ cos φ, largest when a points along ∇f.
- Gradient step: z ← z − η∇f.

## The worked example

The bowl f(z₁, z₂) = z₁² + 2z₂², starting at (1, 1):

- Height 1 + 2 = 3. Gradient ∇f = (2z₁, 4z₂) = (2, 4), with length √20 ≈ 4.47.
- Slopes in three directions: 2 along (1, 0), 4 along (0, 1), and 4.47 along the gradient itself, the steepest.
- η = 0.1: land at (0.8, 0.6), height 1.36. Down.
- η = 1: land at (−1, −3), height 19. Up.
- The curve behind both: f(η) = 3 − 20η + 36η². It is below 3 only for η below 0.556. The best step is 0.278, reaching about 0.222.
- For the softmax scores, the gradient is probability minus target: mat −0.70, floor +0.20, sofa +0.15, other +0.35, adding to zero.

## The mistake to avoid

Assuming a bigger step means faster learning: past the curvature limit, it means going uphill. And the gradient does not point to the bottom. From (1, 1) the steepest way down misses the bottom at (0, 0) by 18.4°, because the contours are stretched ellipses, not circles.

## Key terms

Partial derivative · gradient · directional derivative · gradient step · step size (η) · curvature. Definitions: [glossary, Episode 6](../docs/glossary.md#episode-6).

## Where to go next

[Episode 7: The Loss, by Hand](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/). Mat's surprisal is one term; training averages thousands of them into a single number, the loss.
