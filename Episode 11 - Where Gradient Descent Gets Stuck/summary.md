# Episode 11 on one page: Where Gradient Descent Gets Stuck

[Episode page](README.md) · [Video](https://youtu.be/eEh0VeqEbX4) · [Practice worksheet](worksheet.md)

## The big idea

Gradient descent stops wherever the slope is zero, and that is not always the bottom. A saddle, a flat stretch and a shallow valley can all look finished when they are not.

## The rules

- A step is η × slope: tiny slope, tiny step.
- On the saddle z₁² − z₂², one step multiplies z₁ by 1 − 2η and z₂ by 1 + 2η. The second is bigger than 1 for every η above zero.
- A slope written as a product of pieces is zero as soon as any one piece is zero.

## The worked example

The saddle z₁² − z₂² with η = 0.25, starting at (1, 0.001). How many steps until z₂ passes 1?

1. The factors: z₁ is multiplied by 1 − 2η = **½**, and z₂ by 1 + 2η = **1.5**.
2. Six steps multiply z₂ by 1.5⁶ ≈ 11, call it 10. So z₂ gains a zero about every 6 steps.
3. From 0.001 to 1 is three zeros: 3 × 6 = **18 steps**. (Exact: 0.001 × 1.5<sup>17</sup> ≈ 0.985 is still below 1, and step 18 gives about 1.48.)
4. Meanwhile the loss looks finished. Start exactly on the ridge (z₂ = 0) and it never leaves.

**Numbers from the episode.** From step 4 to step 11 the loss sits within 0.01 of zero, yet at step 18 it is about −2.2. A flat stretch with slope 0.001 and η = 0.1 takes 10,000 steps to cover a distance of 1; halve η and it takes 20,000. Two valleys: 3z⁴ + 4z³ − 12z² + 32 has slope 12z (z − 1)(z + 2), zero at −2, 0 and 1, with heights 0, 32 and 27. From z = 0.5 the walk settles at z = 1 (loss 27); from z = −0.5, at z = −2 (loss 0).

## The mistake to avoid

Reading a flat loss curve as finished. Check whether the knobs are still moving.

## Key terms

Saddle · ridge · flat stretch · global and local minimum. Definitions: [glossary, Episode 11](../docs/glossary.md#episode-11).

## Where to go next

[Episode 12: Momentum, by Hand](../Episode%2012%20-%20Momentum%2C%20by%20Hand/). One extra line in the rule gives the walk a memory.
