# Episode 1 · What an LLM Really Is

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/ZJ4BbrnXBRo) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2001%20-%20What%20an%20LLM%20Really%20Is%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt)

<a href="https://youtu.be/ZJ4BbrnXBRo"><img src="thumbnail.png" width="560" alt="Watch Episode 1: What an LLM Really Is"></a>

**Practice and review:** [Worksheet](worksheet.md) (pencil and paper, with answers) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 1 playground](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html): three scenes, *The machine*, *Pick and repeat* and *A whole sentence*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/01/playground.html"><img src="playground.jpg" width="560" alt="The Episode 1 playground: The machine · Pick and repeat · A whole sentence"></a>

**En español:** [video en español](https://youtu.be/bCpj4ApGjfk) · [página del episodio en español](../es/Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/)

**Length:** 12:20 · **Part I:** Foundations · **Math:** one equation · **Code:** GPT-2 small, runs on a CPU

I gave a small language model five words, "The cat sat on the", and asked what comes next. It didn't answer with a word. It answered with a probability for every one of its 50,257 tokens, and "mat" came in at rank 31. Episode 1 opens the box: what an LLM is on your disk, the one equation it computes, the loop that turns probabilities into text, how the dials get set, and what the evidence says about three common claims.

## Before you watch

> **You will need:** nothing. Episode 1 starts from zero; if you can multiply and add, you are ready. Later episodes build on each other, so if you are coming in mid-course, take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (20 chapters)</summary>

- [0:00](https://youtu.be/ZJ4BbrnXBRo?t=0) The cat sat on the… · [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#machine&m=1)
- [1:27](https://youtu.be/ZJ4BbrnXBRo?t=87) What is on your disk? · [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#machine&m=6)
- [2:09](https://youtu.be/ZJ4BbrnXBRo?t=129) An LLM is a function
- [2:29](https://youtu.be/ZJ4BbrnXBRo?t=149) Tokens and vocabulary
- [3:05](https://youtu.be/ZJ4BbrnXBRo?t=185) The one equation
- [3:46](https://youtu.be/ZJ4BbrnXBRo?t=226) A growing prefix · [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#machine&m=4)
- [4:11](https://youtu.be/ZJ4BbrnXBRo?t=251) The generation loop · [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#loop&m=1)
- [4:32](https://youtu.be/ZJ4BbrnXBRo?t=272) Random draws · [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#loop&m=4)
- [4:57](https://youtu.be/ZJ4BbrnXBRo?t=297) A whole sentence · [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#sentence&m=1)
- [5:36](https://youtu.be/ZJ4BbrnXBRo?t=336) Why prediction is difficult
- [6:35](https://youtu.be/ZJ4BbrnXBRo?t=395) How the dials get set
- [7:05](https://youtu.be/ZJ4BbrnXBRo?t=425) Post-training
- [7:41](https://youtu.be/ZJ4BbrnXBRo?t=461) Reasoning and inference
- [8:14](https://youtu.be/ZJ4BbrnXBRo?t=494) Three claims checked · [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#machine&m=5)
- [8:57](https://youtu.be/ZJ4BbrnXBRo?t=537) Othello: an internal board
- [9:41](https://youtu.be/ZJ4BbrnXBRo?t=581) The taxi map counterexample
- [10:13](https://youtu.be/ZJ4BbrnXBRo?t=613) Fluency and understanding
- [10:55](https://youtu.be/ZJ4BbrnXBRo?t=655) Recap
- [11:24](https://youtu.be/ZJ4BbrnXBRo?t=684) Pause and think
- [11:55](https://youtu.be/ZJ4BbrnXBRo?t=715) Next: vectors

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- An LLM, literally: a file of learned parameters (θ) plus a small program that runs them
- Tokens, and the vocabulary V
- The one equation: p<sub>θ</sub>(x<sub>t</sub> | x<sub>&lt;t</sub>)
- Generation as a loop: predict, pick, append, repeat
- Pretraining, post-training, a newer reasoning stage, and inference
- Three claims checked against the evidence: Othello-GPT, the taxi map, and the "stochastic parrot"

## The idea in one picture

<table>
<tr>
<td width="50%" valign="top" align="center">
<img src="../docs/assets/next-token.gif" width="100%" alt="Animation: GPT-2 small's next-token probabilities for 'The cat sat on the': floor 7.6%, bed 6.5%, couch 5.4%, and 'mat' at rank 31 with 0.40%">
<br><sub>One prediction is a probability for every token. "Mat" is rank 31.</sub>
</td>
<td width="50%" valign="top" align="center">
<img src="../docs/assets/generation-loop.gif" width="100%" alt="Animation: the generation loop, predict, pick, append, repeat, adding 'floor' and then a period to 'The cat sat on the'">
<br><sub>Generation is that one equation in a loop.</sub>
</td>
</tr>
</table>

## Key ideas

> **In plain words.** Picture a huge machine covered in dials. You hand it the text so far, and it hands back a very long list: one number beside every piece of text it knows, saying how likely that piece is to come next. Training set the dials; running the model just turns the crank.

<!--fig new:ep01-function-and-dials | The whole model in one picture. The text so far goes in; a probability for every possible next token comes out. Inside are the dials θ: for Llama 2 70B, 70 billion numbers at 2 bytes each (140 GB) run by about 500 lines of C. The 50,257 outputs are GPT-2 small's vocabulary.-->

- An LLM is a function. In goes the text so far; out comes a probability for every possible next token. The parameters θ are the dials inside the function: training set them, and using the model only reads them.
- Everything the model "knows" is in the numbers, not the code. Llama 2 70B is about 140 GB of parameters and roughly 500 lines of C.
- The model sees tokens, not words. Our sentence is 11 GPT-2 tokens, the final period included, drawn from a vocabulary of 50,257.
- Each time the prefix grows by one token, the whole distribution is computed again from scratch.
- Prediction is the objective; capability is what the objective rewards. To predict text well you need grammar, facts, the thread of a story, and the shape of questions and answers.
- The evidence cuts both ways. Othello-GPT built a board it was never shown; the taxi models predicted turns perfectly from a map that doesn't exist. Fluency is not proof of thinking, and it is not proof of nothing either.

<details class="deeper"><summary>Going deeper: scores, softmax and the sum to 1</summary>

**From scores to probabilities.** The model first computes one score hⱼ for every token j in V (the notebook calls them logits), then applies softmax: pⱼ = exp(hⱼ) ÷ Σₖ exp(hₖ). Every pⱼ is positive, and the 50,257 of them add to exactly 1, which the notebook prints as 1.0000. [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) works softmax by hand, and [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) works out the slope of a token's surprisal with respect to each score.

</details>

## The numbers, measured

Nothing in this episode is worked by hand: every number except the file-size sum was measured on GPT-2 small, and the notebook measures it again.

**After "The cat sat on the"** (notebook, Step 3). One probability for each of the 50,257 tokens; together they add to 1.

> **In plain words.** Ask the machine to finish "The cat sat on the" and you do not get one word back. You get back a list of chances, one for every one of its 50,257 tokens.

| Rank | Next token | Probability |
|:--:|---|:--:|
| 1 | floor | 7.6% |
| 2 | bed | 6.5% |
| 3 | couch | 5.4% |
| 4 | ground | 5.2% |
| 5 | edge | 4.8% |
| 31 | **mat** | **0.40%** |

**What to notice:** the list slopes down gently instead of spiking. The favourite, floor, has only 7.6%, and the fifth, edge, still has 4.8%. The word from our sentence, mat, is nowhere near the top: rank 31.

<details class="deeper"><summary>Going deeper: what these numbers depend on</summary>

**What they depend on.** The numbers were measured on GPT-2 small (Radford et al., 2019; 124M parameters as counted in Step 1, listed as 117M in the paper) with its own tokenizer, so another model, tokenizer or prompt gives other numbers. A token carries its leading space: " mat" and "mat" are different entries of V, and the notebook looks up " mat". The rank is 1 plus the number of tokens with a higher probability than mat's, and the probabilities are printed rounded.

</details>

**The prefix grows, and the distribution is computed again** (notebook, Step 4).

> **In plain words.** Every time one more token is added, the machine reads the longer text and fills in a brand-new list of chances. That is why the model can be 22% sure of the next word at one point in the sentence and 45% sure at another.

| Prefix | Next token in our sentence | Probability (rank) |
|---|---|:--:|
| The cat sat | on | 22% (1) |
| The cat sat on | the | 45% (1) |
| The cat sat on the mat because | it | 22% (1) |
| The cat sat on the mat because it | was | 32% (1) |

**What to notice:** our sentence's own word is the model's favourite in every row, yet its share swings from 22% to 45% as the prefix grows. Not every step is like this: after "The cat sat on the", mat is only rank 31 (the table above).

<!--fig new:ep01-prefix-grows | The same four prefixes as the table, each with its top three tokens. Gold marks the word our sentence uses next, which is rank 1 every time; didn is GPT-2's first piece of didn't; every prefix gets its own distribution, with different words and different heights. Whole-number percentages measured on GPT-2 small (notebook, Step 4).-->

**The loop, always taking the top token** (Step 5): "The cat sat on the floor, and the cat was still asleep."

> **In plain words.** Writing is one small game played over and over: read the text so far, get the list of chances, pick one entry, write it down, and go again. A chatbot "typing" its answer is that game running fast.

**The whole sentence, by the chain rule** (Step 7): multiply the probabilities of the ten tokens after "The" and you get about 1.5 × 10⁻¹⁷.

> **In plain words.** To score a whole sentence, check it one token at a time: given everything before this token, how likely was it? Then multiply those ten chances into a single number for the sentence.

<!--fig new:ep01-chain-of-factors | The ten factors behind 1.5 × 10⁻¹⁷. Each row is one next-token prediction: steel cells are the tokens already read (the prefix), the gold cell is the token being predicted. "The" has no factor because the notebook feeds nothing before it, so 11 tokens give 10 factors.-->

<details class="deeper"><summary>Going deeper: the chain rule is exact</summary>

**Exact, and used in training.** For any sequence, p<sub>θ</sub>(x₁, …, x<sub>T</sub>) = p<sub>θ</sub>(x₁) · p<sub>θ</sub>(x₂ | x₁) · … · p<sub>θ</sub>(x<sub>T</sub> | x<sub>&lt;T</sub>), with no independence assumed ([Episode 8](../Episode%2008%20-%20Maximum%20Likelihood/) uses this product as the likelihood). Here the notebook feeds no start token, so GPT-2 gives no prediction for the first token, and 1.5 × 10⁻¹⁷ is the probability of the ten tokens after "The", given "The". One pass over the 11 tokens returns all ten factors at once. Software adds logarithms instead of multiplying, to avoid underflow; [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) shows why the product shrinks, and [Episode 8](../Episode%2008%20-%20Maximum%20Likelihood/) shows it rounding to zero and turns the sum into the training loss.

</details>

**The file size** (Step 1): 70 billion parameters × 2 bytes each = 140 GB.

## Key terms

| Term | Meaning |
|---|---|
| Large language model (LLM) | A learned function from the text so far to a probability for every possible next token, plus the code that runs it |
| Parameters, θ | The learned numbers inside the model (the "dials"). Set by training, fixed while you use the model |
| Token | A chunk of text, usually a word or part of a word, often with its leading space |
| Vocabulary, V | Every token the model can output. 50,257 for GPT-2 |
| Prefix, x<sub>&lt;t</sub> | Every token before position t |
| p<sub>θ</sub>(x<sub>t</sub> \| x<sub>&lt;t</sub>) | The model's probability for the next token, given the prefix |
| Sampling, x<sub>t</sub> ~ p<sub>θ</sub> | Drawing the next token at random in proportion to its probability |
| Greedy decoding | Always picking the most likely token |
| Pretraining | Learning next-token prediction on a very large corpus; the text supplies its own answers |
| Post-training | Adapting a pretrained model to follow instructions, for example with human-written and human-ranked answers |
| Inference | Running the trained model to generate text |

<!--fig new:ep01-stages | How the dials get set. Pretraining, post-training and the newer reasoning stage change θ; inference only reads it. The numbers are from the research brief (InstructGPT and DeepSeek-R1 papers).-->

<details class="deeper"><summary>Going deeper: three stages, one set of dials</summary>

Pretraining predicts the next token at every position of a large corpus; the text supplies its own answers (Episodes 7 to 19, plus 28). In the InstructGPT template (Ouyang et al., 2022), about 40 labelers wrote answers to about 13,000 prompts; they then ranked 4 to 9 of the model's answers per prompt to train a reward model, and the model practised against it on about 31,000 more prompts (Episode 31). The newer reasoning stage rewards answers that can be checked: DeepSeek-R1-Zero's AIME 2024 pass@1 rose from 15.6% to 71.0% with that stage alone (DeepSeek-AI, 2025, arXiv v1; the revised version reports 77.9%), a 2025 result, not a universal recipe. Sampling: Episode 26 ([syllabus](../course/)).

</details>

## Run the notebook

The [companion notebook](notebook.ipynb) loads GPT-2 small and reproduces every number in the episode, with an `assert` on each one. In Colab choose *Runtime → Run all*; it takes about a minute on a CPU.

| Step | What it shows | Matches the video |
|:--:|---|---|
| 1 | Parameter count and file size | 124M parameters; 70B × 2 bytes = 140 GB |
| 2 | Tokenize the running sentence | 11 tokens, V = 50,257 |
| 3 | Next-token probabilities, with a chart | floor 7.6%, "mat" rank 31 at 0.40% |
| 4 | The prefix grows | on 22%, the 45%, it 22%, was 32% |
| 5 | The generation loop, by hand | "The cat sat on the floor, and the cat was still asleep." |
| 6 | Random draws from the same prompt | different text each seed |
| 7 | A whole sentence by the chain rule | about 10⁻¹⁷ |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 01 - What an LLM Really Is/notebook.ipynb"
# PASS  Episode 01 - What an LLM Really Is/notebook.ipynb
```

## Try it

About 15 minutes.

1. In the notebook's **Try your own** cell, change `my_prompt` to something you know the answer to ("The capital of Texas is"). Where does the right answer rank? What does that tell you about a 2019 model with 124M parameters?
2. Change the seed in Step 6 five times. How many different second words do you get after "The cat sat on the"?
3. Pick any sentence and run Step 7 on it: change `sentence` in Step 2, then re-run Step 2 and Step 7. The `assert` lines check the video's sentence, so Step 2 will end with an `AssertionError` under the printed values, and Step 7 may too. That is expected. Which single token has the lowest probability, and why might that be?

## Check your understanding

1. What exactly does an LLM output at each step?
2. Where does a model's "knowledge" live: in the code or in the parameters?
3. Why does "mat" come back at rank 31 instead of rank 1, and what does that say about the "database" claim?
4. What changes between greedy decoding and sampling?
5. What did the Othello probe find, and what did the taxi study find?
6. If a model is trained only to predict the next token, why might it still learn to answer questions?

<details><summary>Answers</summary>

1. A probability for every token in its vocabulary (50,257 numbers for GPT-2), given the prefix. Generation then picks one.
2. In the parameters. The code that runs them is small (about 500 lines of C for Llama 2).
3. The model computes a distribution from patterns it learned; it does not retrieve stored sentences. If the sentence were looked up, "mat" would come back first.
4. Greedy always takes the top token, so the output is the same every time. Sampling draws in proportion to the probabilities, so it varies.
5. Othello: the board state can be read from the model's activations (1.7% error against about 26% for an untrained network), although it was trained only on move lists. Taxi: next-turn prediction was near perfect, but the implied map was incoherent and broke under small detours.
6. Text is full of questions followed by answers. The cheapest way to predict what follows a question, across millions of them, is to learn the structure that produces good answers.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"The model should say mat: it is the word in our sentence."** GPT-2 small scores every token from the prefix alone, and at this point it has not seen "mat". Floor gets 7.6%; "mat" gets 0.40%, rank 31. [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#machine&m=1)
2. **"It looks the sentence up in a stored list."** If it did, "mat" would come back first. The model computes a probability for each of its 50,257 tokens from patterns it learned; it stores no sentences to look up. [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#machine&m=5)
3. **"A probability of 1.5 × 10⁻¹⁷ for a sentence means something went wrong."** Nothing is wrong. A sentence is one of an astronomical number of possible sentences, and its ten factors, most well under 0.3, multiply to something tiny. [Try it](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html#sentence&m=1)

## Further reading

**Start here (beginner)**

- 3Blue1Brown, ["Large Language Models explained briefly"](https://www.youtube.com/watch?v=LPZh9BOjkQs) (video).
- Karpathy, ["Intro to Large Language Models"](https://www.youtube.com/watch?v=zjkBMFhNj_g) (talk, 2023): the 140 GB file and the 500 lines of C.
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): GPT-2 small in your browser.

**Go deeper (intermediate)**

- Jurafsky and Martin, [*Speech and Language Processing*, 3rd edition draft](https://web.stanford.edu/~jurafsky/slp3/): chapter 3, [N-gram Language Models](https://web.stanford.edu/~jurafsky/slp3/3.pdf), and the later chapters on transformers and large language models.
- Radford et al., ["Language Models are Unsupervised Multitask Learners"](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) (OpenAI, 2019): GPT-2, the model measured here.

**The papers**

- Li et al., ["Emergent World Representations"](https://arxiv.org/abs/2210.13382), arXiv:2210.13382 (Othello-GPT).
- Vafa et al., ["Evaluating the World Model Implicit in a Generative Model"](https://arxiv.org/abs/2406.03689), arXiv:2406.03689 (the taxi map).
- Bender, Gebru, McMillan-Major and Mitchell, ["On the Dangers of Stochastic Parrots"](https://doi.org/10.1145/3442188.3445922), FAccT 2021.
- Ouyang et al., ["Training language models to follow instructions with human feedback"](https://arxiv.org/abs/2203.02155), arXiv:2203.02155.

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 1".

## Corrections

- Numbering: the video was recorded when the course was planned as 30 episodes; it is now 35. Read "the next twenty-nine episodes" as the next 34; pretraining, "episodes six through fourteen, plus twenty-three", as Episodes 7 to 19 plus Episode 28; post-training, "episode twenty-six", as Episode 31; and memorization, "episode twenty-nine", as Episode 34. The [transcript](transcript/Episode%2001%20-%20What%20an%20LLM%20Really%20Is%20-%20transcript.txt) marks each one.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 1: What an LLM Really Is. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/ZJ4BbrnXBRo

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep01,
  author = {Espinoza, Mark D.},
  title  = {Episode 1: What an LLM Really Is},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/ZJ4BbrnXBRo}
}
```

</details>

---

**Next:** [Episode 2, Numbers as Geometry: Vectors](https://youtu.be/onxRHQlY-TI) · [episode page](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/). The word "cat" as a list of numbers, and why "close in space" can mean "similar in meaning."

[← Back to the course](../README.md)
