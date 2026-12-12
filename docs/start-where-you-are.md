# Start where you are

You do not have to begin at Episode 1. Each episode builds on the one before it, so the question is simply: where is the first thing you cannot do yet? This page gives you thirteen short checks, one per episode, so you can find that spot in about ten minutes with a pencil.

## How to use it

1. Go down the list in order. For each one, try the check on paper. Do not use a calculator, and do not peek at the answer first.
2. Open the answer. If you got it, or you were right apart from rounding, go on to the next. If you guessed, or got stuck, stop.
3. Read the rule below.

**The rule: start at the first episode whose check you could not do.** If you could do all thirteen, skip ahead: the [get-ahead notebooks](../notebooks/) for Episodes 14 to 20 are ready.

Every check uses numbers from that episode's own page, so the page shows the same work in full. If you want the whole course in order, or only a short slice of it, jump to [the three ready-made paths](#three-ready-made-paths).

## The thirteen checks

### 1. What the model outputs (Episode 1)

**The question.** Can you say what a language model hands back at each step, and where its "knowledge" is stored?

**Try it (about a minute).** GPT-2 small has a vocabulary of 50,257 tokens. After "The cat sat on the", how many numbers come back, and what do they add up to? A different model has 70 billion parameters stored at 2 bytes each: how big is its file?

<details><summary>Answer</summary>

50,257 numbers, one probability per token, adding to 1. The file is 70 billion × 2 bytes = 140 GB. The knowledge is in those parameters, not in the roughly 500 lines of code that run them. (Episode 1 shows that "mat" comes back at rank 31 with 0.40%, so the model computes a distribution; it does not look up a stored sentence.)

</details>

Could not do it? Start at [Episode 1](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/). It teaches what the one equation p(next token | prefix) gives you.

### 2. Dot product and cosine (Episode 2)

**The question.** Can you compute a dot product by hand, and say what cosine similarity ignores?

**Try it (about a minute).** cat = (1, 1, 0) and mat = (1, 0, 0). Find cat · mat and the cosine of the angle between them. Then triple cat to (3, 3, 0): which of the two numbers changes?

<details><summary>Answer</summary>

cat · mat = 1·1 + 1·0 + 0·0 = **1**. The lengths are ‖cat‖ = √2 and ‖mat‖ = 1, so the cosine is 1 ÷ (√2 × 1) ≈ **0.71** (45°). With cat′ = (3, 3, 0) the dot product becomes **3**, but the cosine stays **0.71**: cosine divides the lengths out and keeps only direction.

</details>

Could not do it? Start at [Episode 2](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/). It teaches multiplying matching entries and adding, and what dividing by the lengths does.

### 3. Matrix times vector (Episode 3)

**The question.** Can you push a vector through a layer h = Wu + β?

**Try it (about a minute).** W = [[1, 0, 0], [0, 2, 1]], β = (0, 1) and u = cat = (1, 1, 0). Find Wu + β. What shape is W?

<details><summary>Answer</summary>

Each output is one row of W dotted with u: (1·1 + 0·1 + 0·0, 0·1 + 2·1 + 1·0) = (1, 2). Add β: **(1, 3)**. W takes 3 numbers in and gives 2 out, so it is **2×3**.

</details>

Could not do it? Start at [Episode 3](../Episode%2003%20-%20Matrices%20as%20Machines/). It teaches each output being one dot product, and the shape rule.

### 4. Softmax (Episode 4)

**The question.** Can you turn three scores into probabilities with softmax, and say what adding 5 to every score does?

**Try it (about a minute).** Softmax of the scores (0, 1, 2), by hand (e⁰ = 1, e¹ ≈ 2.718, e² ≈ 7.389). Then of (5, 6, 7).

<details><summary>Answer</summary>

Sum = 1 + 2.718 + 7.389 ≈ 11.107. The probabilities are **0.090, 0.245, 0.665**. For (5, 6, 7) they are **the same three numbers**: adding 5 multiplies every term and the total by e⁵, which cancels. Only differences between scores matter.

</details>

Could not do it? Start at [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/). It teaches exponentiate, add, divide, and why only differences count.

### 5. A slope (Episode 5)

**The question.** Can you find the slope of z² at z = 3, both the slow way and with the power rule?

**Try it (about a minute).** Find the slope of f(z) = z² between z = 3 and z = 3 + step, for steps of 1, 0.1 and 0.01. What number are they closing in on? What does the power rule say?

<details><summary>Answer</summary>

f(3) = 9. Step 1: (16 − 9) ÷ 1 = **7**. Step 0.1: (9.61 − 9) ÷ 0.1 = **6.1**. Step 0.01: (9.0601 − 9) ÷ 0.01 = **6.01**. They close in on **6**, which is what the power rule gives directly: 2z = 2 × 3. Each slope is 2z plus the step.

</details>

Could not do it? Start at [Episode 5](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/). It teaches a derivative as the slope that the secant slopes close in on.

### 6. The gradient and a step (Episode 6)

**The question.** Can you find a gradient by hand and take one step against it?

**Try it (about a minute).** On the bowl f(z₁, z₂) = z₁² + 2z₂², find the height and the gradient at (1, 1). Then step to (1, 1) − 0.1 × (gradient). What is the new height?

<details><summary>Answer</summary>

Height: 1 + 2 = **3**. Gradient: (2z₁, 4z₂) = **(2, 4)**. The step lands at (1 − 0.2, 1 − 0.4) = (0.8, 0.6), where the height is 0.64 + 2 × 0.36 = **1.36**: lower. (With a step of 1 instead of 0.1 you would land at height 19.)

</details>

Could not do it? Start at [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/). It teaches partial derivatives collected into one vector, and why a small step goes down.

### 7. The loss (Episode 7)

**The question.** Can you compute a mean squared error by hand?

**Try it (about a minute).** Three dots: (u, y) = (1, 2), (2, 4), (3, 5). The line is ŷ = 2u (W = 2, β = 0). Find the errors and the mean squared error.

<details><summary>Answer</summary>

Predictions 2, 4, 6. Errors y − ŷ: 0, 0, −1. Squares: 0, 0, 1. Sum 1, divided by N = 3: **MSE = 1/3 ≈ 0.333**. (Line B, W = 1.5 and β = 2/3, misses all three dots but has MSE 1/18, six times smaller.)

</details>

Could not do it? Start at [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/). It teaches predict, take the error, square, add, divide by N.

### 8. Likelihood (Episode 8)

**The question.** Can you get the loss from the likelihood?

**Try it (about a minute).** A model gives the two observed words the probabilities 0.30 and 0.60. Multiply them, take minus the natural log, and divide by 2.

<details><summary>Answer</summary>

0.30 × 0.60 = **0.18**. −ln 0.18 = **1.715**. Divided by 2: **0.857**. That is the same number as averaging the two surprisals, (1.204 + 0.511) ÷ 2. Maximizing the likelihood is minimizing this loss.

</details>

Could not do it? Start at [Episode 8](../Episode%2008%20-%20Maximum%20Likelihood/). It teaches likelihood, log, divide by N, flip the sign.

### 9. Why a big learning rate bounces (Episode 9)

**The question.** Do you know why a learning rate that is too big bounces?

**Try it (about a minute).** In the valley f(z) = z² (κ = 1), one step is z ← (1 − 2η) z. Start at z = 1 with η = 1.25. What are z after steps 1, 2 and 3? For which η does it settle?

<details><summary>Answer</summary>

The factor is 1 − 2 × 1.25 = −1.5, so z goes **−1.5, 2.25, −3.375**: every step lands on the other side, 1.5 times farther out. It settles exactly when 0 < η < 1/κ, here 0 < η < 1. At η = 1 the factor is −1 and it bounces between −1 and 1 forever.

</details>

Could not do it? Start at [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/). It teaches the factor 1 − 2ηκ, and what it does to your distance from the bottom.

### 10. Mean versus sum (Episode 10)

**The question.** Can you find one dot's slopes and say how the sum differs from the mean?

**Try it (about a minute).** On line A (W = 2, β = 0) dot 3 has input 3 and error −1. Its slope for W is −2 × input × error and for β is −2 × error. Find both. Dots 1 and 2 have error 0. What are the mean and the sum of the three dots' gradients?

<details><summary>Answer</summary>

Dot 3: W slope −2 × 3 × (−1) = **6**; β slope −2 × (−1) = **2**. Dots 1 and 2 are (0, 0), since an error of 0 means no pull. The mean is (6, 2) ÷ 3 = **(2, 2/3)** and the sum is **(6, 2)**: same direction, exactly N = 3 times longer. So the same step size acts like a step 3 times bigger on the sum.

</details>

Could not do it? Start at [Episode 10](../Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/). It teaches the slope of an average being the average of the slopes, and what adding instead of averaging does to the valley.

### 11. A flat loss curve (Episode 11)

**The question.** Do you know why a flat loss curve does not mean training has finished?

**Try it (about a minute).** On the saddle z₁² − z₂² with η = 0.25, the step multiplies z₁ by 1 − 2η and z₂ by 1 + 2η. Find both factors. Start at (1, 0.001): how many steps until z₂ passes 1?

<details><summary>Answer</summary>

Factors: **0.5** for z₁ and **1.5** for z₂. z₂ passes 1 at **step 18** (0.001 × 1.5¹⁸ ≈ 1.48). Meanwhile z₁² is almost 0, so the loss sits near zero from about step 4 to step 11 while z₂ quietly keeps growing. A flat curve says the steps stopped helping, not why. A smaller η cannot fix a factor above 1; it only makes the escape slower.

</details>

Could not do it? Start at [Episode 11](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/). It teaches slope zero not always meaning the bottom, and the factor 1 + 2η.

### 12. Momentum (Episode 12)

**The question.** Can you run the momentum rule for three steps?

**Try it (about a minute).** The rule is v ← γ·v + η × slope, then z ← z − v, with v starting at 0. On the flat stretch the slope is 0.001, η = 0.1 and γ = 0.9. Counting in ten-thousandths, what is the push, and what are v after steps 1, 2 and 3? What does v level off at?

<details><summary>Answer</summary>

The push is 0.1 × 0.001 = 0.0001, which is **1** in ten-thousandths. v goes 0.9 × 0 + 1 = **1**, then 0.9 × 1 + 1 = **1.9**, then 0.9 × 1.9 + 1 = **2.71**. It levels off where a tenth of v equals the push: push ÷ (1 − γ) = **10**, ten times the walker's step.

</details>

Could not do it? Start at [Episode 12](../Episode%2012%20-%20Momentum%2C%20by%20Hand/). It teaches keeping part of the last step, and the top speed push ÷ (1 − γ).

### 13. Training loss versus new data (Episode 13)

**The question.** Can you work out a held-out loss, and say why a low training loss is not enough?

**Try it (about a minute).** The memorizer's training loss is 0.016 and the learner's is 1.204. Now take a held-out set of two sentences, one ending in mat and one in floor. The learner's surprisals on them are 1.204 and 1.609; the memorizer's are 0.016 and 5.388. Find both held-out losses. Which model would you use on new text?

<details><summary>Answer</summary>

Learner: (1.204 + 1.609) ÷ 2 = 2.813 ÷ 2 ≈ **1.41**. Memorizer: (0.016 + 5.388) ÷ 2 = 5.404 ÷ 2 ≈ **2.70**. Use **the learner**: the memorizer's tiny training loss was measured on the one sentence it trained on, and on new text it does worse. A low training loss, on its own, proves very little.

</details>

Could not do it? Start at [Episode 13](../Episode%2013%20-%20Generalization/). It teaches measuring on data the model has never seen, and the training, validation and test sets.

## Three ready-made paths

Video lengths are from each episode's page. They do not include the time you spend on the pencil work, which is the part that makes it stick.

### Brand new

Start at Episode 1 and go in order, all of Part I (Episodes 1 to 6, foundations) before Part II. The videos add up to about 3 hours 23 minutes for Episodes 1 to 13. In each episode, watch, then do the page's **Try it** and **Check your understanding**, then run the notebook. Take it a few episodes at a time.

| Episodes | What you build |
|---|---|
| [Episode 1](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/) | What an LLM is: one equation and a loop |
| [Episode 2](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/), [Episode 3](../Episode%2003%20-%20Matrices%20as%20Machines/) | Vectors, then matrices |
| [Episode 4](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) | Probability, softmax, entropy, perplexity |
| [Episode 5](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/), [Episode 6](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) | The derivative, then the gradient and the step |
| [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/), [Episode 8](../Episode%2008%20-%20Maximum%20Likelihood/) | The loss, then maximum likelihood |
| [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/) to [Episode 12](../Episode%2012%20-%20Momentum%2C%20by%20Hand/) | Gradient descent, mini-batches, getting stuck, momentum |
| [Episode 13](../Episode%2013%20-%20Generalization/) | Generalization: measuring on data the model has never seen |

### I know the math, show me the learning part

Start at [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/). Episodes 7 to 13 are the learning part: the loss, maximum likelihood, the learning rate, mean versus sum and mini-batches, where gradient descent gets stuck, momentum, and generalization. The videos add up to about 1 hour 59 minutes. They lean on softmax, the gradient and the chain rule from Episodes 4 to 6; if a term is unfamiliar, look it up in the [glossary](glossary.md), or do checks 4 to 6 above to see what is assumed.

### I only have an hour

Three videos, then pencil work, about 40 minutes of video and 20 of pencil:

1. Watch [Episode 1](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/) (12:20) for what an LLM is. Nothing is worked by hand there, so the video is the whole job.
2. Watch [Episode 7](../Episode%2007%20-%20The%20Loss%2C%20by%20Hand/) (11:21), then do check 7 above and the three-dots table in its **Worked by hand** section.
3. Watch [Episode 9](../Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/) (16:44), then work the six learning rates in its **Worked by hand** section (κ = 1, start at z = 1) and check 9 above.

That is 40:25 of video. If you have a little more time, the first puzzle of [Episode 11](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/) (a loss curve that goes flat and is not finished) is the one most worth a pencil. The rest of the course will still be there.

## After the checks

Post your worked answers and your predictions in the [community discussions](community.md). Showing your work, including where you got stuck, is the point.

[← Back to the course](../README.md)
