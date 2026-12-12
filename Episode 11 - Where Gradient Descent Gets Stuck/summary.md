# Episode 11 on one page: Where Gradient Descent Gets Stuck

[Episode page](README.md) · [Video](https://youtu.be/eEh0VeqEbX4) · [Practice worksheet](worksheet.md)

## The big idea

Gradient descent stops wherever the slope is zero, and that is not always the bottom. A saddle, a flat stretch and a shallow valley can all look finished when they are not.

## The rule

- A step is η × slope: tiny slope, tiny step.
- On the saddle z₁² − z₂², one step multiplies z₁ by 1 − 2η and z₂ by 1 + 2η. The second is bigger than 1 for every η above zero.
- A slope written as a product of pieces is zero as soon as any one piece is zero.

## The worked example

- The saddle with η = 0.25, from (1, 0.001): z₁ halves and z₂ grows 1.5 times each step. From step 4 to step 11 the loss sits within 0.01 of zero, yet z₂ passes 1 at step 18, where the loss is about −2.2.
- Why 18: six steps of 1.5 multiply z₂ by about 11, call it 10, and 0.001 needs three tens to reach 1. Start exactly on the ridge (z₂ = 0) and it never leaves.
- A flat stretch with slope 0.001 and η = 0.1: a distance of 1 takes 10,000 steps. Halve η and it takes 20,000.
- Two valleys: 3z⁴ + 4z³ − 12z² + 32 has slope 12z (z − 1)(z + 2), zero at −2, 0 and 1, with heights 0, 32 and 27. From z = 0.5 the walk settles at z = 1 (loss 27); from z = −0.5, at z = −2 (loss 0).

## The mistake to avoid

Reading a flat loss curve as finished. Check whether the knobs are still moving.

## Key terms

- **Saddle:** ground that curves up one way and down the other.
- **Ridge:** the line along the top of the saddle's hill.
- **Flat stretch:** a long stretch with a tiny slope.
- **Global and local minimum:** the lowest point of all, and a valley that is only the lowest nearby.

Full definitions: [glossary, Episode 11](../docs/glossary.md#episode-11).

## Where to go next

[Episode 12: Momentum, by Hand](../Episode%2012%20-%20Momentum%2C%20by%20Hand/). One extra line in the rule gives the walk a memory.
