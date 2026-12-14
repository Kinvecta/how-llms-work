# Glossary and notation

The key terms and symbols of Episodes 1 to 13, in plain language. Each term is listed once, under the episode that introduces it, with a link to that episode's page. The wording follows the "Key terms" section of each episode page and the notation table of its research brief, so it agrees with what the videos teach. The series fixes each symbol once and keeps it, so a letter introduced in Episode 1 means the same thing in Episode 35 (the notation table notes the two letters, z and h, that take a second meaning).

It covers the episodes released so far. Each episode page also has its own "Key terms" table, next to the worked examples that use them.

[Back to the README](../README.md) · [syllabus](../course/) · [glosario en español, episodios 1 a 13](../es/glosario.md)

**Jump to:** [notation](#notation) · [A to Z index](#a-to-z-index) · terms by episode: [1](#episode-1) · [2](#episode-2) · [3](#episode-3) · [4](#episode-4) · [5](#episode-5) · [6](#episode-6) · [7](#episode-7) · [8](#episode-8) · [9](#episode-9) · [10](#episode-10) · [11](#episode-11) · [12](#episode-12) · [13](#episode-13)

## Notation

Symbols in the order they first appear. "First used" links to that episode's terms below.

| Symbol | Read it as | Meaning | First used |
|---|---|---|---|
| θ | "theta" | All the learned parameters of a model, together: the dials (Episode 7 calls them knobs) | [Ep 1](#episode-1) |
| V | "vocabulary" | The set of every token the model can output. \|V\| = 50,257 for GPT-2 | [Ep 1](#episode-1) |
| x₁, x₂, …, xₜ | "x one, x two, up to x t" | The tokens of a sequence, numbered in order | [Ep 1](#episode-1) |
| x<ₜ | "x less than t" | The prefix: every token before position t | [Ep 1](#episode-1) |
| p<sub>θ</sub>(xₜ \| x<ₜ) | "p theta of x t given x less than t" | The model's probability for the next token, given the prefix. The one equation of Episode 1 | [Ep 1](#episode-1) |
| ~ | "is drawn from" | xₜ ~ p<sub>θ</sub> means the next token is sampled from the distribution | [Ep 1](#episode-1) |
| ∏ₜ | "product over t" | Multiply the terms for every position t (the chain rule for a whole sentence) | [Ep 1](#episode-1) |
| a, b | "a", "b" | Vectors: ordered lists of numbers | [Ep 2](#episode-2) |
| d | "d" | Dimension: how many numbers a vector has | [Ep 2](#episode-2) |
| aᵢ | "a i" | The i-th component of the vector a | [Ep 2](#episode-2) |
| Σ | "sum" | Add up the terms. Σᵢ aᵢbᵢ means "multiply matching components, then add" | [Ep 2](#episode-2) |
| a · b | "a dot b" | Dot product | [Ep 2](#episode-2) |
| ‖a‖ | "the norm of a" | Norm: the length of a | [Ep 2](#episode-2) |
| φ | "phi" | The angle between two vectors. φ is used because θ is reserved for model parameters | [Ep 2](#episode-2) |
| cos φ | "cosine of phi" | Cosine similarity | [Ep 2](#episode-2) |
| u | "u" | Input vector to a linear layer, with d numbers | [Ep 3](#episode-3) |
| W | "W" | Weight matrix of a linear layer, shape d_out × d | [Ep 3](#episode-3) |
| β | "beta" | Bias vector, with d_out numbers (beta, because b is already a vector from Episode 2) | [Ep 3](#episode-3) |
| h | "h" | Output vector of a linear layer, h = Wu + β. From Episode 4 on, also the score vector that goes into softmax | [Ep 3](#episode-3) |
| U | "capital U" | Stacked inputs: one input vector per row, shape n × d | [Ep 3](#episode-3) |
| n | "n" | Number of rows in U (the sequence length in the running example) | [Ep 3](#episode-3) |
| A, B | "A", "B" | Generic matrices in the product definition | [Ep 3](#episode-3) |
| (AB)ᵢⱼ | "A B, row i, column j" | The entry in row i, column j of the product AB | [Ep 3](#episode-3) |
| Aᵀ | "A transpose" | Transpose: rows become columns, (Aᵀ)ᵢⱼ = Aⱼᵢ | [Ep 3](#episode-3) |
| p | "p" | A probability distribution over outcomes. For the model, the next-token distribution from Episode 1 | [Ep 4](#episode-4) |
| q | "q" | A second distribution: the target (data) distribution in cross-entropy | [Ep 4](#episode-4) |
| ln | "natural log" | Natural logarithm, base e. Bits use log₂ | [Ep 4](#episode-4) |
| exp(x) | "e to the x" | eˣ | [Ep 4](#episode-4) |
| softmax(h)ᵢ | "softmax of h, entry i" | exp(hᵢ) / Σⱼ exp(hⱼ) | [Ep 4](#episode-4) |
| H(p) | "H of p" | Entropy: −Σᵢ pᵢ ln pᵢ, in nats | [Ep 4](#episode-4) |
| H(q, p) | "H of q and p" | Cross-entropy of q under the model p | [Ep 4](#episode-4) |
| D_KL(q ‖ p) | "K L divergence of q from p" | H(q, p) − H(q); never negative | [Ep 4](#episode-4) |
| PP | "perplexity" | Perplexity | [Ep 4](#episode-4) |
| z | "z" | The calculus variable: one number, or z = (z₁, z₂) for two inputs. In the running example, the score for "mat". From Episode 9 on, the position: the knob being turned | [Ep 5](#episode-5) |
| f, g | "f", "g" | Generic functions. f(g(z)) is a composition | [Ep 5](#episode-5) |
| f′(z) | "f prime of z" | The derivative: the slope of f at z | [Ep 5](#episode-5) |
| Δ | "delta" | A small change in an input | [Ep 5](#episode-5) |
| R | "R" | Total weight of the other candidate words (0.70 in the example), held fixed while z changes | [Ep 5](#episode-5) |
| ∂f/∂z₁ | "the partial of f with respect to z one" | Partial derivative: how f changes when only z₁ changes | [Ep 6](#episode-6) |
| ∇f | "the gradient of f" | Gradient: the vector of all partial derivatives | [Ep 6](#episode-6) |
| D_a f | "the slope of f in direction a" | Directional derivative: the slope of f in the unit direction a | [Ep 6](#episode-6) |
| η | "eta" | Step size: how far each step moves against the gradient. Episode 9 calls it the learning rate | [Ep 6](#episode-6) |
| N | "N" | Number of loss terms. The mean divides by N. One term per predicted token, or per example | [Ep 7](#episode-7) |
| L(θ) | "L of theta" | The loss: the mean of the per-term losses, as a function of the parameters θ | [Ep 7](#episode-7) |
| y | "y" | Label: the right answer for one example | [Ep 7](#episode-7) |
| ŷ | "y hat" | Prediction for one example: ŷ = Wu + β | [Ep 7](#episode-7) |
| Lik(θ) | "the likelihood of theta" | The likelihood: the probability the model gives to the data that actually happened, as a function of θ | [Ep 8](#episode-8) |
| τ | "tau" | Spread (standard deviation) of the bell curve. This series saves σ for the sigmoid | [Ep 8](#episode-8) |
| ∇_θ L(θ) | "the gradient of the loss" | Gradient of the loss with respect to all the knobs | [Ep 9](#episode-9) |
| ← | "becomes" | An update: the new value on the left is worked out from the old values on the right, as in θ ← θ − η ∇_θ L(θ) | [Ep 9](#episode-9) |
| κ | "kappa" | Steepness of the valley f(z) = κz²; κ > 0 | [Ep 9](#episode-9) |
| 1 − 2ηκ | "the factor" | What one step multiplies z, the distance from the bottom, by | [Ep 9](#episode-9) |
| c_max | "c max" | The largest curvature of the loss. The safe limit for the step is η < 2 ÷ c_max. Notebook only | [Ep 10](#episode-10) |
| v | "v" | Velocity: the step the ball actually takes. It starts at 0 | [Ep 12](#episode-12) |
| γ | "gamma" | A number between zero and one that says how much speed the ball keeps | [Ep 12](#episode-12) |
| λ | "lambda" | How hard we charge: the charge on a knob z is λz². A hyperparameter, chosen with the validation set | [Ep 13](#episode-13) |

Three look-alikes to keep apart: θ is always the model's parameters and φ is always an angle; β is the bias vector while b is an ordinary vector; and "the chain rule" means the chain rule of probability in Episodes 1 and 4, and the calculus chain rule from Episode 5 on. And λ is only the charge of Episode 13: the largest curvature of Episode 10 is c_max, not λ.

## A to Z index

<details>
<summary><b>Every term, alphabetically, with the episode that introduces it</b></summary>

**A** · [Affine](#episode-3) (3) · [Angle, φ](#episode-2) (2) · [Arg max](#episode-8) (8) · Autoregressive: see [Generation](#episode-1) (1)

**B** · [The ball](#episode-12) (12) · [Batch size](#episode-10) (10) · [Batched layer](#episode-3) (3) · Bell curve: see [Gaussian](#episode-8) (8) · [Bias, β](#episode-3) (3) · Bit: see [Nat, bit](#episode-4) (4)

**C** · [Calculus chain rule](#episode-5) (5) · [Categorical distribution](#episode-8) (8) · [Chain rule of probability](#episode-1) (1) · [The charge, λz²](#episode-13) (13) · [c_max, the largest curvature](#episode-10) (10) · [Column picture](#episode-3) (3) · [Component, aᵢ](#episode-2) (2) · [Composition](#episode-3) (3) · [Conditional probability, p(xₜ \| x<ₜ)](#episode-4) (4) · [Contour line](#episode-6) (6) · [Converge (settle)](#episode-9) (9) · [Convex](#episode-11) (11) · [Cosine similarity, cos φ](#episode-2) (2) · [Cost](#episode-11) (11) · [Cross-entropy, H(q, p)](#episode-4) (4) · [Curvature](#episode-6) (6)

**D** · [Dampens oscillations](#episode-12) (12) · [Derivative, f′(z)](#episode-5) (5) · Dials: see [Parameters](#episode-1) (1) · [Dimension, d](#episode-2) (2) · [Directional derivative, D_a f](#episode-6) (6) · [Distributional hypothesis](#episode-2) (2) · [Diverge](#episode-9) (9) · [Dot product, a · b](#episode-2) (2)

**E** · [Early stopping](#episode-13) (13) · [Entropy, H(p)](#episode-4) (4) · [Error](#episode-10) (10) · Eta, η: see [Learning rate](#episode-9) (9)

**F** · [The factor, 1 − 2ηκ](#episode-9) (9) · [Flat stretch](#episode-11) (11) · [Full batch](#episode-10) (10)

**G** · [Gaussian (bell curve)](#episode-8) (8) · [Generalization](#episode-13) (8, 13) · Generalization error: see [Test error](#episode-13) (13) · [Generation (autoregressive)](#episode-1) (1) · [Global minimum](#episode-11) (11) · [Gradient descent](#episode-6) (6) · [Gradient step](#episode-6) (6) · [Gradient, ∇f](#episode-6) (6) · [Greedy decoding](#episode-1) (1) · [γ (gamma)](#episode-12) (12)

**H** · [Held-out set, held-out loss](#episode-13) (13) · [Hyperparameter](#episode-13) (13)

**I** · Ill-conditioned: see [Stretched bowl](#episode-9) (9) · [Inference](#episode-1) (1)

**K** · Kappa, κ: see [Steepness](#episode-9) (9) · [KL divergence, D_KL(q ‖ p)](#episode-4) (4) · Knobs: see [Parameters](#episode-1) (1)

**L** · [Label, y](#episode-7) (7) · Lambda, λ: see [The charge](#episode-13) (13) · [Large language model (LLM)](#episode-1) (1) · [Learning rate, η (eta)](#episode-9) (9) · [Least-squares fit](#episode-7) (7) · [Likelihood, Lik(θ)](#episode-8) (8) · [Linear layer](#episode-3) (3) · [Linear transformation](#episode-3) (3) · [Local minimum](#episode-11) (11) · [Log likelihood](#episode-8) (8) · [Loss, L(θ)](#episode-7) (7)

**M** · [Matrix](#episode-3) (3) · [Matrix product, AB](#episode-3) (3) · [Maximum likelihood](#episode-8) (8) · [Mean](#episode-10) (10) · [Mean squared error (MSE)](#episode-7) (7) · [Memorization](#episode-1) (1) · [Mini-batch](#episode-10) (10) · [Momentum](#episode-12) (12) · MSE: see [Mean squared error](#episode-7) (7)

**N** · [Nat, bit](#episode-4) (4) · [Negative log likelihood (NLL)](#episode-8) (8) · [Next-token prediction](#episode-1) (1) · NLL: see [Negative log likelihood](#episode-8) (8) · [Norm, ‖a‖](#episode-2) (2)

**O** · [One-hot target, q](#episode-7) (7) · [Overfitting](#episode-13) (13)

**P** · [Parameters (weights), θ](#episode-1) (1) · [Partial derivative, ∂f/∂z₁](#episode-6) (6) · [Perplexity](#episode-4) (4) · [Post-training](#episode-1) (1) · [Power rule](#episode-5) (5) · [Prediction, ŷ](#episode-7) (7) · [Prefix, x<ₜ](#episode-1) (1) · [Pretraining](#episode-1) (1) · [Probability distribution](#episode-4) (4) · [Probe](#episode-1) (1) · [Projection](#episode-2) (2) · [The push](#episode-12) (12)

**Q** · [Quotient rule](#episode-5) (5)

**R** · [Reasoning reinforcement learning](#episode-1) (1) · [Regularization](#episode-13) (13) · [Reward model](#episode-1) (1) · [Ridge](#episode-11) (11) · [Rogue dimensions](#episode-2) (2)

**S** · [Saddle](#episode-11) (11) · [Sampling](#episode-1) (1) · [Score vector, h](#episode-4) (4) · [Secant slope](#episode-5) (5) · Settle: see [Converge](#episode-9) (9) · SGD: see [Stochastic gradient descent](#episode-10) (10) · [Shape rule](#episode-3) (3) · [Slope](#episode-5) (5) · [Small-change rule](#episode-5) (5) · [Softmax](#episode-4) (4) · [Softmax slope, p(1 − p)](#episode-5) (5) · [Spread, τ (tau)](#episode-8) (8) · [Stable softmax](#episode-4) (4) · Standard deviation: see [Typical miss](#episode-10) (10) · [Steepness, κ (kappa)](#episode-9) (9) · [Step size, η](#episode-6) (6) · [Stochastic gradient descent (SGD)](#episode-10) (10) · [Stochastic parrot](#episode-1) (1) · [Stretched bowl (ill-conditioned)](#episode-9) (9) · [Surprisal](#episode-4) (4) · [Surprisal slope](#episode-5) (5)

**T** · Tau, τ: see [Spread](#episode-8) (8) · [Test error](#episode-13) (13) · [Test set](#episode-13) (13) · [Token](#episode-1) (1) · [Top speed](#episode-12) (12) · [Training](#episode-7) (7) · [Training set, training loss](#episode-13) (13) · [Transpose, Aᵀ](#episode-3) (3) · [Typical miss](#episode-10) (10)

**U** · [Unbiased](#episode-10) (10) · [Underfitting](#episode-13) (13) · [Underflow](#episode-8) (8)

**V** · [Validation set](#episode-13) (13) · [Variance](#episode-10) (10) · [Vector offset](#episode-2) (2) · [Vector, a](#episode-2) (2) · [Velocity, v](#episode-12) (12) · [Vocabulary, V](#episode-1) (1)

**W** · [The walker](#episode-12) (12) · [Weight decay](#episode-13) (13) · [Weight matrix, W](#episode-3) (3) · Weights: see [Parameters](#episode-1) (1) · [World model](#episode-1) (1)

</details>

## Terms by episode

### Episode 1

**[What an LLM Really Is](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/)** · Part I: Foundations · [video](https://youtu.be/ZJ4BbrnXBRo) · [research brief](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/research-brief.md)

| Term | Meaning |
|---|---|
| Large language model (LLM) | A learned function from the text so far to a probability for every possible next token, plus the small program that runs it |
| Parameters (weights), θ | The learned numbers inside a model: the dials. Set by training, fixed while you use the model. Llama 2 70B has 70 billion of them; GPT-2 small has 124 million. Episode 7 calls them knobs; "parameter" is the formal word for a knob |
| Token | A chunk of text the model reads and writes: usually a word or part of a word, often with its leading space |
| Vocabulary, V | The fixed list of every token a model knows. 50,257 for GPT-2 |
| Prefix, x<ₜ | The tokens so far, before the position being predicted |
| Next-token prediction | Computing a probability for every token in the vocabulary as the next one |
| Generation (autoregressive) | Predict, pick, append, repeat: one token at a time, each added to the prefix |
| Greedy decoding | Always picking the single most likely next token |
| Sampling | Drawing the next token at random, in proportion to its probability |
| Chain rule of probability | The probability of a whole sequence is the product of each token's probability given the tokens before it: P(x₁, …, xₙ) = Π p(xₜ \| x<ₜ). Worked by hand in Episode 4. Not the calculus chain rule of Episode 5 |
| Pretraining | Training on a very large corpus to predict the next token at every position. The text supplies its own answers (self-supervised). In depth: Episodes 7–19 and 28 |
| Post-training | Adapting a pretrained model to follow instructions, for example by fine-tuning on human-written answers and optimizing against a model of human rankings. In depth: Episode 31 |
| Reward model | A model trained to predict which of several answers people would rank higher |
| Reasoning reinforcement learning | Further training on problems with checkable answers, such as math and code |
| Inference | Running a trained model to produce output. The parameters are read, not changed |
| Probe | A small model trained to read a property (such as an Othello board) out of another model's internal activations. In depth: Episode 19 |
| Memorization | Reproducing training text word for word. Real, but not the same as looking text up. In depth: Episode 34 |
| World model | An internal representation of the state of the world that generated the data (a board, a street map) |
| Stochastic parrot | The 2021 argument that language models stitch together seen forms by probability, without reference to meaning. One position in an open debate |

### Episode 2

**[Numbers as Geometry: Vectors](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/)** · Part I: Foundations · [video](https://youtu.be/onxRHQlY-TI) · [research brief](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/research-brief.md)

| Term | Meaning |
|---|---|
| Vector, a | An ordered list of numbers; also a point, or an arrow from the origin |
| Dimension, d | How many numbers the vector has (3 in the episode's toy vectors; 768 in BERT and GPT-2) |
| Component, aᵢ | The i-th number in the list |
| Dot product, a · b | Σᵢ aᵢbᵢ: multiply matching entries, then add. Equals ‖a‖ ‖b‖ cos φ |
| Norm, ‖a‖ | The vector's length, √(a · a) |
| Angle, φ | The angle between two vectors (θ is reserved for model parameters) |
| Cosine similarity, cos φ | a · b / (‖a‖ ‖b‖): between −1 and 1, independent of length. It keeps direction and drops length |
| Projection | How far one vector reaches along another; the "shadow" in the sun picture |
| Distributional hypothesis | Words that occur in similar contexts tend to have similar meanings. Turney and Pantel's wording, crediting Harris, 1954 |
| Vector offset | The analogy method: woman − man + king, then the word with the highest cosine |
| Rogue dimensions | A few coordinates so large that they dominate cosine similarity (Timkey and van Schijndel, 2021) |

### Episode 3

**[Matrices as Machines](../Episode%2003%20-%20Matrices%20as%20Machines/)** · Part I: Foundations · [video](https://youtu.be/RwVAxe58lqE) · [research brief](../Episode%2003%20-%20Matrices%20as%20Machines/research-brief.md)

| Term | Meaning |
|---|---|
| Matrix | A grid of numbers read as a rule that moves vectors; shape = rows × columns |
| Linear transformation | A rule that moves vectors so that lines stay lines and the origin stays fixed |
| Column picture | Column j of a matrix is where the j-th basis arrow lands |
| Matrix product, AB | (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ: row i of A · column j of B; defined only when A's columns = B's rows |
| Shape rule | (m×k)(k×r) = m×r: the inner sizes must match, and the result takes the outer sizes |
| Composition | ABu = A(Bu): the right-hand matrix acts first |
| Linear layer | h = Wu + β; u has d numbers, W is d_out × d, β and h have d_out numbers |
| Weight matrix, W | The matrix of a linear layer, shape d_out × d |
| Bias, β | The vector added to every output; it shifts, which a linear map alone cannot |
| Affine | Linear plus a shift; the honest word for a layer with a bias |
| Transpose, Aᵀ | Rows become columns: (Aᵀ)ᵢⱼ = Aⱼᵢ |
| Batched layer | U Wᵀ + β, one row per token; shape (n×d)(d×d_out) = n×d_out |

### Episode 4

**[Probability, Entropy and Perplexity](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/)** · Part I: Foundations · [video](https://youtu.be/WAzPH6pRwUc) · [research brief](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/research-brief.md)

| Term | Meaning |
|---|---|
| Probability distribution | A number from 0 to 1 for every outcome; together they sum to 1 |
| Conditional probability, p(xₜ \| x<ₜ) | The next token's distribution, given the prefix |
| Score vector, h | The last layer's output, one number per vocabulary token (Episode 3's h = Wu + β) |
| Softmax | exp(hᵢ) / Σⱼ exp(hⱼ): turns any scores into a distribution |
| Stable softmax | Subtract the largest score first; same answer, no overflow |
| Surprisal | −ln p (in nats) or −log₂ p (in bits). Rare outcomes surprise more; a certain outcome surprises not at all |
| Nat, bit | The units of surprisal and entropy: nats with the natural log, bits with log₂ |
| Entropy, H(p) | −Σ pᵢ ln pᵢ: the average surprisal of one distribution |
| Cross-entropy, H(q, p) | −Σ qᵢ ln pᵢ: surprise measured with the model's probabilities, averaged over what really happens. With a one-hot target it is just the surprisal of the observed word (Episode 7) |
| KL divergence, D_KL(q ‖ p) | H(q, p) − H(q); never negative, zero only when p = q |
| Perplexity | e to the average per-token cross-entropy of the observed text; 2^H in bits. Episode 7 shows it is e raised to the loss: the same measurement in another unit |

### Episode 5

**[Derivatives and the Chain Rule](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/)** · Part I: Foundations · [video](https://youtu.be/gYxNFd3bLk8) · [research brief](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/research-brief.md)

| Term | Meaning |
|---|---|
| Derivative, f′(z) | The slope of f at z: how fast the output changes, per unit of input, at one point |
| Slope | Nudge a knob a little: how fast does the output change? Positive means uphill in that direction |
| Small-change rule | f(z + Δ) ≈ f(z) + Δ · f′(z), good for a small Δ |
| Secant slope | (f(z + Δ) − f(z)) ÷ Δ: the slope measured with a finite step; it closes in on f′(z) as Δ shrinks |
| Power rule | d/dz zⁿ = n zⁿ⁻¹; for z², 2z |
| Quotient rule | (top ÷ bottom)′ = (top′ · bottom − top · bottom′) ÷ bottom² |
| Calculus chain rule | d/dz f(g(z)) = f′(g(z)) · g′(z): multiply the effects along a chain. Not the chain rule of probability |
| Surprisal slope | d/dp (−ln p) = −1/p |
| Softmax slope, p(1 − p) | The slope of a softmax probability with respect to its own score |

### Episode 6

**[The Gradient and the Step](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/)** · Part I: Foundations · [video](https://youtu.be/5emurxC67Mw) · [research brief](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/research-brief.md)

| Term | Meaning |
|---|---|
| Partial derivative, ∂f/∂z₁ | How f changes when only z₁ moves, with everything else frozen |
| Gradient, ∇f | The vector of all partial derivatives; points steepest uphill |
| Directional derivative, D_a f | The slope in a unit direction a: ∇f · a = ‖∇f‖ cos φ |
| Contour line | A curve where f has one value; on the episode's bowl, ellipses around (0, 0) |
| Gradient step | z ← z − η∇f: one move against the gradient |
| Step size, η | How far each step moves against the gradient; Episode 9 calls it the learning rate |
| Curvature | How fast the slope itself changes; it is what makes big steps go uphill |
| Gradient descent | Taking gradient steps over and over. Episode 9 writes the rule as θ ← θ − η ∇_θ L(θ), repeated until the gradient is zero or very close |

### Episode 7

**[The Loss, by Hand](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/)** · Part II: How Machines Learn · [video](https://youtu.be/ia7aFhn_20k) · [research brief](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/research-brief.md)

| Term | Meaning |
|---|---|
| Training | Changing θ to make the loss small |
| Label, y | The right answer for one example |
| Prediction, ŷ | What the model outputs: ŷ = Wu + β |
| Loss, L(θ) | One number, the mean of N per-term penalties, that training pushes down. In plain words: how wrong the model is. Picture it as your height on a landscape (Episode 11) |
| Mean squared error (MSE) | The loss for numbers: (1/N) Σ (yᵢ − ŷᵢ)² |
| Least-squares fit | The W and β with the smallest MSE |
| One-hot target, q | 1 for the observed word, 0 for every other word |

### Episode 8

**[Maximum Likelihood, by Hand](../Episode%2008%20-%20Maximum%20Likelihood/)** · Part II: How Machines Learn · [video](https://youtu.be/u1bSbpKfF6g) · [research brief](../Episode%2008%20-%20Maximum%20Likelihood/research-brief.md)

| Term | Meaning |
|---|---|
| Likelihood, Lik(θ) | The probability the model gives to the data that actually happened, as a function of the knobs θ |
| Maximum likelihood | Choosing the θ that makes the real data most probable |
| Log likelihood | ln Lik(θ): the sum of the log probabilities |
| Negative log likelihood (NLL) | −ln Lik(θ); divided by N, it is the loss |
| Underflow | A product so small the computer rounds it to zero (0.5¹⁰⁷⁵ in float64) |
| Arg max | The θ that gives the largest value; taking the log doesn't change it |
| Gaussian (bell curve) | The noise distribution behind squared error |
| Spread, τ (tau) | How wide the bell curve is. This series saves σ for the sigmoid |
| Categorical distribution | A probability for each word in the vocabulary: the softmax output |
| Generalization | Doing well on data the model has never seen. In depth: [Episode 13](#episode-13) |

### Episode 9

**[Gradient Descent, Part 1: The Learning Rate, by Hand](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/)** · Part II: How Machines Learn · [video](https://youtu.be/9H0EDfR4wFo) · [research brief](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/research-brief.md)

| Term | Meaning |
|---|---|
| Learning rate, η (eta) | The step size: how far each step goes |
| Steepness, κ (kappa) | How steep the valley f(z) = κz² is; κ > 0 |
| The factor, 1 − 2ηκ | What every step multiplies the distance from the bottom by |
| Converge (settle) | The steps close in on the bottom: the factor is smaller than 1 in size |
| Diverge | The numbers run away and grow without end: the factor is larger than 1 in size |
| Stretched bowl (ill-conditioned) | A bowl much steeper in one direction than another; the steep direction sets the limit and the gentle one pays for it |

### Episode 10

**[Gradient Descent, Part 2: Mean vs Sum, and Mini-batches](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/)** · Part II: How Machines Learn · [video](https://youtu.be/775cpR2pelw) · [research brief](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/research-brief.md)

| Term | Meaning |
|---|---|
| Mean | Another word for average. The loss as a mean: the average of the N penalties |
| Error | The dot's height minus the line's height, y − ŷ. Negative means the line is too high |
| Full batch | All N terms of the loss, used together for one step |
| Mini-batch | A small random handful of the terms, used for one step |
| Batch size | How many terms are in a mini-batch |
| Stochastic gradient descent (SGD) | Gradient descent where each step uses a random mini-batch. Stochastic just means random |
| Unbiased | Usually off on any one draw, but right on average |
| Variance | The average squared distance from the mean. Squared, so misses above and below cannot cancel |
| Typical miss | The square root of the variance (the standard deviation; for an average of draws, also called the standard error) |
| c_max | The largest curvature of the loss (the largest eigenvalue of its curvature matrix). The safe limit is η < 2 ÷ c_max. Notebook only. Not λ: that letter is only the charge of Episode 13 |

### Episode 11

**[Where Gradient Descent Gets Stuck](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/)** · Part II: How Machines Learn · [video](https://youtu.be/eEh0VeqEbX4) · [research brief](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/research-brief.md)

| Term | Meaning |
|---|---|
| Saddle | Ground that curves up in one direction and down in another, like a potato chip. Level in the middle, but not a valley |
| Ridge | The line along the top of the saddle's hill (z₂ = 0) |
| Flat stretch | A long stretch of ground with a tiny slope, where every step is tiny |
| Global minimum | The lowest point of all |
| Local minimum | A valley that is only the lowest in its own neighborhood |
| Convex | The math word for one bowl, no other dips |
| Cost | Another word for loss (Goodfellow, Bengio and Courville's word) |

### Episode 12

**[Momentum, by Hand](../Episode%2012%20-%20Momentum%2C%20by%20Hand/)** · Part II: How Machines Learn · [video](https://youtu.be/NdmZ15SWEsU) · [research brief](../Episode%2012%20-%20Momentum%2C%20by%20Hand/research-brief.md)

| Term | Meaning |
|---|---|
| The walker | Plain gradient descent: stop, feel the slope, step, forget (the name is from Episode 11) |
| The ball | The walker with a memory: it carries its speed from one step into the next |
| The push | η × slope, the walker's whole step |
| Velocity, v | Speed with a direction: the step the ball actually takes. It starts at 0 |
| γ (gamma) | A number between zero and one that says how much speed we keep |
| Momentum | The name of the ball's rule: v ← γ·v + η × slope, then z ← z − v |
| Top speed | Where v levels off under a steady push: the push ÷ (1 − γ) |
| Dampens oscillations | Calms the swinging |

### Episode 13

**[Generalization: Overfitting, Validation, Regularization](../Episode%2013%20-%20Generalization/)** · Part II: How Machines Learn · [video](https://youtu.be/PQ_nZeg30SM) · [research brief](../Episode%2013%20-%20Generalization/research-brief.md)

| Term | Meaning |
|---|---|
| Generalization | Doing well on data the model has never seen: "the ability to perform well on previously unobserved inputs" (Goodfellow, Bengio and Courville). First named in Episode 8 |
| Training set, training loss | The examples used to turn the knobs, and the loss on them. The homework |
| Held-out set, held-out loss | Examples kept aside, and the very same loss worked out on them. No step is ever taken on them; they are only for measuring |
| Validation set | Held-out data used to make choices: which model, which learning rate, when to stop. The practice exam |
| Test set | Held-out data read once, at the very end, for a fair final score. The final exam. It is never used to make a choice |
| Hyperparameter | A setting that training itself doesn't learn, such as which model, the learning rate, when to stop, or λ. Chosen with the validation set |
| Underfitting | The model can't even fit what it trains on: its training loss stays high (the flat line) |
| Overfitting | Too big a gap between the training error and the error on new data (the curve: 0 on the dots it saw, 9 on a new one) |
| Test error, generalization error | The error on new data |
| Early stopping | Check the validation loss every so often, save a copy of the knobs at each new low, and hand back the best copy, not the last one |
| Regularization | Any change to how a model learns that is meant to lower its error on new data, but not its training error. Early stopping and the charge are two kinds |
| The charge, λz² | An extra term in the loss that grows with a knob's size. Often called a penalty, but it looks only at the knob, never at an example |
| λ (lambda) | How hard we charge. Too big a λ makes the model underfit |
| Weight decay | The charge in training: it shrinks the knobs a little before each usual step |
