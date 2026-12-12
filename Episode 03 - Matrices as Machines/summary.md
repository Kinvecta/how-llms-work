# Episode 3 on one page: Matrices as Machines

[Episode page](README.md) · [Video](https://youtu.be/RwVAxe58lqE) · [Practice worksheet](worksheet.md)

## The big idea

A matrix is a rule that moves every vector at once, and every layer of a transformer is one. Each entry of a matrix product is just one dot product. And a stack of linear layers with nothing between them is still one linear layer.

## The rules

- Product: (AB)ᵢⱼ = row i of A · column j of B. Shape rule: (m×k)(k×r) = m×r; the inner sizes must match.
- Order: ABu means apply B first, then A. In general AB ≠ BA.
- Linear layer: h = Wu + β. The whole sentence at once: U Wᵀ + β, one row per token.

## The worked example

A = [[1, 0, 1], [0, 2, 0]] (2×3) and B = [[1, 0], [0, 1], [1, 1]] (3×2), so AB is 2×2.

- Entry (1, 1): 1·1 + 0·0 + 1·1 = 2. Entry (1, 2): 1·0 + 0·1 + 1·1 = 1.
- Entry (2, 1): 0·1 + 2·0 + 0·1 = 0. Entry (2, 2): 0·0 + 2·1 + 0·1 = 2.
- So AB = [[2, 1], [0, 2]].
- The toy layer: W = [[1, 0, 0], [0, 2, 1]], β = (0, 1). For cat = (1, 1, 0): Wu = (1, 2), then Wu + β = (1, 3).
- Two layers collapse: a second layer W′ = [1, 1] turns W cat = (1, 2) into 3, and the single matrix W′W = [1, 2, 1] gives 3 on cat too.

## The mistake to avoid

Believing that more linear layers mean more power. Two linear layers back to back multiply into one: W′(Wu + β) = (W′W)u + W′β. The extra power comes from a nonlinearity between the layers (Episode 16).

## Key terms

Matrix · shape rule · composition · linear layer · bias (β) · transpose. Definitions: [glossary, Episode 3](../docs/glossary.md#episode-3).

## Where to go next

[Episode 4: Probability, Entropy and Perplexity](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/). The layer hands us scores; softmax turns them into probabilities.
