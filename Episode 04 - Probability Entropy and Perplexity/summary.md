# Episode 4 on one page: Probability, Entropy and Perplexity

[Episode page](README.md) · [Video](https://youtu.be/WAzPH6pRwUc) · [Practice worksheet](worksheet.md)

## The big idea

A model's last layer gives scores; softmax turns them into probabilities. Surprisal, entropy and perplexity then measure how surprised a model is, and perplexity is the standard score language models are graded with.

## The rules

- Chain rule of probability: a sentence's probability is the product of its next-token probabilities. Logs turn that product into a sum.
- Softmax: softmax(h)ᵢ = exp(hᵢ) ÷ Σⱼ exp(hⱼ). Adding the same number to every score changes nothing.
- Surprisal: −ln p, in nats (divide by ln 2 for bits). Entropy: H = −Σ pᵢ ln pᵢ, the average surprisal of one distribution.
- Perplexity: e to the average surprisal of the tokens the model actually saw. For one token it is 1 ÷ p.

## The worked example

- Softmax of h = (0, 1, 2): e⁰ = 1, e¹ = 2.718, e² = 7.389; sum 11.107; result 0.090, 0.245, 0.665. Adding 5 to every score gives the same three numbers.
- Entropy: four equal outcomes 1.386 nats (2 bits). Model A (mat 0.30, floor 0.20, sofa 0.15, other 0.35) 1.335 nats. Model B (sofa 0.97, the other three 0.01 each) about 0.17 nats.
- Perplexity: "mat" at 0.30 gives 1 ÷ 0.30 = 3.33. GPT-2 small's "on" (0.22) and "the" (0.45) give about 3.2. The whole ten-token sentence gives about 48.

## The mistake to avoid

Reading perplexity as "the number of choices", or confident as correct. "Number of choices" is exact only when every outcome is equally likely. And low entropy means sure, not right: Model B is very sure of "sofa", yet if the next word is "mat" (0.01), its perplexity is 100.

## Key terms

Probability distribution · softmax · surprisal · entropy · cross-entropy · perplexity. Definitions: [glossary, Episode 4](../docs/glossary.md#episode-4).

## Where to go next

[Episode 5: Derivatives and the Chain Rule](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/). Mat's surprisal is 1.204 nats; we nudge its score and watch that number fall.
