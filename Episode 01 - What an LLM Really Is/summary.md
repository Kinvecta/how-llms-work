# Episode 1 on one page: What an LLM Really Is

[Episode page](README.md) · [Video](https://youtu.be/ZJ4BbrnXBRo) · [Practice worksheet](worksheet.md)

## The big idea

An LLM is a function. In goes the text so far; out comes a probability for every possible next token. Text is made by running that function in a loop: predict, pick, append, repeat. Everything the model "knows" lives in its parameters, the numbers that training set.

## The rules

- p<sub>θ</sub>(x<sub>t</sub> | x<sub>&lt;t</sub>): the model's probability for the next token, given every token before it.
- A whole sentence's probability is the product of one such factor per token (the chain rule).
- Picking a token: greedy decoding takes the top one; sampling draws at random, in proportion to the probabilities.

## The worked example

Nothing is worked by hand in this episode. Every number except the file size was measured on GPT-2 small (124M parameters):

- After "The cat sat on the", the model gives all 50,257 tokens a probability, and together they add to 1.
- Top five: floor 7.6%, bed 6.5%, couch 5.4%, ground 5.2%, edge 4.8%. "mat" is rank 31, at 0.40%.
- Always taking the top token gives "The cat sat on the floor, and the cat was still asleep."
- The ten tokens after "The" in our sentence multiply to about 1.5 × 10⁻¹⁷.
- File size for Llama 2 70B: 70 billion parameters × 2 bytes = 140 GB, run by roughly 500 lines of C.

## The mistake to avoid

Thinking an LLM is a database that looks up and copies sentences. If it were, "mat" would come back first, not at rank 31. And fluent text is not proof of understanding, or proof of none: Othello-GPT built a board it was never shown, while the taxi models predicted turns perfectly from a map that doesn't exist.

## Key terms

Large language model · parameters (θ) · token · vocabulary (V) · greedy decoding · sampling. Definitions: [glossary, Episode 1](../docs/glossary.md#episode-1).

## Where to go next

[Episode 2: Numbers as Geometry, Vectors](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/). The word "cat" as a list of numbers.
