# Episode 2 on one page: Numbers as Geometry, Vectors

[Episode page](README.md) · [Video](https://youtu.be/onxRHQlY-TI) · [Practice worksheet](worksheet.md)

## The big idea

A word becomes a list of numbers, and that list is a point and an arrow at the same time. One calculation, the dot product, turns two lists into a single score. Divide out the lengths and the score becomes a fair measure of "how alike in direction": cosine similarity.

## The rules

- Dot product: a · b = a₁b₁ + a₂b₂ + … (multiply matching entries, then add). Geometrically, a · b = ‖a‖ ‖b‖ cos φ.
- Norm (length): ‖a‖ = √(a · a)
- Cosine similarity: cos φ = a · b ÷ (‖a‖ ‖b‖), always between −1 and 1.

## The worked example

Toy vectors, built by hand for the episode: cat = (1, 1, 0), mat = (1, 0, 0), tired = (0, 0, 1).

- cat · mat = 1·1 + 1·0 + 0·0 = 1. cat · tired = 1·0 + 1·0 + 0·1 = 0.
- ‖cat‖ = √2 ≈ 1.41; ‖mat‖ = ‖tired‖ = 1.
- cos(cat, mat) = 1 ÷ (√2 × 1) ≈ 0.71, so φ = 45°. cos(cat, tired) = 0, so φ = 90°.
- The scaling check: cat′ = (3, 3, 0). Its dot product with mat becomes 3, but the cosine stays 0.71.

## The mistake to avoid

Treating a score as proof of similar meaning. The raw dot product grows with length, so it is not a "how alike" score. Cosine fixes that, but it can still mislead: in GPT-2's last layer a few rogue dimensions dominate it, and two random words come out nearly identical. A high score is a lead, not a verdict.

## Key terms

Vector · dimension (d) · dot product · norm · cosine similarity · distributional hypothesis. Definitions: [glossary, Episode 2](../docs/glossary.md#episode-2).

## Where to go next

[Episode 3: Matrices as Machines](../Episode%2003%20-%20Matrices%20as%20Machines/). Stack the word vectors into a table, and the table becomes a machine.
