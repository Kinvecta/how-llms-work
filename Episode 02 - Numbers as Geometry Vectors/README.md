# Episode 2 · Numbers as Geometry: Vectors

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/onxRHQlY-TI) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt)

<a href="https://youtu.be/onxRHQlY-TI"><img src="thumbnail.png" width="560" alt="Watch Episode 2: Numbers as Geometry: Vectors"></a>

**Practice and review:** [Worksheet](worksheet.md) (pencil and paper, with answers) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 2 playground](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html): three scenes, *Cat, mat, tired*, *The dot product* and *Where cosine bends*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/02/playground.html"><img src="playground.jpg" width="560" alt="The Episode 2 playground: Cat, mat, tired · The dot product · Where cosine bends"></a>

**En español:** [video en español](https://youtu.be/-x8oTuH07MQ) · [página del episodio en español](../es/Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/)

**Length:** 13:05 · **Part I:** Foundations · **Math:** three formulas · **Code:** NumPy only, runs anywhere

Three words: cat, mat, tired. Which two are more alike? You can answer that. A language model can't look it up: it has a list of numbers for every word and one calculation that turns two lists into a single score. Episode 2 does that calculation by hand, says exactly what it measures, and shows the two places where it quietly misleads you.

## Before you watch

> **You will need:** [Episode 1](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/) (what a model hands back at each step) and school arithmetic: squares and square roots. Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (19 chapters)</summary>

- [0:00](https://youtu.be/onxRHQlY-TI?t=0) Intro, then: cat, mat, tired
- [0:44](https://youtu.be/onxRHQlY-TI?t=44) Four parts
- [1:16](https://youtu.be/onxRHQlY-TI?t=76) A vector: a list, a point, an arrow
- [2:03](https://youtu.be/onxRHQlY-TI?t=123) One honest warning: real vectors are long
- [2:42](https://youtu.be/onxRHQlY-TI?t=162) The dot product, by hand · [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=2)
- [3:24](https://youtu.be/onxRHQlY-TI?t=204) What the number means: length × length × cos φ · [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=6)
- [4:00](https://youtu.be/onxRHQlY-TI?t=240) Shadows at noon: the sun test · [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=3)
- [4:40](https://youtu.be/onxRHQlY-TI?t=280) The norm · [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=1)
- [5:11](https://youtu.be/onxRHQlY-TI?t=311) Cosine similarity · [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#words&m=1)
- [5:58](https://youtu.be/onxRHQlY-TI?t=358) The scaling test · [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#words&m=3)
- [6:57](https://youtu.be/onxRHQlY-TI?t=417) What the lab says
- [7:39](https://youtu.be/onxRHQlY-TI?t=459) Similar contexts, similar vectors (Harris, 1954)
- [8:22](https://youtu.be/onxRHQlY-TI?t=502) king − man + woman ≈ queen
- [9:04](https://youtu.be/onxRHQlY-TI?t=544) The fine print
- [9:45](https://youtu.be/onxRHQlY-TI?t=585) Myth check: random words, rogue dimensions · [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#bend&m=6)
- [10:39](https://youtu.be/onxRHQlY-TI?t=639) Recap
- [11:18](https://youtu.be/onxRHQlY-TI?t=678) One question, and the answer
- [12:05](https://youtu.be/onxRHQlY-TI?t=725) Try this week
- [12:36](https://youtu.be/onxRHQlY-TI?t=756) Next: matrices as machines

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- What a vector is, and what its dimension d counts: a list, a point, an arrow
- The dot product, a · b = Σᵢ aᵢbᵢ, and its geometric reading a · b = ‖a‖ ‖b‖ cos φ
- The norm, ‖a‖ = √(a · a)
- Cosine similarity, cos φ = a · b / (‖a‖ ‖b‖), and the scaling test that shows why we divide
- Where learned vectors come from: the distributional hypothesis (proposed by Harris, 1954; stated in this wording by Turney and Pantel, 2010)
- king − man + woman ≈ queen (Mikolov, Yih and Zweig, 2013), and two critiques of the test
- Why cosine can read two random words as nearly identical in GPT-2 (Ethayarajh, 2019; Timkey and van Schijndel, 2021)

## Key ideas

> **In plain words.** Think of each word as an arrow drawn from one fixed starting point. Two arrows that lean the same way are alike, and the dot product is the one calculation that scores how far they lean together. Cosine then ignores how long the arrows are and keeps only which way they point.

<!--fig new:ep02-list-point-arrow | One list, two pictures: the three boxes, and the spot they mark in the plane of axes 1 and 2 with an arrow out to it, √2 ≈ 1.41 long.-->

- A vector is an ordered list of numbers. The same list is a point (where the word lives) and an arrow from the origin (which way it points).
- The dot product multiplies matching entries and adds. Geometrically it is the shadow one arrow casts on the other, times that arrow's length: positive when they lean the same way, zero when perpendicular, negative when opposed.
- The norm is a vector's length, and the dot product gives it for free: ‖a‖ = √(a · a).
- Cosine similarity divides the lengths out and keeps only direction. Triple a vector and its dot products triple, but its cosines do not move. That is why cosine, not the raw dot product, became the standard "how alike" score.
- Similar contexts tend to produce similar vectors. That is where the analogy result comes from, and it is a pattern, not a law.
- Cosine is a proxy with known failure modes. In GPT-2's last layer a few rogue dimensions dominate it, and two random words come out nearly identical. Treat a high score as a lead, not a verdict.

<details class="deeper"><summary>Going deeper: where real vectors come from</summary>

**Where real vectors come from.** The toy values here are typed in; real ones are learned from text. The word2vec paper's goal was "continuous vector representations of words from very large data sets", and it tested sizes from 20 to 1,000 dimensions (Mikolov, Chen, Corrado and Dean, 2013); the BERT, RoBERTa, GPT-2 and XLNet models that Timkey and van Schijndel (2021) study use 768. The guiding idea, in Turney and Pantel's wording (§2.2), is that "words that occur in similar contexts tend to have similar meanings", which they credit to Harris (1954). Nobody names the axes in advance, so no model has a column labelled "living". Episode 15 builds the embedding table that holds them.

</details>

## Worked by hand

**The toy vectors.** cat = (1, 1, 0), mat = (1, 0, 0), tired = (0, 0, 1). Hand-built for the episode (axes named by the narrator: 1 = concrete thing, 2 = living, 3 = feeling or state). They are teaching values, not learned ones.

Watch this part: [2:42 The dot product, by hand](https://youtu.be/onxRHQlY-TI?t=162) · [4:40 The norm](https://youtu.be/onxRHQlY-TI?t=280) · [5:11 Cosine similarity](https://youtu.be/onxRHQlY-TI?t=311) · [5:58 The scaling test](https://youtu.be/onxRHQlY-TI?t=358)

> **In plain words.** Each word is a short list of numbers: to compare two words, line the lists up, multiply the entries that sit in the same place, and add. Only places where both lists are nonzero add anything, so a pair with no such place scores exactly zero. Then divide by how long each arrow is, and you have the cosine of the angle between them.

<!--fig new:ep02-match-and-add | Multiply matching entries, then add. cat · mat has one nonzero product, so it is 1; cat · tired has none, so it is 0; cat · cat is 2, and its square root, √2 ≈ 1.41, is the norm of cat.-->

| Step | Work | Result |
|---|---|---|
| cat · mat | 1·1 + 1·0 + 0·0 | **1** |
| cat · tired | 1·0 + 1·0 + 0·1 | **0** |
| Norms | ‖cat‖ = √(cat · cat) = √2; ‖mat‖ = √1; ‖tired‖ = √1 | **≈ 1.41, 1, 1** |
| Cosine, cat and mat | 1 ÷ (√2 × 1) | **≈ 0.71**, so φ = 45° |
| Cosine, cat and tired | 0 ÷ (√2 × 1) | **0**, so φ = 90° |
| Scaling check, cat′ = (3, 3, 0) | cat′ · mat = 3·1 + 3·0 + 0·0 = 3; cos φ = 3 ÷ (3√2 × 1) | dot product **3**, cosine still **≈ 0.71** |

**What to notice:** every row starts with the same move, multiply matching entries and add; the norm rows then take a square root, and the cosine rows divide by the norms. Tired scores 0 with cat because no axis has a nonzero entry in both.

<!--fig new:ep02-shadow-plane | Both ways, in the plane of cat and mat. Sunlight drops straight down from cat's tip (dotted) and lands 1 along mat's line: that stretch from the origin is cat's shadow on mat, so cat · mat = 1 × ‖mat‖ = 1. Now drop mat's tip onto cat's line: mat's shadow on cat is 0.71, and 0.71 × ‖cat‖ (1.41) gives ≈ 1 again (exactly 1 before rounding).-->

<details class="deeper"><summary>Going deeper: the shadow, exactly</summary>

**The shadow, exactly.** The shadow of b on a is (a · b) ÷ ‖a‖, with a plus or minus sign for which way it falls, and the dot product is that shadow times ‖a‖ (3Blue1Brown, "Dot products and duality"; the sun picture is this series' own). It needs a ≠ 0. Cat's shadow on mat is 1 ÷ 1 = 1. Mat's shadow on cat is 1 ÷ 1.41 = 0.71, and 0.71 × ‖cat‖ = 0.71 × 1.41 ≈ 1 again (exactly 1 before rounding): drop either arrow onto the other and the dot product is the same.

</details>

**All of it in one table.**

| Word | Vector | ‖·‖ | · mat | cos with mat |
|---|---|---|---|---|
| cat | (1, 1, 0) | √2 ≈ 1.41 | 1 | 0.71 (45°) |
| mat | (1, 0, 0) | 1 | 1 | 1 |
| tired | (0, 0, 1) | 1 | 0 | 0 (90°) |
| cat′ | (3, 3, 0) | 3√2 ≈ 4.24 | 3 | 0.71 (unchanged) |

**What to notice:** cat and cat′ differ only in the two columns that carry length, ‖·‖ and · mat; the cosine column has divided length out, so it reads 0.71 for both.

<details class="deeper"><summary>Going deeper: angles without a picture</summary>

**Angles without a picture.** In three dimensions you can draw φ; in 768 you cannot draw the space, but the formula cos φ = a · b ÷ (‖a‖ ‖b‖) still gives the angle in the plane the two arrows span, and the geometric form a · b = ‖a‖ ‖b‖ cos φ is the same equation rearranged (Wyss-Gallifent, §11.3). The value runs from −1 to 1 and is undefined if either vector is all zeros, since that divides by 0. Cosine is the most popular way to compare two frequency vectors (Turney and Pantel, §4.4), and word2vec finds nearest words by it. [Episode 3](../Episode%2003%20-%20Matrices%20as%20Machines/) reuses the dot product: each entry of a matrix times a vector is one row dotted with that vector.

</details>

## Key terms

| Term | Meaning |
|---|---|
| Vector, a | An ordered list of numbers; also a point, or an arrow from the origin |
| Dimension, d | How many numbers the vector has (3 here; 768 in BERT and GPT-2) |
| Component, aᵢ | The i-th number in the list |
| Dot product, a · b | Σᵢ aᵢbᵢ: multiply matching entries, add. Equals ‖a‖ ‖b‖ cos φ |
| Norm, ‖a‖ | The vector's length, √(a · a) |
| Angle, φ | The angle between two vectors (θ is reserved for model parameters) |
| Cosine similarity, cos φ | a · b / (‖a‖ ‖b‖): between −1 and 1, independent of length |
| Projection | How far one vector reaches along another; the "shadow" in the sun picture |
| Distributional hypothesis | Words that occur in similar contexts tend to have similar meanings (Turney and Pantel's wording of the idea Harris proposed in 1954) |
| Vector offset | The analogy method: woman − man + king, then the word with the highest cosine |
| Rogue dimensions | A few coordinates so large that they dominate cosine similarity (Timkey and van Schijndel, 2021) |

<details class="deeper"><summary>Going deeper: the analogy test and its critics</summary>

**The analogy test.** To fill in "man is to woman as king is to ___", compute woman − man + king and return the word whose vector has the highest cosine with the result (Mikolov, Yih and Zweig, 2013). They report that king − man + woman gives "a vector very close to queen", yet even their 2013 RNN-based model answered "almost 40%" of 8,000 syntactic questions correctly. Linzen (2016) argues that the cosine-based test also rewards plain closeness to the target's neighbours, a neighbourhood structure he calls "largely irrelevant" to the analogy. Rogers, Drozd and Li (2017) report that the offset method "suffers from dependence on vector similarity". So read a hit as a pattern, not a law.

</details>

## Run the notebook

The [companion notebook](notebook.ipynb) builds the toy vectors in NumPy and reproduces every number in the episode, with an `assert` on each one. It needs no model download and runs in a few seconds.

| Step | What it shows | Matches the video |
|:--:|---|---|
| 1 | Dot products | cat · mat = 1, cat · tired = 0 |
| 2 | Norms | ‖cat‖ = √2 ≈ 1.41, ‖mat‖ = ‖tired‖ = 1 |
| 3 | Cosines and angles | 0.71 and 45°; 0 and 90° |
| 4 | The scaling check | cat′ · mat = 3; cos φ stays 0.71 |
| 5 | Check question | the answer, computed |
| 6 | Try your own | type any three vectors |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 02 - Numbers as Geometry Vectors/notebook.ipynb"
# PASS  Episode 02 - Numbers as Geometry Vectors/notebook.ipynb
```

## Try it

About 15 minutes.

1. Do the three dot products from the episode on paper, with no calculator, then check them against Step 1.
2. In the notebook, change one axis of cat (for example cat = (1, 0, 0.5)). Which numbers move, and which don't? The `assert` lines check the video's numbers, so after a change some cells stop with an `AssertionError`. That is expected: run the cells one at a time, and the printed values above the error are your new numbers.
3. Find two words you would call unrelated and give them vectors that still score a high cosine. It is easier than it should be; that is the lesson of the myth check.

## Check your understanding

1. What are the two ways to read the list (1, 1, 0)?
2. What does the sign of a dot product tell you?
3. Why does cosine similarity ignore the length of the vectors, and when would length still matter?
4. Which pair has the larger cosine, cat–mat or cat–tired? If cat becomes cat′ = (3, 3, 0), which changes: the dot product with mat, or the cosine?
5. What assumption does the king − man + woman method rest on?
6. Why can two random words have an almost perfect cosine in GPT-2's last layer?

<details><summary>Answers</summary>

1. As a point (one step along axis 1, one along axis 2, none along axis 3) and as an arrow from the origin to that point.
2. Positive: the vectors lean the same way. Zero: perpendicular. Negative: they point against each other.
3. The formula divides by ‖a‖ ‖b‖, so scaling either vector cancels out. Length matters whenever the raw dot product is the score, as in attention (Episode 22).
4. cat–mat (0.71 against 0). The dot product with mat changes from 1 to 3; the cosine stays at 0.71.
5. That every pair of words sharing a relation (male → female, say) is separated by roughly the same offset vector.
6. A small number of rogue dimensions, often one to three of 768, are so large that they dominate the cosine, so unrelated words look nearly identical (Timkey and van Schijndel, 2021).

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"Cat and tired feel related, so their angle is 0°."** An angle of 0° needs arrows that point the same way. cat = (1, 1, 0) and tired = (0, 0, 1) share no axis, so cat · tired = 0 and the angle is 90°. [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#words&m=2)
2. **"If cat gets longer, it matches mat better."** Only the dot product changes: with cat′ = (3, 3, 0) it goes from 1 to 3. The cosine keeps just the direction and stays at about 0.71. [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#words&m=4)
3. **"A cosine of 0.9996 means two words mean almost the same."** A cosine gets close to 1 whenever one big coordinate swamps the rest: x = (100, 1, −1) and y = (100, −1, 1) give 9,998 ÷ 10,002. A high score is a lead to check, not proof. [Try it](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#bend&m=6)

## Further reading

**Start here (beginner)**

- 3Blue1Brown, ["Dot products and duality"](https://www.3blue1brown.com/lessons/dot-products), *Essence of linear algebra* (2016).
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): see a token's vector inside GPT-2 small.

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), [chapter 2](https://www.deeplearningbook.org/contents/linear_algebra.html) (linear algebra: vectors, norms, the dot product).
- Jurafsky and Martin, [*Speech and Language Processing*, 3rd edition draft](https://web.stanford.edu/~jurafsky/slp3/): the chapter on vector semantics and embeddings (cosine similarity).

**The papers**

- Harris, "Distributional Structure", *Word* 10 (1954), [doi:10.1080/00437956.1954.11659520](https://doi.org/10.1080/00437956.1954.11659520).
- Mikolov, Yih and Zweig, ["Linguistic Regularities in Continuous Space Word Representations"](https://aclanthology.org/N13-1090/), NAACL 2013.
- Ethayarajh, ["How Contextual are Contextualized Word Representations?"](https://arxiv.org/abs/1909.00512), arXiv:1909.00512.
- Timkey and van Schijndel, ["All Bark and No Bite: Rogue Dimensions in Transformer Language Models Obscure Representational Quality"](https://arxiv.org/abs/2109.04404), arXiv:2109.04404.

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 2".

## Corrections

- Numbering: the video says attention comes in "episode seventeen". It is now Episode 22, and the training it says takes "the next ten episodes" now runs from Episode 7 to Episode 19. The [transcript](transcript/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors%20-%20transcript.txt) carries notes.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 2: Numbers as Geometry: Vectors. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/onxRHQlY-TI

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep02,
  author = {Espinoza, Mark D.},
  title  = {Episode 2: Numbers as Geometry: Vectors},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/onxRHQlY-TI}
}
```

</details>

---

**Previous:** [Episode 1, What an LLM Really Is](https://youtu.be/ZJ4BbrnXBRo) · [episode page](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/)

**Next:** [Episode 3, Matrices as Machines](https://youtu.be/RwVAxe58lqE) · [episode page](../Episode%2003%20-%20Matrices%20as%20Machines/). Stack the word vectors into a table, and the table becomes a machine.

[← Back to the course](../README.md)
