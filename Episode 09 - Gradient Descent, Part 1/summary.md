# Episode 9 on one page: Gradient Descent, Part 1: The Learning Rate, by Hand

[Episode page](README.md) · [Video](https://youtu.be/9H0EDfR4wFo) · [Practice worksheet](worksheet.md)

## The big idea

Gradient descent repeats one step thousands of times. Whether the walk slides in, lands, bounces or blows up depends on one number, the learning rate η. Too small is slow; too big flings you out.

## The rule

- The update: θ ← θ − η ∇L(θ). The minus sign turns us downhill; η sets how far.
- In the valley f(z) = κz², the slope is 2κz, so one step multiplies z by the factor **1 − 2ηκ**.
- The walk settles exactly when 0 < η < 1/κ, and lands in one step at η = 1/(2κ).

## The worked example

κ = 1, start at z = 1, so the factor is 1 − 2η.

| η | 0.1 | 0.5 | 0.75 | 1 | 1.25 |
|---|:--:|:--:|:--:|:--:|:--:|
| Factor | 0.8 | 0 | −0.5 | −1 | −1.5 |
| What happens | slides in slowly | lands in one step | hops and shrinks | bounces forever | blows up |

- Steps to get within 0.01: 228 at η = 0.01, 7 at 0.25, 1 at 0.5.
- On the bowl z₁² + 2z₂² the factors are 1 − 2η and 1 − 4η. The steeper direction sets the limit, 0.5, and the best step to repeat is η = 1/3.

## The mistake to avoid

Judging a learning rate by a single step. One step can go down while the next ten go up: on the bowl, η = 0.52 takes the height from 3 to 2.334, then back up to 2.721.

## Key terms

- **Learning rate, η:** the step size, how far each step goes.
- **The factor, 1 − 2ηκ:** what every step multiplies the distance from the bottom by.
- **Converge (settle) and diverge:** the steps close in on the bottom, or run away.
- **Stretched bowl:** steeper one way than another.

Full definitions: [glossary, Episode 9](../docs/glossary.md#episode-9).

## Where to go next

[Episode 10: Gradient Descent, Part 2](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/). Why the same η can be calm on an average and explode on a sum.
