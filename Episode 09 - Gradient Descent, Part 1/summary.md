# Episode 9 on one page: Gradient Descent, Part 1: The Learning Rate, by Hand

[Episode page](README.md) · [Video](https://youtu.be/9H0EDfR4wFo) · [Practice worksheet](worksheet.md)

## The big idea

Gradient descent repeats one step thousands of times. Whether the walk slides in, lands, bounces or blows up depends on one number, the learning rate η. Too small is slow; too big flings you out.

## The rules

- The update: θ ← θ − η ∇L(θ). The minus sign turns us downhill; η sets how far.
- In the valley f(z) = κz², the slope is 2κz, so one step multiplies z by the factor **1 − 2ηκ**.
- The walk settles exactly when 0 < η < 1/κ, and lands in one step at η = 1/(2κ).

## The worked example

The valley f(z) = z² has κ = 1. Start at z = 1 with η = 0.1.

1. The factor is 1 − 2ηκ = 1 − 0.2 = **0.8**.
2. Step 1: 1 × 0.8 = **0.8**. Step 2: 0.8 × 0.8 = **0.64**. Step 3: 0.64 × 0.8 = **0.512**.
3. The rule: 0 < η < 1/κ = 1, and 0.1 is inside it, so the walk slides in from one side, slowly.

**Numbers from the episode.** For κ = 1 and start 1: η = 0.1 gives factor 0.8 (slides in); 0.5 gives 0 (lands in one step); 0.75 gives −0.5 (hops and shrinks); 1 gives −1 (bounces forever); 1.25 gives −1.5 (blows up). Steps to get within 0.01: 228 at η = 0.01, 7 at 0.25, 1 at 0.5. On the bowl z₁² + 2z₂² the factors are 1 − 2η and 1 − 4η; the steeper direction sets the limit, 0.5, and the best step to repeat is η = 1/3.

## The mistake to avoid

Judging a learning rate by a single step. One step can go down while the next ten go up: on the bowl, η = 0.52 takes the height from 3 to 2.334, then back up to 2.721.

## Key terms

Learning rate (η) · the factor, 1 − 2ηκ · converge and diverge · stretched bowl. Definitions: [glossary, Episode 9](../docs/glossary.md#episode-9).

## Where to go next

[Episode 10: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/). Why the same η can be calm on an average and explode on a sum.
