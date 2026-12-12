# Episode 10 on one page: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches

[Episode page](README.md) · [Video](https://youtu.be/775cpR2pelw) · [Practice worksheet](worksheet.md)

## The big idea

Adding the penalties instead of averaging them multiplies every slope by N, so the same step size can turn explosive. And training steps on a random handful of data, a mini-batch: usually off, right on average, and noisy in a way you can measure.

## The rule

- The slope of an average is the average of the slopes. For one dot, the slope for W is −2 × input × error, and for β it is −2 × error.
- A step size η on the sum acts like N × η on the mean.
- The variance of a mini-batch falls like 1/batch size.

## The worked example

Dots (1, 2), (2, 4), (3, 5), line A (W = 2, β = 0), N = 3.

- Only dot 3 is missed (error −1): its slopes are 6 for W and 2 for β.
- Mean gradient (2, 2/3); sum gradient (6, 2), exactly 3 times longer.
- One step, η = 0.1: on the mean the loss falls from 1/3 to about 0.133; on the sum it jumps to 1.2.
- Safe limits: about 0.18 for the mean, about 0.06 for the sum. So 0.1 on the sum acts like 0.3 on the mean, past the limit.
- Mini-batches from the W slopes 0, 0, 6: the full gradient is 2. Variance 8 for one per batch, 4 for two, 1 for eight; typical miss about 2.8, 2, 1.

## The mistake to avoid

Reusing a learning rate without checking whether the loss is a mean or a sum. Copied from a mean of 3 terms to their sum, a step size is really 3 times bigger.

## Key terms

- **Mini-batch:** a small random handful of the terms, used for one step.
- **Unbiased:** usually off on any one draw, but right on average.
- **Variance:** the average squared distance from the mean. Its square root is the typical miss.

Full definitions: [glossary, Episode 10](../docs/glossary.md#episode-10).

## Where to go next

[Episode 11: Where Gradient Descent Gets Stuck](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/). Where the slope is zero but the walk is not finished.
