# Episode 1 practice: What an LLM Really Is

**You need:** a pencil, paper and about 20 minutes. No calculator needed.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/ZJ4BbrnXBRo) · [the episode on one page](summary.md)

Nothing in this episode is worked by hand: every number in it was measured on GPT-2 small. So this practice is about the moves the episode shows: reading a model's probabilities, picking from them, and multiplying a few. The problems start easy and get harder. Write your answer down before you open the answers at the bottom.

## Before you start

The two tables below are **made up for practice**. They are not output from GPT-2 or any real model. Their only job is to be small enough to work with.

**Table 1.** A toy model's next-token probabilities after the prefix "The dog ran to the":

| Rank | Next token | Probability |
|:--:|---|:--:|
| 1 | park | 0.35 |
| 2 | door | 0.25 |
| 3 | store | 0.15 |
| 4 | beach | 0.10 |
| 5 | vet | 0.05 |
| | all other tokens together | 0.10 |

**Table 2.** The same toy model, after "The dog ran to the park":

| Next token | Probability |
|---|:--:|
| and | 0.50 |
| . | 0.30 |
| with | 0.10 |
| all other tokens together | 0.10 |

## Problems

**1. Read the table (easy).** Use Table 1.
- a) Add up all six probabilities. What should the total be, and is it?
- b) What is the total probability of the top three tokens?
- c) What rank does "beach" have?

**2. Greedy, twice.** Greedy decoding always picks the most likely token. Start from "The dog ran to the". Use Table 1 to pick the next token and append it. Then use Table 2 to pick the one after that. Write out the text you end with.

**3. Predict first.** Real GPT-2 small, after "The cat sat on the", gave these top five: floor 7.6%, bed 6.5%, couch 5.4%, ground 5.2%, edge 4.8%. It has 50,257 tokens in all.
- a) **Before you add anything**, guess: do the top five together hold more than half of the probability, or less than half?
- b) Now add them. How much probability is left for the other 50,252 tokens?

**4. Sampling is not greedy.** Suppose you sample from Table 1 (draw a token at random, in proportion to its probability) 100 times.
- a) About how many times do you expect "door"? "park"? "vet"?
- b) Can greedy decoding ever return "door" from Table 1? Why or why not?

**5. A whole sentence is a product.** The chain rule says the probability of a sentence is the product of one next-token probability per token. In the toy model, the factors for the words after "The" are:

| Token | Given the prefix | Probability |
|---|---|:--:|
| dog | The | 0.10 |
| ran | The dog | 0.40 |
| to | The dog ran | 0.50 |
| the | The dog ran to | 0.50 |
| park | The dog ran to the | 0.35 (Table 1) |

- a) Multiply all five. What is the probability of "dog ran to the park" after "The"?
- b) Every factor looks reasonable, yet the product is much smaller than any of them. Why?

**6. How big is the file?** In the video, Llama 2 70B is 70 billion parameters at 2 bytes each, which is 140 GB. GPT-2 small has 124 million parameters. If it were stored at the same 2 bytes per parameter, how many bytes would that be, and how many megabytes? (1 MB = 1 million bytes.)

**7. Spot the mistake.** A student writes:

> "An LLM is a database of sentences. Given 'The cat sat on the', it looks up the stored sentence and returns the next word. So it must return 'mat'."

Use what the episode measured to show the student is wrong. What rank did "mat" actually get, and with what probability? What would you expect if the model really did look the sentence up?

**8. Reasoning, from the episode.**
- a) Where does a model's "knowledge" live: in the code or in the parameters? Give the Llama 2 numbers that show it.
- b) What did the Othello study find, and what did the taxi study find? Why do the two results together mean that fluent text is not proof of understanding, and not proof of no understanding either?

## Answers

<details>
<summary><strong>Show the answers</strong> (try the problems first)</summary>

**1. Read the table.**
- a) 0.35 + 0.25 + 0.15 + 0.10 + 0.05 + 0.10 = **1.00**. A model gives a probability to every token, and together they must add to 1. They do.
- b) 0.35 + 0.25 + 0.15 = **0.75**.
- c) Count down the list: park, door, store, beach. "beach" is **rank 4**.

**2. Greedy, twice.** In Table 1 the biggest number is 0.35, so greedy picks "park". Append it: "The dog ran to the park". In Table 2 the biggest is 0.50, so greedy picks "and". Append it. The text is **"The dog ran to the park and"**. That is the loop from the video: predict, pick, append, repeat.

**3. Predict first.**
- a) Your guess. Keep it, then check it in b).
- b) 7.6 + 6.5 + 5.4 + 5.2 + 4.8 = **29.5%**, which is less than half. The other 50,252 tokens share 100 − 29.5 = **70.5%**. (The five percentages are rounded, so these totals are approximate.) Even the favourites are small: the model spreads its bets over tens of thousands of tokens.

**4. Sampling is not greedy.**
- a) Sampling follows the probabilities, so expect about **25** "door" (0.25 × 100), about **35** "park" (0.35 × 100) and about **5** "vet" (0.05 × 100). These are averages. A real run of 100 draws will wobble around them.
- b) **No.** Greedy always takes the top token, which is "park" (0.35 beats 0.25). So greedy gives the same text every time. Sampling can give "door".

**5. A whole sentence is a product.**
- a) 0.10 × 0.40 = 0.04. Then 0.04 × 0.50 = 0.02. Then 0.02 × 0.50 = 0.01. Then 0.01 × 0.35 = **0.0035**.
- b) Every factor is below 1, so each new token makes the product smaller. A sentence is one of an astronomical number of possible sentences, and they all share the same total of 1. The video's real sentence shows how far this goes: its ten tokens after "The" multiply to about 1.5 × 10⁻¹⁷ on GPT-2 small. Episode 4 turns numbers like this into a score you can compare.

**6. How big is the file?** 124 million × 2 bytes = 248 million bytes = **248 MB**. Compare 70 billion × 2 = 140 billion bytes = 140 GB. The size is just the number of parameters times the bytes each one takes.

**7. Spot the mistake.** The episode measured GPT-2 small on "The cat sat on the": floor 7.6%, bed 6.5%, couch 5.4%, and "mat" only **0.40%, at rank 31**. If the model looked the sentence up, "mat" would come back at rank 1. Instead the model computes a distribution from patterns it learned in training. One fair point: models can reproduce some training text word for word, so memorization is real (Episode 34 comes back to it). But there is no stored corpus inside to look up, and a 140 GB file of numbers cannot hold the internet.

**8. Reasoning.**
- a) In the **parameters**. Llama 2 70B is a parameter file of about 140 GB plus roughly 500 lines of C to run it. The code is tiny; the numbers hold what the model learned.
- b) Othello: a model trained only on lists of moves, with no board and no rules, had the board state readable from its internal activations (1.7% error, against about 26% for an untrained network). So it built something like a board it was never shown. Taxi: models predicted the next turn almost perfectly, yet the street map they implied was incoherent and broke under small detours. So good prediction can come with a real internal structure, or with a broken one. Fluent output alone does not tell you which. It is not proof of thinking, and it is not proof of nothing either.

</details>
