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

## Watch the episodes

One card per published episode: the thumbnail, what it covers and the idea to keep. Watch in order in the [YouTube playlist](https://www.youtube.com/playlist?list=PLAw1yNagEJRM); new episodes are added as they are released.

<table>
<tr>
<td width="40%"><a href="https://youtu.be/ZJ4BbrnXBRo"><img src="../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/thumbnail.png" width="100%" alt="Watch Episode 1: What an LLM Really Is"></a></td>
<td width="60%" valign="top">
<b><a href="https://youtu.be/ZJ4BbrnXBRo">Episode 1 · What an LLM Really Is</a></b><br>
<sub><b>Length:</b> 12:20 · <b>Part I:</b> Foundations · <a href="../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/">Materials&nbsp;→</a></sub>
<p>I gave a small language model five words, "The cat sat on the", and it returned a probability for every possible next token. "Mat" came in at rank 31. We open the box: learned parameters, the one function an LLM computes, the loop that turns a distribution into text, how the dials get set, and what the evidence says about memorization, internal representations and understanding.</p>
<p><b>The idea to keep:</b> <i>An LLM is a function from the text so far to a probability for every next token. Prediction is the objective; capability is what the objective rewards.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/onxRHQlY-TI"><img src="../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/thumbnail.png" width="100%" alt="Watch Episode 2: Numbers as Geometry: Vectors"></a></td>
<td valign="top">
<b><a href="https://youtu.be/onxRHQlY-TI">Episode 2 · Numbers as Geometry: Vectors</a></b><br>
<sub><b>Length:</b> 13:05 · <b>Part I:</b> Foundations · <a href="../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/">Materials&nbsp;→</a></sub>
<p>Three words: cat, mat, tired. Which two are more alike? A model can't look it up; it has a list of numbers for every word and one calculation. We do that calculation by hand: the dot product, the norm, cosine similarity and the scaling test that shows why we divide, then the two places it misleads you, the king − man + woman result and the "close means similar" myth.</p>
<p><b>The idea to keep:</b> <i>Cosine similarity keeps direction and drops length. It is a measuring stick, and a few large coordinates can bend it.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/RwVAxe58lqE"><img src="../Episode%2003%20-%20Matrices%20as%20Machines/thumbnail.png" width="100%" alt="Watch Episode 3: Matrices as Machines"></a></td>
<td valign="top">
<b><a href="https://youtu.be/RwVAxe58lqE">Episode 3 · Matrices as Machines</a></b><br>
<sub><b>Length:</b> 15:11 · <b>Part I:</b> Foundations · <a href="../Episode%2003%20-%20Matrices%20as%20Machines/">Materials&nbsp;→</a></sub>
<p>Four numbers in a square move every point in the plane at once; lines stay lines and the origin stays put. That square is a matrix, and every layer of every transformer is one. We multiply matrices by hand, all four entries, learn the shape rule, write h = Wu + β, push a whole sentence through a layer in one product, and watch two linear layers collapse into one.</p>
<p><b>The idea to keep:</b> <i>A matrix is a rule that moves vectors; its columns say where the basis arrows land. A stack of linear maps is still one linear map.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/WAzPH6pRwUc"><img src="../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/thumbnail.png" width="100%" alt="Watch Episode 4: Probability, Entropy and Perplexity"></a></td>
<td valign="top">
<b><a href="https://youtu.be/WAzPH6pRwUc">Episode 4 · Probability, Entropy and Perplexity</a></b><br>
<sub><b>Length:</b> 18:33 · <b>Part I:</b> Foundations · <a href="../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/">Materials&nbsp;→</a> · <a href="https://youtu.be/0p3KPutSE9c">48&nbsp;s Short</a></sub>
<p>Two models finish "The cat sat on the…": one hedges, one is 97% sure. Which is more sure, and by how much? We turn that into a number, by hand: the chain rule with GPT-2's real probabilities, softmax with every exponential written out, entropy term by term for three models, and perplexity for one token, two tokens and a whole sentence (48). Then the myth: 97% sure can still mean a perplexity of 100.</p>
<p><b>The idea to keep:</b> <i>Entropy measures how spread out a prediction is; perplexity measures how surprised the model was by what actually happened. Confident is not correct.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/gYxNFd3bLk8"><img src="../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/thumbnail.png" width="100%" alt="Watch Episode 5: Derivatives and the Chain Rule"></a></td>
<td valign="top">
<b><a href="https://youtu.be/gYxNFd3bLk8">Episode 5 · Calculus for Learning, Part 1: Derivatives and the Chain Rule</a></b><br>
<sub><b>Length:</b> 13:09 · <b>Part I:</b> Foundations · <a href="../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/">Materials&nbsp;→</a> · <a href="https://youtu.be/VlrSOMDDYk0">41&nbsp;s Short</a></sub>
<p>A hiker in fog can only feel the slope under her boots, and that is how a model learns. We find a slope the slow way (7, 6.1, 6.01), prove in three lines why z² has slope 2z, then run the calculus chain rule through a real softmax, with the quotient rule written out term by term: p(1 − p) = 0.21, and mat's surprisal falls at −0.70 per unit of score.</p>
<p><b>The idea to keep:</b> <i>A derivative is a rate of change at one point; the chain rule multiplies the effects along a chain. The slope is a local guide, not a promise for big steps.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/5emurxC67Mw"><img src="../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/thumbnail.png" width="100%" alt="Watch Episode 6: The Gradient and the Step"></a></td>
<td valign="top">
<b><a href="https://youtu.be/5emurxC67Mw">Episode 6 · Calculus for Learning, Part 2: The Gradient and the Step</a></b><br>
<sub><b>Length:</b> 11:31 · <b>Part I:</b> Foundations · <a href="../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/">Materials&nbsp;→</a> · <a href="https://youtu.be/QMFLrOGVr0o">47&nbsp;s Short</a></sub>
<p>One step straight downhill, and you land at height 19, higher than you started. We build a gradient by hand, test slopes in three directions to see why it points steepest uphill, take a small step (3 → 1.36) and a greedy one (3 → 19), and derive 3 − 20η + 36η² to find the limit (0.556) and the best step (0.278). Then the myth: the gradient does not point to the bottom.</p>
<p><b>The idea to keep:</b> <i>The gradient tells you which way is down from here, not where the bottom is, and a step only goes down if it is small compared with the curvature.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/ia7aFhn_20k"><img src="../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/thumbnail.png" width="100%" alt="Watch Episode 7: The Loss, by Hand"></a></td>
<td valign="top">
<b><a href="https://youtu.be/ia7aFhn_20k">Episode 7 · What Learning Means, Part 1: The Loss, by Hand</a></b><br>
<sub><b>Length:</b> 11:21 · <b>Part II:</b> How Machines Learn · <a href="../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/">Materials&nbsp;→</a> · <a href="https://youtu.be/qzDae9gvggc">48&nbsp;s Short</a></sub>
<p>Three dots, two lines: one hits two dots and misses the third by one, the other misses all three by a little. Which is better? We work the mean squared error of both by hand (1/3 and 1/18, six times smaller), then the loss for words: cross-entropy against a one-hot target collapses to one term, −ln 0.30 = 1.204 nats from ln 3 − ln 10, and two words average to 0.857 nats, perplexity ≈ 2.36. Then the myth: a model that is right can still pay.</p>
<p><b>The idea to keep:</b> <i>Learning means turning the knobs θ to make one number small: the loss, a mean of penalties over N terms. It is not a count of wrong answers.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/u1bSbpKfF6g"><img src="../Episode%2008%20-%20Maximum%20Likelihood/thumbnail.png" width="100%" alt="Watch Episode 8: Maximum Likelihood, by Hand"></a></td>
<td valign="top">
<b><a href="https://youtu.be/u1bSbpKfF6g">Episode 8 · What Learning Means, Part 2: Maximum Likelihood, by Hand</a></b><br>
<sub><b>Length:</b> 10:36 · <b>Part II:</b> How Machines Learn · <a href="../Episode%2008%20-%20Maximum%20Likelihood/">Materials&nbsp;→</a> · <a href="https://youtu.be/nXAHA0oHIo4">48&nbsp;s Short</a></sub>
<p>Multiply Episode 7's two probabilities, 0.30 × 0.60 = 0.18, take minus the log and divide by two: 0.857, exactly the loss we got by averaging surprisals. Two roads, one number. We work the likelihood by the chain rule (model 2's 0.20 beats 0.18, and its loss is lower), see why a computer can't just multiply (0.5¹⁰⁷⁵ rounds to zero), take the four moves from likelihood to loss, and find the square in squared error inside the bell curve: with τ = 1, line A totals 3.257 and line B 2.840, so the most likely line is the least-squares line.</p>
<p><b>The idea to keep:</b> <i>Squared error and cross-entropy are one idea, maximum likelihood, wearing two outfits. The loss is minus the log likelihood, divided by N.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/9H0EDfR4wFo"><img src="../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/thumbnail.png" width="100%" alt="Watch Episode 9: Gradient Descent, Part 1: The Learning Rate, by Hand"></a></td>
<td valign="top">
<b><a href="https://youtu.be/9H0EDfR4wFo">Episode 9 · Gradient Descent, Part 1: The Learning Rate, by Hand</a></b><br>
<sub><b>Length:</b> 16:44 · <b>Part II:</b> How Machines Learn · <a href="../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/">Materials&nbsp;→</a> · <a href="https://youtu.be/xgkeDlXSpdU">49&nbsp;s Short</a></sub>
<p>Three hikers on the same foggy hill feel the same slope and walk the same way; only the stride differs. We repeat Episode 6's step by hand: the update rule read piece by piece, a valley where every step multiplies the distance from the bottom by 1 − 2ηκ, six learning rates that slide in, land in one step, hop, bounce and blow up (228 steps at η = 0.01, 7 at 0.25, 1 at 0.5), and Episode 6's bowl, where the steepest direction sets the limit (0.5) and the best step to repeat is 1/3, not 0.278. Then the myth: a smaller learning rate is not always safer.</p>
<p><b>The idea to keep:</b> <i>Every step multiplies the distance from the bottom by a factor; gradient descent settles only when every factor is smaller than 1 in size, so the steepest direction sets the limit on the learning rate.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/775cpR2pelw"><img src="../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/thumbnail.png" width="100%" alt="Watch Episode 10: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches"></a></td>
<td valign="top">
<b><a href="https://youtu.be/775cpR2pelw">Episode 10 · Gradient Descent, Part 2: Mean vs Sum, and Mini-batches</a></b><br>
<sub><b>Length:</b> 17:47 · <b>Part II:</b> How Machines Learn · <a href="../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/">Materials&nbsp;→</a> · <a href="https://youtu.be/ADgzE4Fm898">52&nbsp;s Short</a></sub>
<p>Take Episode 7's three dots and one step of gradient descent with a step size of 0.1: the loss falls from 1/3 to about 0.133. Add the penalties instead of averaging them, and the same step sends the loss to 1.2, then 5.95, then 31.7. We work the gradient one dot at a time ((0, 0), (0, 0) and (6, 2): mean (2, 2/3), sum (6, 2)), see why adding makes the valley N times as steep (safe limit about 0.18 for the mean, about 0.06 for the sum), and then taste the stew by the spoonful: a mini-batch is usually off on any one draw and right on average, and its variance falls like 1/batch size (8, 4, 1) while the typical miss shrinks more slowly. With pauses to predict each answer first.</p>
<p><b>The idea to keep:</b> <i>The slope of an average is the average of the slopes. A sum is N times steeper, so its safe step is N times smaller; a random handful points the right way on average, with noise you can measure.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/eEh0VeqEbX4"><img src="../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/thumbnail.png" width="100%" alt="Watch Episode 11: Where Gradient Descent Gets Stuck"></a></td>
<td valign="top">
<b><a href="https://youtu.be/eEh0VeqEbX4">Episode 11 · Where Gradient Descent Gets Stuck</a></b><br>
<sub><b>Length:</b> 21:52 · <b>Part II:</b> How Machines Learn · <a href="../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/">Materials&nbsp;→</a> · <a href="https://youtu.be/DWxaOB4jf2k">52&nbsp;s Short</a></sub>
<p>A loss curve falls from 1 to almost exactly zero and then sits flat for eight steps. Finished? No: by step 18 it has dropped through the floor. It was balanced on a ridge. We work three places where gradient descent looks finished and isn't. On the saddle z₁² − z₂², every step halves one knob and multiplies the other by 1.5, and no learning rate is small enough to stay on the ridge. On a flat stretch with slope 0.001, a distance of 1 takes 10,000 steps. On a curve with two valleys, level at −2, 0 and 1 with heights 0, 32 and 27, a start at 0.5 ends at loss 27 and a start at −0.5 ends at loss 0. Then what mini-batch noise does about it (a nudge, not a cure), and the myth that gradient descent always reaches the best answer. With eleven pauses to predict each answer first.</p>
<p><b>The idea to keep:</b> <i>Gradient descent stops wherever the slope is zero, and that is not always the bottom. A flat loss curve says the steps have stopped helping, not why; and with two valleys, the start decides the ending.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/NdmZ15SWEsU"><img src="../Episode%2012%20-%20Momentum%2C%20by%20Hand/thumbnail.png" width="100%" alt="Watch Episode 12: Momentum, by Hand"></a></td>
<td valign="top">
<b><a href="https://youtu.be/NdmZ15SWEsU">Episode 12 · Momentum, by Hand</a></b><br>
<sub><b>Length:</b> 20:04 · <b>Part II:</b> How Machines Learn · <a href="../Episode%2012%20-%20Momentum%2C%20by%20Hand/">Materials&nbsp;→</a> · <a href="https://youtu.be/pBH-ymomNUA">52&nbsp;s Short</a></sub>
<p>Last episode's walker needed 10,000 steps to cross a flat stretch. Same slope, same learning rate, one extra line in the rule, and it takes 1,009. The extra line is memory: keep part of the last step, then add the usual one. We build it by hand. On the flat stretch the speed goes 1, 1.9, 2.71 and levels off at ten times the walker's step. In a valley the ball reaches the bottom first and coasts straight past, and with γ = 0.9 it overshoots almost as far as it started. On Episode 9's stretched bowl it calms the steep knob and speeds up the gentle one: 51 steps against the walker's best 116. On Episode 11's saddle it needs 11 steps instead of 18, but on the exact ridge it has nothing to keep. And on the two valleys it rolls into the deep valley from one side, and right out of it from the other. With eight pauses to predict each answer first.</p>
<p><b>The idea to keep:</b> <i>Momentum keeps part of the last step: v ← γ·v + η × slope, then z ← z − v. A steady push builds up speed and a push that keeps flipping is calmed, but it can't leave an exact ridge or pick the better valley, and the right γ depends on the ground.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/PQ_nZeg30SM"><img src="../Episode%2013%20-%20Generalization/thumbnail.png" width="100%" alt="Watch Episode 13: Generalization"></a></td>
<td valign="top">
<b><a href="https://youtu.be/PQ_nZeg30SM">Episode 13 · Generalization: Overfitting, Validation, Regularization</a></b><br>
<sub><b>Length:</b> 20:33 · <b>Part II:</b> How Machines Learn · <a href="../Episode%2013%20-%20Generalization/">Materials&nbsp;→</a> · <a href="https://youtu.be/31u9k0hCwSY">Short</a></sub>
<p>Ten training steps on one sentence that ends in "mat" take the training loss from 1.204 to 0.016. On twenty new sentences, the loss goes up, from 1.335 to 3.624. The model didn't learn the language; it learned one sentence by heart. We work out, by hand, what does count. The held-out loss for the learner and the memorizer, one count at a time. Episode 7's three dots, where a curve hits every dot, training loss 0, and still misses a new dot by 3 while line B misses by 4/3: overfitting, and its opposite, underfitting. Then three sets of data (the homework, the practice exam and the final exam), why choosing with a set makes its score flatter the winner, early stopping read off a validation log (keep step 3), and a charge on big knobs that moves the bottom to 2 ÷ (1 + λ). With four pauses to predict first, and two checks.</p>
<p><b>The idea to keep:</b> <i>A low training loss, on its own, proves very little. Judge a model on data it has never seen: training turns the knobs, validation makes the choices, and test is read once, at the end.</i></p>
</td>
</tr>
<tr>
<td width="40%"><a href="https://youtu.be/rXTCgq-qoJA"><img src="../docs/assets/trailer-thumbnail.png" width="100%" alt="Watch the series trailer"></a></td>
<td width="60%" valign="top">
<b><a href="https://youtu.be/rXTCgq-qoJA">Series trailer · From Math to Transformers</a></b><br>
<sub><b>Length:</b> 3:54 · the plan for all six parts</sub>
<p>A four-minute tour of the whole series, set to an original song: next-token prediction, vectors, softmax, gradient descent, backpropagation, attention and the transformer, with one running sentence through it all.</p>
</td>
</tr>
</table>
