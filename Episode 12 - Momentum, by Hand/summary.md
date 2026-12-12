# Episode 12 on one page: Momentum, by Hand

[Episode page](README.md) · [Video](https://youtu.be/NdmZ15SWEsU) · [Practice worksheet](worksheet.md)

## The big idea

Plain gradient descent is a walker: stop, feel the slope, step, forget. Momentum makes it a ball that keeps a share γ of its last step, so it speeds up under a steady push and calms a push that keeps flipping.

## The rule

- The push is η × slope: the walker's whole step.
- The ball: **v ← γ·v + η × slope**, then **z ← z − v**, with v starting at 0. With γ = 0 the ball is the walker.
- Under a steady push, v levels off at the top speed: push ÷ (1 − γ).

## The worked example

- Flat stretch, slope 0.001, η = 0.1, γ = 0.9: the push is 0.0001. In ten-thousandths, v goes 1, 1.9, 2.71 and levels off at 10, ten times the walker's step. A distance of 1 takes 1,009 steps instead of 10,000.
- Valley z², η = 0.25, γ = 0.5, from z = 1: z goes 1/2, 0, −1/4. The ball coasts past the bottom. To stay within 0.01 of it, the walker needs 7 steps and the ball 13.
- Stretched bowl z₁² + 50z₂², η = 0.02, γ = 0.5: the ball needs 51 steps; the walker's best case needs 116.
- Saddle z₁² − z₂², η = 0.25, γ = 0.9, from (1, 0.001): z₂ passes 1 at step 11, against 18 for the walker. On an exact ridge nothing moves, ball or walker.

## The mistake to avoid

Turning γ up because more sounds faster. In the valley z², γ = 0.9 gives z = 0.5, −0.2, −0.73, −0.84: four steps later it is nearly as far away as at the start, on the other side. The right γ depends on the ground.

## Key terms

- **The walker and the ball:** plain gradient descent, and gradient descent with memory.
- **The push:** η × slope.
- **Velocity, v:** the step the ball actually takes.
- **γ (gamma):** how much speed we keep.
- **Top speed:** where v levels off under a steady push.

Full definitions: [glossary, Episode 12](../docs/glossary.md#episode-12).

## Where to go next

Episode 13, Generalization: why a low training loss, on its own, proves very little. Coming next; the [get-ahead notebook](../notebooks/Episode%2013%20-%20Generalization.ipynb) is ready.
