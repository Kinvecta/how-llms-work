# Episode 3 · Matrices as Machines

[![Watch on YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/RwVAxe58lqE) [![Open in Colab](https://img.shields.io/badge/open-Colab%20notebook-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) [![Open in Kaggle](https://img.shields.io/badge/open-Kaggle-20BEFF?logo=kaggle&logoColor=white)](https://kaggle.com/kernels/welcome?src=https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) [![Download notebook](https://img.shields.io/badge/download-.ipynb-lightgrey)](https://raw.githubusercontent.com/Kinvecta/how-llms-work/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](slides.pdf) [![Research brief](https://img.shields.io/badge/read-brief-blue)](research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](transcript/Episode%2003%20-%20Matrices%20as%20Machines%20-%20transcript.txt) [![Captions (WebVTT)](https://img.shields.io/badge/read-captions%20%28WebVTT%29-lightgrey)](transcript/captions-en.vtt)

<a href="https://youtu.be/RwVAxe58lqE"><img src="thumbnail.png" width="560" alt="Watch Episode 3: Matrices as Machines"></a>

**Practice and review:** [Worksheet](worksheet.md) (pencil and paper, with answers) · [Episode on one page](summary.md)

**Play with it:** [open the Episode 3 playground](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html): three scenes, *The grid machine*, *The layer* and *Products and stacks*. Missions to predict and check, the math worked live as you drag, and it works on a phone.

<a href="https://kinvecta.github.io/how-llms-work/episodes/03/playground.html"><img src="playground.jpg" width="560" alt="The Episode 3 playground: The grid machine · The layer · Products and stacks"></a>

**En español:** [video en español](https://youtu.be/xzxNgb1iA9s) · [página del episodio en español](../es/Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/)

**Length:** 15:11 · **Part I:** Foundations · **Math:** one product rule, one layer formula · **Code:** NumPy only, runs anywhere

Four numbers, arranged in a square, move every point in the plane at once. Lines stay lines, the origin stays put. That square is a matrix, and every layer of every transformer is one: numbers in, transformed numbers out, by a rule written as a grid. Episode 3 multiplies matrices by hand, entry by entry, learns the shape rule that says when a product even exists, writes the one line every neural network is built from, and shows why two linear layers with nothing between them collapse into one.

## Before you watch

> **You will need:** [Episode 2](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/) (the dot product: multiply matching entries and add). Not sure? Take the ten-minute check in [Start where you are](../docs/start-where-you-are.md).

## Chapters

Chapters with a **Try it** link match a mission in the [playground](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html); the link opens that mission.

<details>
<summary>Jump to a part of the video (23 chapters)</summary>

- [0:00](https://youtu.be/RwVAxe58lqE?t=0) Intro, then: four numbers move every point
- [0:32](https://youtu.be/RwVAxe58lqE?t=32) A matrix is a machine
- [0:55](https://youtu.be/RwVAxe58lqE?t=55) Four parts
- [1:29](https://youtu.be/RwVAxe58lqE?t=89) Lines stay lines: the column picture · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=2)
- [1:59](https://youtu.be/RwVAxe58lqE?t=119) Matrix × vector, two ways · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=1)
- [2:30](https://youtu.be/RwVAxe58lqE?t=150) What a matrix can't do · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=3)
- [3:01](https://youtu.be/RwVAxe58lqE?t=181) The matrix product and the shape rule
- [3:32](https://youtu.be/RwVAxe58lqE?t=212) By hand: all four entries of AB · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=1)
- [5:09](https://youtu.be/RwVAxe58lqE?t=309) Three shape checks · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=3)
- [5:46](https://youtu.be/RwVAxe58lqE?t=346) Composition, right to left · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=7)
- [6:14](https://youtu.be/RwVAxe58lqE?t=374) The linear layer: h = Wu + β · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=1)
- [6:47](https://youtu.be/RwVAxe58lqE?t=407) W bends the grid, β moves it · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=4)
- [7:22](https://youtu.be/RwVAxe58lqE?t=442) The mixing board · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=3)
- [8:02](https://youtu.be/RwVAxe58lqE?t=482) Math Lab: apply W, then add the bias
- [9:11](https://youtu.be/RwVAxe58lqE?t=551) Stack the sentence as rows · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=6)
- [9:53](https://youtu.be/RwVAxe58lqE?t=593) U Wᵀ, row one by hand
- [10:40](https://youtu.be/RwVAxe58lqE?t=640) The whole sentence in one product
- [11:15](https://youtu.be/RwVAxe58lqE?t=675) Two layers, one matrix · [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=5)
- [11:56](https://youtu.be/RwVAxe58lqE?t=716) Myth check: more linear layers, more power?
- [12:56](https://youtu.be/RwVAxe58lqE?t=776) Recap
- [13:24](https://youtu.be/RwVAxe58lqE?t=804) One question, and the answer
- [14:12](https://youtu.be/RwVAxe58lqE?t=852) Try this week
- [14:42](https://youtu.be/RwVAxe58lqE?t=882) Next: probability, entropy, perplexity

</details>

<sub>Timestamps follow the video's chapter list.</sub>

## What you'll learn

- What makes a transformation linear: lines stay lines, the origin stays fixed, and the columns say where the basis arrows land
- Matrix × vector, two ways: scale the columns and add, or one dot product per output
- The product (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ, worked by hand for all four entries of a 2×2 result
- The shape rule (m×k)(k×r) = m×r, and why AB ≠ BA
- The linear layer h = Wu + β, why the bias makes it affine, and the mixing-board picture
- Stacking tokens as rows: U Wᵀ + β, one product for the whole sentence
- Why a stack of linear layers is still one linear map (Goodfellow, Bengio and Courville, §6.1)

## Key ideas

> **In plain words.** Think of a matrix as a mixing board: numbers go in on the input strips, every output is a weighted mix of them, and the dials are the matrix. Feed it a whole grid of points and it bends the grid in one go. A layer also has a trim knob on each output, the bias, that slides the result over by a fixed amount.

<!--fig new:ep03-column-picture | The three columns of the toy layer's W = [[1, 0, 0], [0, 2, 1]] drawn in the output plane: c₁ = (1, 0), c₂ = (0, 2), c₃ = (0, 1); c₃ lies along c₂, so the two arrows are drawn a hair apart. For cat = (1, 1, 0), W cat is one c₁ plus one c₂ plus none of c₃: (1, 0) + (0, 2) = (1, 2).-->

- A matrix is a rule that moves every vector at once. Its columns are where the basis arrows land, so the columns tell you everything.
- Matrix × vector is the columns scaled by the vector's coordinates and added; equivalently, each output component is one dot product (row i of W · u).
- A product exists only when the inner sizes match, and the result takes the outer sizes. Every entry of AB is one dot product: row i of A · column j of B.
- Multiplying matrices is composition, right to left: ABu applies B first. Order changes the result.
- A linear map can change dimension (3 numbers in, 2 out) but can never shift. The bias β does the shifting, which makes the layer affine.
- Stack the token vectors as the rows of U and the whole sentence goes through the layer in one product, U Wᵀ + β.
- Two linear layers back to back are one: W′(Wu + β) = (W′W)u + W′β. The power of depth comes from the nonlinearity between layers (Episode 16).

## Worked by hand

**The product AB.** A = [[1, 0, 1], [0, 2, 0]] (2×3) and B = [[1, 0], [0, 1], [1, 1]] (3×2), so AB is 2×2.

Watch this part: [3:32 By hand: all four entries of AB](https://youtu.be/RwVAxe58lqE?t=212)

> **In plain words.** To fill in one box of the answer, take one row of A and one column of B, multiply them pair by pair and add. The answer has one box for every row of A and column of B, so here 2 × 2 = 4 boxes, and each box is its own small dot product, the same move as Episode 2.

| Entry | Row of A · column of B | Sum |
|---|---|---|
| (1, 1) | 1·1 + 0·0 + 1·1 | **2** |
| (1, 2) | 1·0 + 0·1 + 1·1 | **1** |
| (2, 1) | 0·1 + 2·0 + 0·1 | **0** |
| (2, 2) | 0·0 + 2·1 + 0·1 | **2** |

AB = [[2, 1], [0, 2]]. Four dot products, four entries.

**What to notice:** the zeros in A switch rows of B off. Row 1 of A, (1, 0, 1), skips B's middle row and adds the other two, (1, 0) + (1, 1) = (2, 1). Row 2, (0, 2, 0), uses only the middle row, doubled: 2 × (0, 1) = (0, 2).

<details class="deeper"><summary>Going deeper: one product, three readings</summary>

**One product, three readings.** Entry by entry is the definition, (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ (Goodfellow, Bengio and Courville, §2.2). It also reads by columns: column j of AB is A applied to column j of B, so column 1 is A(1, 0, 1) = (2, 0) and column 2 is A(0, 1, 1) = (1, 2). And by rows: row i of AB is a mix of the rows of B, as in the note above. Unlike multiplying numbers, it is not commutative: AB and BA can differ, and one may not exist (§2.2). [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) multiplies a matrix by a vector again in its 'exact step limit' box, where a curvature matrix acts on the gradient.

</details>

**The shape rule, three checks.** (2×3)(3×2) gives 2×2. (3×2)(2×3) gives 3×3. (2×3)(2×3) is undefined, because the inner sizes differ.

Watch this part: [5:09 Three shape checks](https://youtu.be/RwVAxe58lqE?t=309)

> **In plain words.** Think of plugs and sockets. In a product, the right-hand matrix acts first and hands out as many numbers as it has rows; the left-hand matrix takes in as many numbers as it has columns. The two machines can only be chained when those counts are equal, and the chained machine takes in what the right one takes in and hands out what the left one hands out.

**The toy layer.** W = [[1, 0, 0], [0, 2, 1]], β = (0, 1), inputs from Episode 2 (hand-built teaching values). Each output is a row of W dotted with the input. For cat: (1·1 + 0·1 + 0·0, 0·1 + 2·1 + 1·0) = (1, 2).

Watch this part: [8:02 Math Lab: apply W, then add the bias](https://youtu.be/RwVAxe58lqE?t=482)

> **In plain words.** This is the mixing board: three input strips and two output buses. Each bus mixes the strips with its own dial settings, which is one row of W, then a trim knob adds the bias. The video labels the strips cat, mat and tired; strictly, each strip carries one of the three numbers of a word's vector, and the words pass through one at a time.

| Word | u | W u | W u + β |
|---|---|---|---|
| cat | (1, 1, 0) | (1, 2) | (1, 3) |
| mat | (1, 0, 0) | (1, 0) | (1, 1) |
| tired | (0, 0, 1) | (0, 1) | (0, 2) |

**What to notice:** W decides where the three words land relative to one another, and the bias then lifts all of them by the same (0, 1).

<!--fig new:ep03-toy-shift | Where the toy layer puts the three words. Open circles are W u: cat (1, 2), mat (1, 0), tired (0, 1). Filled dots are W u + β, each lifted by β = (0, 1): cat (1, 3), mat (1, 1), tired (0, 2).-->

<details class="deeper"><summary>Going deeper: linear versus affine</summary>

**Linear versus affine.** A linear map has to send the origin to the origin: this is the "origin stays fixed" test (3Blue1Brown, "Linear transformations and matrices"). The layer sends the zero input to β = (0, 1), so strictly it is affine, the word Goodfellow, Bengio and Courville use (§6.3). A trick folds the shift into one matrix: put β beside W as an extra column and append a 1 to the input, and the product is Wu + β. For cat, [[1, 0, 0, 0], [0, 2, 1, 1]] times (1, 1, 0, 1) is (1, 3), the table's answer. The bigger matrix is still linear: it sends (0, 0, 0, 0) to (0, 0). The shift rides on the extra input, which is always 1.

</details>

**Batched.** U Wᵀ with Wᵀ = [[1, 0], [0, 2], [0, 1]] gives the W u column in one product. Row 1 by hand: cat · column 1 = 1·1 + 1·0 + 0·0 = 1, and cat · column 2 = 1·0 + 1·2 + 0·1 = 2, so row 1 is (1, 2).

Watch this part: [9:53 U Wᵀ, row one by hand](https://youtu.be/RwVAxe58lqE?t=593)

> **In plain words.** Instead of walking the words through the layer one at a time, stack them as the rows of one grid and send the whole grid through at once. One product does every row's dot products together, so row i of the answer is W u for word i, the W u column of the table above; add β to every row for the layer's output.

<!--fig new:ep03-batched-rows | The whole sentence in one product. U bottom left, Wᵀ above, U Wᵀ where U's rows meet Wᵀ's columns. U has one word per row; U Wᵀ has one row of W u per word, (1, 2), (1, 0), (0, 1); adding β = (0, 1) to every row gives (1, 3), (1, 1), (0, 2). Row 1, cat, is highlighted.-->

<details class="deeper"><summary>Going deeper: rows or columns?</summary>

**Rows or columns?** This series writes h = Wu + β with u as a column, so W is d_out × d. Stacking words as rows gives U Wᵀ + β, and row i of U Wᵀ is (W uᵢ)ᵀ by the definition of the transpose (Goodfellow, Bengio and Courville, Eq. 2.3). Other sources differ without disagreeing. Goodfellow et al. write z = Wᵀx + b (§6.3), so their W is this series' W transposed. The MIT 6.390 notes stack tokens as rows (§9.4.1) and use both bookkeepings: a column times their Wᵀ (§9.3), a row times their W (§9.4.2). Their W, like Goodfellow's, is this series' W transposed; both give the same map. Check which convention a paper uses before you compare shapes.

</details>

**Two layers collapse.** Second layer W′ = [1, 1]: W′(W cat) = W′(1, 2) = 3. The single matrix W′W = [1, 2, 1] gives [1, 2, 1] · (1, 1, 0) = 3, the same answer.

Watch this part: [11:15 Two layers, one matrix](https://youtu.be/RwVAxe58lqE?t=675)

> **In plain words.** Two machines bolted together are still one machine: multiply their dials first and one machine makes the whole trip. Check question 6 asks why.

<!--fig new:ep03-collapse-routes | Two routes from cat to 3. Top: W (2 × 3) takes (1, 1, 0) to (1, 2), then W′ = [1, 1] (1 × 2) takes that to 3. Bottom: the single matrix W′W = [1, 2, 1] (1 × 3) goes from cat to 3 in one step.-->

<details class="deeper"><summary>Going deeper: what breaks the collapse</summary>

**What breaks the collapse.** It holds for any number of layers that are only matrices and biases: the stack is always one matrix plus one bias. Put a nonlinearity ψ between two layers, applied entry by entry, and in general no single matrix and bias reproduce the stack: a hidden layer is an affine step followed by ψ (Goodfellow, Bengio and Courville, §6.3). Their argument is that if the layers were linear, "the feedforward network as a whole would remain a linear function of its input" (§6.1). Linear layers still do real work, such as changing dimension. Nor is every step in a transformer a matrix product: attention applies a softmax to each row of its score matrix (MIT 6.390, §9.4.1). Episode 16 develops ψ.

</details>

## Key terms

| Term | Meaning |
|---|---|
| Matrix | A grid of numbers read as a rule that moves vectors; shape = rows × columns |
| Linear transformation | Lines stay lines and the origin stays fixed |
| Column picture | Column j of a matrix is where the j-th basis arrow lands |
| Matrix product, AB | (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ: row i of A · column j of B; defined only when A's columns = B's rows |
| Shape rule | (m×k)(k×r) = m×r |
| Composition | ABu = A(Bu): the right-hand matrix acts first |
| Linear layer | h = Wu + β; u has d numbers, W is d_out × d, β and h have d_out numbers |
| Bias, β | The vector added to every output; it shifts, which a linear map alone cannot |
| Affine | Linear plus a shift; the honest word for a layer with a bias |
| Transpose, Aᵀ | Rows become columns: (Aᵀ)ᵢⱼ = Aⱼᵢ |
| Batched layer | U Wᵀ + β, one row per token; shape (n×d)(d×d_out) = n×d_out |

## Run the notebook

The [companion notebook](notebook.ipynb) builds the toy matrices in NumPy and reproduces every number in the episode, with an `assert` on each one. No model download; it runs in seconds.

| Step | What it shows | Matches the video |
|:--:|---|---|
| 1 | The column picture: W u as scaled columns | same as row-by-row dot products |
| 2 | Apply W to each word | cat (1, 2), mat (1, 0), tired (0, 1) |
| 3 | Add the bias | (1, 3), (1, 1), (0, 2) |
| 4 | The batched form U Wᵀ | rows (1, 2), (1, 0), (0, 1); + β |
| 5 | The shape rule and one entry by hand | AB is 2×2; (AB)₁₂ = 1 |
| 6 | Two linear layers collapse | W′(W cat) = 3 = (W′W) · cat |
| 7 | Check question | your answer, checked |

Or run it locally:

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 03 - Matrices as Machines/notebook.ipynb"
# PASS  Episode 03 - Matrices as Machines/notebook.ipynb
```

## Try it

About 15 minutes.

1. Write a 2×3 and a 3×2 matrix of your own and multiply them both ways. Check the shapes before the numbers: one order gives 2×2, the other 3×3.
2. In the notebook, change one dial in W and watch which outputs move, and which don't. The `assert` lines check the video's numbers, so after a change some cells stop with an `AssertionError`. That is expected: run the cells one at a time, and the printed values above the error are your new numbers.
3. Build your own collapse: pick a W′, compute W′W, and confirm on cat that the two-step and one-step answers agree.

## Check your understanding

1. What do the columns of a matrix tell you?
2. When does AB exist, and what shape is it?
3. Why is ABu not the same as BAu?
4. A layer takes 3-number inputs and returns 2-number outputs. What shape is W? If 10 token vectors are stacked as rows, what shape is the batched output?
5. What does β do that W cannot?
6. Two linear layers sit back to back with no nonlinearity between them. Why does one matrix do the same job?

<details><summary>Answers</summary>

1. Where the basis arrows land. Column j is the image of the j-th basis vector, so every point's image is a weighted mix of the columns.
2. When A's column count equals B's row count (inner sizes match). The result takes the outer sizes: (m×k)(k×r) = m×r.
3. A product is composition, right to left: ABu applies B first, BAu applies A first. Different order, different result, and one of them may not even be defined.
4. W is 2×3 (d_out × d). The batched output is 10×2.
5. Shift. A linear map keeps the origin fixed; β adds the same vector to every output and moves the whole picture.
6. Their matrices multiply into one: W′(Wu + β) = (W′W)u + W′β, by distributivity and associativity. The stack computes the same map as a single layer.

</details>

## Common misconceptions

Three wrong turns the playground catches most often, each with the right idea.

1. **"A matrix can move the origin."** Wu with u = (0, 0) is always (0, 0): both weights are 0. Only the bias β can slide the picture. [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=3)
2. **"Doing D then S is the same as doing S then D."** Order matters. With D doubling the first number and S swapping the two, u = (3, 5) gives SD u = (5, 6) but DS u = (10, 3). [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=7)
3. **"3 numbers in, 2 out, so W is 3×2."** Shape is rows × columns, and rows count the outputs: W is 2×3 (d_out × d). [Try it](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=2)

## Further reading

**Start here (beginner)**

- 3Blue1Brown, ["Linear transformations and matrices"](https://www.3blue1brown.com/lessons/linear-transformations) and ["Matrix multiplication as composition"](https://www.3blue1brown.com/lessons/matrix-multiplication), *Essence of linear algebra* (2016).
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): matrix products inside GPT-2 small.

**Go deeper (intermediate)**

- Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), [chapter 2](https://www.deeplearningbook.org/contents/linear_algebra.html) (linear algebra) and §6.1 in [chapter 6](https://www.deeplearningbook.org/contents/mlp.html) (why networks need nonlinearity).
- MIT, [Introduction to Machine Learning](https://introml.mit.edu/) notes, "Transformers", §9.4 (the row convention).

Every source behind this episode is in the [research brief](research-brief.md).

## Discuss

Questions, your answers to the checks, or a mistake you think you found? Post in the [course discussions](https://github.com/Kinvecta/how-llms-work/discussions) and start the title with "Episode 3".

## Corrections

- Numbering: the video says the nonlinear bend between layers is "episode eleven". It is now Episode 16, The Artificial Neuron and Activation Functions. The [transcript](transcript/Episode%2003%20-%20Matrices%20as%20Machines%20-%20transcript.txt) carries a note.

Found a mistake? [Report it](https://github.com/Kinvecta/how-llms-work/issues/new?template=content-error.yml).

## Cite this episode

> Espinoza, M. D. (2026). Episode 3: Matrices as Machines. *How Large Language Models Work: From Math to Transformers*. Kinvecta. https://youtu.be/RwVAxe58lqE

<details><summary>BibTeX</summary>

```bibtex
@misc{espinoza2026llm_ep03,
  author = {Espinoza, Mark D.},
  title  = {Episode 3: Matrices as Machines},
  series = {How Large Language Models Work: From Math to Transformers},
  publisher = {Kinvecta},
  year   = {2026},
  url    = {https://youtu.be/RwVAxe58lqE}
}
```

</details>

---

**Previous:** [Episode 2, Numbers as Geometry: Vectors](https://youtu.be/onxRHQlY-TI) · [episode page](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/)

**Next:** [Episode 4, Probability, Entropy and Perplexity](https://youtu.be/WAzPH6pRwUc) · [episode page](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/). The layer hands us numbers, softmax turns them into probabilities, and we measure how surprised a model is.

[← Back to the course](../README.md)
