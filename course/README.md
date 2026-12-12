# Syllabus

**How Large Language Models Work: From Math to Transformers** is a free video course in 35 episodes and six parts. It starts with "what is an LLM?" and builds every piece from the math up, to a working transformer and how models are trained, scaled and evaluated.

[YouTube playlist](https://www.youtube.com/playlist?list=PLAw1yNagEJRM) · [series trailer](https://youtu.be/rXTCgq-qoJA) · [glossary and notation](../docs/glossary.md) · [start where you are](../docs/start-where-you-are.md) · [practice and playgrounds](../README.md#practice-and-play) · [en español](../es/README.md) · [back to the README](../README.md)

**Where things stand:** Episodes 1 to 13 are out, each with its own page, slides, transcript, research brief and notebook. The notebooks for Episodes 14–20 are ready ahead of their videos. Episodes 21–35 are planned.

## How every episode works

- **Plain words first, with a picture you already know.** Then a **Math Lab** works through the derivation for anyone who wants it.
- **One running sentence**, "The cat sat on the mat because it was tired.", is tokenized, embedded, attended over and generated from across the whole series.
- **A companion notebook** reproduces every number on screen, with an `assert` on each one.
- **A research brief** lists the sources behind every claim.
- **Notation is fixed once and kept.** A symbol introduced in one episode means the same thing in every later one. The [glossary](../docs/glossary.md) lists every symbol and key term so far.

## By the end of the series you can

1. Explain what an LLM computes, in words and as an equation, and how text is generated from it.
2. Do the math the transformer is built on: vectors, matrices, probability, entropy and the chain rule of calculus.
3. Train a small network end to end and explain each step: loss, gradients, backpropagation and the optimizer.
4. Explain tokenization, embeddings, attention and the transformer block, and build a tiny GPT.
5. Describe how real models are pretrained, scaled, post-trained and evaluated, and where they fail.

## Who it's for

Curious learners, students and professionals who want to understand LLMs past the buzzwords. High-school algebra is enough to start; every other piece of math is built in the series. The notebooks need no install in Colab.

## Episodes

Click a title for the episode page. The video lengths are on each page and in the [README course table](../README.md#course).

| # | Part | Episode | Notebook | Video |
|:--:|:--:|---|---|---|
| 1 | I | **[What an LLM Really Is](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/)**<br><sub>The model as a function from the text so far to a probability for every next token; generation as a loop; how the dials get set; three claims checked</sub> | [notebook](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) | [video](https://youtu.be/ZJ4BbrnXBRo) |
| 2 | I | **[Numbers as Geometry: Vectors](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/)**<br><sub>Words as lists of numbers; dot product, length, cosine similarity</sub> | [notebook](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) | [video](https://youtu.be/onxRHQlY-TI) |
| 3 | I | **[Matrices as Machines](../Episode%2003%20-%20Matrices%20as%20Machines/)**<br><sub>A matrix as a machine that maps vectors; weights and biases</sub> | [notebook](../Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) | [video](https://youtu.be/RwVAxe58lqE) |
| 4 | I | **[Probability, Entropy and Perplexity](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/)**<br><sub>Distributions, softmax, surprise, cross-entropy and perplexity</sub> | [notebook](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/notebook.ipynb) | [video](https://youtu.be/WAzPH6pRwUc) |
| 5 | I | **[Calculus for Learning, Part 1: Derivatives and the Chain Rule](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/)**<br><sub>The derivative as a slope, the power rule proved, the calculus chain rule and the quotient rule through softmax</sub> | [notebook](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) | [video](https://youtu.be/gYxNFd3bLk8) |
| 6 | I | **[Calculus for Learning, Part 2: The Gradient and the Step](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/)**<br><sub>Partial derivatives, the gradient, steepest ascent, and the step size limit set by curvature</sub> | [notebook](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) | [video](https://youtu.be/5emurxC67Mw) |
| 7 | II | **[What Learning Means, Part 1: The Loss, by Hand](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/)**<br><sub>Parameters, training and inference; mean squared error and cross-entropy by hand; the loss as a mean, and perplexity</sub> | [notebook](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb) | [video](https://youtu.be/ia7aFhn_20k) |
| 8 | II | **[What Learning Means, Part 2: Maximum Likelihood, by Hand](../Episode%2008%20-%20Maximum%20Likelihood/)**<br><sub>Why these two losses: the likelihood, its log and mean, the Gaussian case, and when a low training loss is not enough</sub> | [notebook](../Episode%2008%20-%20Maximum%20Likelihood/notebook.ipynb) | [video](https://youtu.be/u1bSbpKfF6g) |
| 9 | II | **[Gradient Descent, Part 1: The Learning Rate, by Hand](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/)**<br><sub>The update rule, the factor 1 − 2ηκ, which learning rates settle, bounce or blow up, and why the steepest direction sets the limit</sub> | [notebook](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/notebook.ipynb) | [video](https://youtu.be/9H0EDfR4wFo) |
| 10 | II | **[Gradient Descent, Part 2: Mean vs Sum, and Mini-batches](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/)**<br><sub>The gradient one dot at a time, why the same η settles on a mean and explodes on a sum, and mini-batches: unbiased, with noise that falls like 1/batch size</sub> | [notebook](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb) | [video](https://youtu.be/775cpR2pelw) |
| 11 | II | **[Where Gradient Descent Gets Stuck](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/)**<br><sub>Slope zero is not always the bottom: the saddle, the flat stretch, two valleys where the start decides the ending, what mini-batch noise does, and the myth that gradient descent always reaches the best answer</sub> | [notebook](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb) | [video](https://youtu.be/eEh0VeqEbX4) |
| 12 | II | **[Momentum, by Hand](../Episode%2012%20-%20Momentum%2C%20by%20Hand/)**<br><sub>The momentum rule in two lines, a ball that keeps part of its last step: where its speed levels off on the flat stretch, why it overshoots a valley, how it calms the steep knob of the stretched bowl and speeds up the gentle one, and what it can't do on the saddle and the two valleys</sub> | [notebook](../Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb) | [video](https://youtu.be/NdmZ15SWEsU) |
| 13 | II | **[Generalization: Overfitting, Validation, Regularization](../Episode%2013%20-%20Generalization/)**<br><sub>Why a low training loss, on its own, proves very little: the held-out loss by hand, a curve with a perfect training score that loses on a new dot, underfitting and overfitting, the training, validation and test sets, early stopping, and a charge on big knobs (weight decay)</sub> | [notebook](../Episode%2013%20-%20Generalization/notebook.ipynb) | [video](https://youtu.be/PQ_nZeg30SM) |
| 14 | II | **Turning Text into Training Examples**<br><sub>How one page of text becomes many next-token questions</sub> | [notebook](../notebooks/Episode%2014%20-%20Training%20Examples.ipynb) | video in production |
| 15 | II | **Tokens and Embeddings**<br><sub>Byte-pair encoding and the embedding table</sub> | [notebook](../notebooks/Episode%2015%20-%20Tokens%20and%20Embeddings.ipynb) | video in production |
| 16 | III | **The Artificial Neuron and Activation Functions**<br><sub>Weighted sums, biases and the bend (ReLU, GELU) that makes depth useful</sub> | [notebook](../notebooks/Episode%2016%20-%20Neuron%20and%20Activations.ipynb) | video in production |
| 17 | III | **Deep Networks and Backpropagation**<br><sub>Layers, and how blame flows backward through them</sub> | [notebook](../notebooks/Episode%2017%20-%20Backpropagation.ipynb) | video in production |
| 18 | III | **Training a Network End to End**<br><sub>Putting the pieces together: data, forward pass, loss, gradients, optimizer</sub> | [notebook](../notebooks/Episode%2018%20-%20Training%20End%20to%20End.ipynb) | video in production |
| 19 | III | **What Networks Learn: Representations**<br><sub>Probing what the hidden layers encode</sub> | [notebook](../notebooks/Episode%2019%20-%20Representations.ipynb) | video in production |
| 20 | IV | **Before Transformers: Counting Words**<br><sub>N-gram models, smoothing and what counting can and cannot do</sub> | [notebook](../notebooks/Episode%2020%20-%20Counting%20Words.ipynb) | video in production |
| 21–27 | IV | **The Transformer**<br><sub>Recurrent networks, attention, the transformer block, sampling and temperature, and building a tiny GPT</sub> | with each episode | planned |
| 28–31 | V | **Building and Scaling a Model**<br><sub>Pretraining, scaling laws, training at scale, and post-training (instruction tuning, human feedback, reasoning RL)</sub> | with each episode | planned |
| 32–35 | VI | **Beyond the Basics**<br><sub>New architectures, LLM systems, how LLMs fail (memorization included), and evaluation and governance</sub> | with each episode | planned |

Episode topics and order after Episode 20 may change during production. The notebooks for Episodes 14–20 are published ahead of the videos; their numbers match the episode research, and the videos will follow.

**If you saw an earlier version of this syllabus,** the numbers have moved. Four topics grew so that every step could be worked by hand, and each split pushed the later episodes up:

- Calculus for Learning became two episodes (5 and 6).
- What Learning Means became two episodes (7 and 8).
- Gradient Descent became three episodes (9, 10 and 11).
- Momentum, first planned as part of Episode 11, got an episode of its own (12).

The course is now 35 episodes, and the numbers on this page are the current ones.

## The six parts

| Part | Title | Episodes |
|:--:|---|---|
| I | Foundations | 1–6: what an LLM is, vectors, matrices, probability, calculus in two parts |
| II | How Machines Learn | 7–15: loss and maximum likelihood in two parts, gradient descent in three episodes, momentum, generalization, training examples, tokens and embeddings |
| III | Neural Networks | 16–19: neurons, backpropagation, training, representations |
| IV | The Transformer | 20–27: n-grams, RNNs, attention, the transformer block, building a tiny GPT |
| V | Building and Scaling a Model | 28–31: pretraining, scaling laws, training at scale, post-training |
| VI | Beyond the Basics | 32–35: new architectures, LLM systems, how LLMs fail, evaluation and governance |
