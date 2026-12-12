# Ready-to-paste opening posts

These are thirteen opening posts for the **Episode work** discussion category, one per episode. Creating a discussion needs someone signed in to GitHub, so the repository owner pastes them in by hand. For each one: open [Discussions](https://github.com/Kinvecta/how-llms-work/discussions) → **New discussion** → category **Episode work**, copy the title into the title box, copy everything in the block into the body box, and post. The category must exist first, and it must be named exactly "Episode work" so that the [form](../.github/DISCUSSION_TEMPLATE/episode-work.yml) is used.

Each body asks for a prediction first and keeps the answer folded away, so that readers can try before they look. All numbers come from the episode's own page.

## Episode 1

**Title:** `Episode 1: What an LLM Really Is. Show your work`

**Body:**

````markdown
Episode 1 is [What an LLM Really Is](https://youtu.be/ZJ4BbrnXBRo) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

After "The cat sat on the", GPT-2 small gives a probability to each of its 50,257 tokens. Before you check: where do you think "mat" ranks, and what do you think the top token is? Is it first, somewhere in the middle, or near the end?

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

"Mat" is rank **31**, with 0.40%. The top token is "floor" at 7.6%, then "bed" 6.5%, "couch" 5.4%, "ground" 5.2%, "edge" 4.8%. The model computes a distribution; it does not look up a stored sentence.

</details>
````

## Episode 2

**Title:** `Episode 2: Numbers as Geometry: Vectors. Show your work`

**Body:**

````markdown
Episode 2 is [Numbers as Geometry: Vectors](https://youtu.be/onxRHQlY-TI) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

cat = (1, 1, 0), mat = (1, 0, 0), tired = (0, 0, 1). Which pair is more alike by cosine? Then triple cat to (3, 3, 0): predict which changes, the dot product with mat or the cosine.

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

cat and mat: cos ≈ 0.71 (45°); cat and tired: 0 (90°). With cat′ = (3, 3, 0) the dot product with mat goes from 1 to 3 and the cosine stays 0.71.

</details>
````

## Episode 3

**Title:** `Episode 3: Matrices as Machines. Show your work`

**Body:**

````markdown
Episode 3 is [Matrices as Machines](https://youtu.be/RwVAxe58lqE) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2003%20-%20Matrices%20as%20Machines/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

W = [[1, 0, 0], [0, 2, 1]], β = (0, 1), u = cat = (1, 1, 0). Predict Wu + β, and the shape of W. Then, with a second layer W′ = [1, 1] and no bias, predict W′(W cat) before you work it.

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

W cat = (1, 2), so Wu + β = (1, 3), and W is 2×3. W′(W cat) = W′(1, 2) = 3, which is the same as the single matrix W′W = [1, 2, 1] applied to cat. Two linear layers collapse into one.

</details>
````

## Episode 4

**Title:** `Episode 4: Probability, Entropy and Perplexity. Show your work`

**Body:**

````markdown
Episode 4 is [Probability, Entropy and Perplexity](https://youtu.be/WAzPH6pRwUc) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

Without working it out: is softmax of (0, 1, 2) the same as softmax of (5, 6, 7)? Predict, then do both by hand and give the three probabilities.

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

Same: 0.090, 0.245, 0.665. Adding 5 multiplies every term and the total by e⁵, which cancels. Only differences between scores matter.

</details>
````

## Episode 5

**Title:** `Episode 5: Derivatives and the Chain Rule. Show your work`

**Body:**

````markdown
Episode 5 is [Derivatives and the Chain Rule](https://youtu.be/gYxNFd3bLk8) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

The slope of z² between z = 3 and z = 3 + step, for steps of 1, 0.1 and 0.01: predict the three numbers, and the number they are closing in on.

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

7, 6.1 and 6.01, closing in on 6. Each one is 2z plus the step, which is why the power rule gives 2 × 3 = 6.

</details>
````

## Episode 6

**Title:** `Episode 6: The Gradient and the Step. Show your work`

**Body:**

````markdown
Episode 6 is [The Gradient and the Step](https://youtu.be/5emurxC67Mw) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

On the bowl f = z₁² + 2z₂² at (1, 1) the height is 3. You step against the gradient by 0.1, and then by 1. Predict: does the bigger step always land lower? Give both new heights.

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

The gradient is (2, 4). η = 0.1 lands at (0.8, 0.6), height 1.36 (down). η = 1 lands at (−1, −3), height 19 (up). The height along the step is 3 − 20η + 36η², which is below 3 only for 0 < η < 0.556.

</details>
````

## Episode 7

**Title:** `Episode 7: The Loss, by Hand. Show your work`

**Body:**

````markdown
Episode 7 is [The Loss, by Hand](https://youtu.be/ia7aFhn_20k) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

Three dots (1, 2), (2, 4), (3, 5). Line A (W = 2, β = 0) hits two dots exactly and misses one by 1. Line B (W = 1.5, β = 2/3) misses all three. Predict which has the smaller mean squared error before you work either.

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

Line A: (0 + 0 + 1) ÷ 3 = 1/3 ≈ 0.333. Line B: (1/36 + 4/36 + 1/36) ÷ 3 = 1/18 ≈ 0.056, six times smaller. Line B is the least-squares fit.

</details>
````

## Episode 8

**Title:** `Episode 8: Maximum Likelihood, by Hand. Show your work`

**Body:**

````markdown
Episode 8 is [Maximum Likelihood, by Hand](https://youtu.be/u1bSbpKfF6g) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2008%20-%20Maximum%20Likelihood/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2008%20-%20Maximum%20Likelihood/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

A model gives two observed words the probabilities 0.30 and 0.60. Multiply them, take minus the natural log, divide by 2. Predict first: will it match the loss from averaging the two surprisals in Episode 7?

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

0.30 × 0.60 = 0.18; −ln 0.18 = 1.715; ÷ 2 = 0.857. Yes, the same as (1.204 + 0.511) ÷ 2. Maximizing the likelihood is minimizing this loss.

</details>
````

## Episode 9

**Title:** `Episode 9: Gradient Descent, Part 1: The Learning Rate, by Hand. Show your work`

**Body:**

````markdown
Episode 9 is [Gradient Descent, Part 1: The Learning Rate, by Hand](https://youtu.be/9H0EDfR4wFo) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

In the valley f(z) = z², each step is z ← (1 − 2η) z. Start at z = 1 with η = 1.25. Predict the first three values of z, and say for which η it settles.

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

The factor is −1.5, so z goes −1.5, 2.25, −3.375: it bounces and blows up. It settles exactly when 0 < η < 1/κ, here 0 < η < 1. At η = 1 it bounces between −1 and 1 forever.

</details>
````

## Episode 10

**Title:** `Episode 10: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches. Show your work`

**Body:**

````markdown
Episode 10 is [Gradient Descent, Part 2: Mean vs Sum, and Mini-batches](https://youtu.be/775cpR2pelw) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

Line A, same dots, same step size 0.1. Written as a mean, one step takes the loss from 1/3 to about 0.133. Predict: if the loss is written as a sum instead, is the walk calm or not? Why? The gradients of the three dots are (0, 0), (0, 0) and (6, 2): what are the mean and the sum?

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

Not calm. With the sum, the loss goes 0.333, 1.2, 5.95, 31.7. The mean of the gradients is (2, 2/3) and the sum is (6, 2): same direction, exactly 3 times longer. A step size on the sum acts like 3 times that step size on the mean, past the safe limit of about 0.18.

</details>
````

## Episode 11

**Title:** `Episode 11: Where Gradient Descent Gets Stuck. Show your work`

**Body:**

````markdown
Episode 11 is [Where Gradient Descent Gets Stuck](https://youtu.be/eEh0VeqEbX4) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

On the saddle z₁² − z₂² with η = 0.25, start at (1, 0.001). The loss falls from 1 and stays within 0.01 of zero from step 4 to step 11. Predict: has training finished? When does z₂ pass 1?

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

No. Each step halves z₁ and multiplies z₂ by 1.5 (the factor 1 + 2η is above 1 for every η above zero). z₂ passes 1 at step 18 and the loss is about −2.2. A flat curve says the steps have stopped helping, not why.

</details>
````

## Episode 12

**Title:** `Episode 12: Momentum, by Hand. Show your work`

**Body:**

````markdown
Episode 12 is [Momentum, by Hand](https://youtu.be/NdmZ15SWEsU) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

The flat stretch: slope 0.001, η = 0.1, γ = 0.9. The push is 0.0001. Counting in ten-thousandths, predict v after steps 1, 2 and 3, and the level v settles at.

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

v goes 1, 1.9, 2.71 (that is, 0.0001, 0.00019, 0.000271). It levels off at push ÷ (1 − γ) = 10, ten times the walker's step. A distance of 1 takes 1,009 steps, against 10,000 for the walker.

</details>
````

## Episode 13

**Title:** `Episode 13: Generalization. Show your work`

**Body:**

````markdown
Episode 13 is [Generalization](https://youtu.be/PQ_nZeg30SM) ([episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2013%20-%20Generalization/), [notebook](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb)).

This thread is for your worked answers and your predictions. Predict first, then check.

**Predict first**

Ten training steps on one sentence that ends in "mat" take the training loss from 1.204 to 0.016. Before the ten steps, the loss on twenty new sentences that start the same way was 1.335. Predict: after the ten steps, is the loss on those twenty sentences lower, about the same, or higher?

**How to reply**

1. Write your prediction as a reply before you open the answer. A wrong prediction is useful.
2. Then post your worked answer, with the steps, even if it is short.
3. Say where you got stuck, if you did. That helps the next reader most.

Please put anything that gives away an answer inside a folded block, so others can try first:

```
<details><summary>My answer</summary>

your steps here

</details>
```

<details><summary>The answer on the episode page (open after you have predicted)</summary>

Higher: 3.624, more than two and a half times where it started. The model learned one sentence by heart. By hand, the products for the twenty sentences add up to about 72.5, and 72.5 ÷ 20 = 3.625 (3.624 unrounded). A low training loss, on its own, proves very little.

</details>
````

[← Back to community](community.md)
