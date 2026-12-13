# Episode 7 practice: The Loss, by Hand

**You need:** a pencil and paper. No calculator: every log value you need is in the tables below. **Time:** the core problems (1 to 5) take about 20 minutes, and the stretch problems (6 to 8) about 15 more. Problems 9 and 10 are optional.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/ia7aFhn_20k) · [the episode on one page](summary.md)

Same methods as the video, new numbers. The problems start easy and get harder. Write your answer down before you check the answers at the bottom. Logs here are natural logs, so surprisal −ln p is in nats. Read Problem 0 first: it is worked in full. Problem 1 is half worked, so you finish it. Stuck? Each problem has a hint under it.

## Before you start

| Number | 2 | 3 | 5 | 10 |
|---|:--:|:--:|:--:|:--:|
| ln of it | 0.693 | 1.099 | 1.609 | 2.303 |

| p | 0.25 | 0.50 | 0.64 |
|---|:--:|:--:|:--:|
| −ln p | 1.386 | 0.693 | 0.446 |

The word probabilities below are made up for practice, like the video's illustrative numbers.

## Problem 0: worked for you

**The question.** After "The cat sat on the", a model gives the observed word "mat" probability 0.30. A second observed word gets 0.60. Find the loss on these two words and the perplexity. (Numbers from the episode. Use ln 2 = 0.693, ln 3 = 1.099 and ln 10 = 2.303.)

**Step 1: the surprisal of mat.** −ln 0.30 = ln 10 − ln 3 = 2.303 − 1.099 = **1.204 nats**.

**Step 2: the surprisal of the second word.** −ln 0.60 = ln 10 − ln 6, and ln 6 = ln 2 + ln 3 = 1.792. So 2.303 − 1.792 = **0.511 nats**.

**Step 3: the loss is the mean.** (1.204 + 0.511) ÷ 2 = 1.715 ÷ 2 = **0.857 nats**.

**Step 4: perplexity.** e<sup>0.857</sup> = **2.36**.

## Problems

### Core: problems 1 to 5 (about 20 minutes)

**1. Inference.** Half worked: the first step is done for you. A model is ŷ = Wu + β with its knobs set to W = 2 and β = −1. A new input arrives: u = 4.
- a) What does the model output? *Done for you:* W × u = 2 × 4 = 8. *Your turn:* now add β.
- b) Is this training or inference? Did W or β change?

> **Hint.** Put u into ŷ = Wu + β with the knobs as given. Training would change the knobs: ask whether anything did.

In code: [notebook Part 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb).

**2. Mean squared error, line A.** Three dots (u, y): (1, 1), (2, 2), (3, 6), so N = 3. Line A is W = 2, β = −1. Make a table: prediction ŷ, error y − ŷ, and its square for each dot. Add the squares, divide by N. What is the MSE?

> **Hint.** Make a table: prediction, error y − ŷ, square. The MSE is the mean of the squares.

Check it live: [Mission 2, "Line A, by hand"](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=2). In code: [notebook Step 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb).

**3. Line B.** Same dots. Line B is W = 2.5, β = −2. Do the same table. What is its MSE? Which line is better, A or B? Notice how many dots each line hits exactly.

> **Hint.** Same table, new line. Count how many dots each line hits exactly, then compare the two MSEs.

Check it live: [Mission 3, "Which line is better?"](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=3). In code: [notebook Step 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb), [notebook Step 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb).

**4. Can anything beat line B?** Line B is the least-squares fit for these dots. Try line C, W = 2.5, β = −1.5. Find its MSE. Does it beat line B?

> **Hint.** Same table again for line C. Compare its MSE with line B's.

Check it live: [Mission 5, "Line C"](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#squares&m=5). In code: [notebook Step 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb).

**5. Cross-entropy collapses.** After a prefix, a model gives four words these probabilities: blue 0.50, red 0.20, green 0.20, other 0.10. The observed word is red, so the target is one-hot: 1 for red and 0 for the rest.

- a) Write the cross-entropy −Σ q ln p as four terms and cross out the ones that vanish.
- b) Find the value in nats. Use ln 5 from the table.

> **Hint.** Only the term whose target is 1 survives. Which word is that, and what probability did it get?

Check it live: [Mission 1, "One term, by hand"](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=1). In code: [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb).

### Stretch: problems 6 to 8 (about 15 more minutes)

**6. The loss for words, and perplexity.** A batch has two observed words. The model gave them probability 0.25 and 0.64.

- a) Find each word's surprisal from the table.
- b) Find the loss, the mean of the two surprisals.
- c) Perplexity is e raised to the loss. You are given e<sup>0.916</sup> ≈ 2.50. Check it another way: perplexity should equal 1 ÷ √(0.25 × 0.64).

> **Hint.** Find each word's surprisal from the table, then average them. For (c), the other route is 1 ÷ √(p₁ × p₂).

Check it live: [Mission 2, "One term is not the loss"](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=2), [Mission 3, "Perplexity"](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=3). In code: [notebook Step 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb).

**7. Predict first.** Now the model changes. The first word's probability rises from 0.25 to 0.50, and the second word's probability falls from 0.64 to 0.50. One word got better, one got worse. Before you compute, predict: does the loss go up, go down, or stay the same? Then compute the new loss and compare it with your answer to problem 6(b).

> **Hint.** Think about the shape of −ln p: it is steep when p is small. Predict first, then compute the new loss.

Check it live: [Mission 4, "Push one term up"](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=4). In code: [notebook Step 7](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb).

**8. Spot the mistake.** A learner says:

> The model's top choice was floor at 0.60, and floor was the observed word. The model was right, so there is nothing to penalize. The loss for this word is 0.

What is wrong? Find the real value. (You can get −ln 0.60 from the table: it is ln 10 − ln 6, and ln 6 = ln 2 + ln 3.)

> **Hint.** The loss on one word is its surprisal, −ln p. Ask which probability makes −ln p exactly zero, and whether 0.60 is it.

Check it live: [Mission 5, "Right, and still paying"](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html#words&m=5). In code: [notebook Step 10](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb).

### From earlier

**9. Perplexity again (from Episode 4).** A model gave two observed tokens the probabilities 0.20 and 0.05.
- a) Find the average surprisal. (ln 2 = 0.693, ln 5 = 1.609, ln 10 = 2.303, and 0.05 = 1/20.)
- b) Find the perplexity. Check it with 1 ÷ √(0.20 × 0.05).
- c) What does Episode 7 call that average surprisal?

> **Hint.** −ln 0.20 = ln 5. And −ln 0.05 = ln 20 = ln 2 + ln 10.

### For professionals (optional)

**10. What does a loss number mean?** GPT-2 small has a vocabulary of 50,257 tokens (Episode 1). A model that knows nothing gives every token the same probability.
- a) What probability does each token get, and what loss (mean surprisal) does that model score? Use ln 50,257 = 10.825.
- b) What is its perplexity?
- c) Your training log shows a loss of 2.10 nats per token. What perplexity is that, and what does it say next to part (b)? (e<sup>2.10</sup> = 8.17.)

> **Hint.** A know-nothing model gives each of the 50,257 tokens the probability 1/50,257. Surprisal is −ln p, and perplexity is e to the loss.

## Answers

**1. Inference.**
ŷ = 2 × 4 − 1 = 8 − 1 = **7**. This is **inference**: the model is run with its knobs held fixed. Neither W nor β changed. Training is what changes the knobs, to make the loss small.

**2. Mean squared error, line A.**
Line A: ŷ = 2u − 1.

| u | y | Prediction ŷ | Error y − ŷ | Square |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 1 | 2 × 1 − 1 = 1 | 0 | 0 |
| 2 | 2 | 2 × 2 − 1 = 3 | 2 − 3 = −1 | 1 |
| 3 | 6 | 2 × 3 − 1 = 5 | 6 − 5 = 1 | 1 |

Sum of squares: 0 + 1 + 1 = 2. Divide by N = 3: **MSE = 2/3 ≈ 0.667**.

**3. Line B.**
Line B: ŷ = 2.5u − 2.

| u | y | Prediction ŷ | Error y − ŷ | Square |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 1 | 2.5 − 2 = 0.5 | 0.5 | 0.25 |
| 2 | 2 | 5 − 2 = 3 | −1 | 1 |
| 3 | 6 | 7.5 − 2 = 5.5 | 0.5 | 0.25 |

Sum of squares: 0.25 + 1 + 0.25 = 1.5. Divide by 3: **MSE = 0.5**. Line B is better. Line A hits one dot exactly and line B hits none, yet line B has the smaller loss. Line A pays 1 + 1 = 2 for its two misses of 1. Line B has one miss of 1 and two misses of 0.5, and a miss of 0.5 costs only 0.25 once squared. Hitting dots exactly is not what counts; the total of the squares is.

**4. Can anything beat line B?**
Line C: ŷ = 2.5u − 1.5 predicts 1, 3.5 and 6. Errors: 0, −1.5, 0. Squares: 0, 2.25, 0. Sum 2.25. Divide by 3: **MSE = 0.75**. That is worse than line B's 0.5. No other W and β does better than line B, because it is the least-squares fit.

**5. Cross-entropy collapses.**
- a) −(0 · ln 0.50 + 1 · ln 0.20 + 0 · ln 0.20 + 0 · ln 0.10). Three terms are multiplied by zero and vanish, so only −ln 0.20 is left.
- b) −ln 0.20 = ln 5 (since 0.20 = 1/5) = **1.609 nats**. This is the surprisal of the observed word. Only the probability on the word that actually came next matters.

**6. The loss for words, and perplexity.**
- a) −ln 0.25 = **1.386**. −ln 0.64 = **0.446**.
- b) Loss = (1.386 + 0.446) ÷ 2 = 1.832 ÷ 2 = **0.916 nats**.
- c) Perplexity = e<sup>0.916</sup> ≈ **2.50**. Check: 0.25 × 0.64 = 0.16, √0.16 = 0.4, and 1 ÷ 0.4 = **2.50**. Same.

**7. Predict first.**
It goes **down**. **Common wrong guess:** the loss stays the same, or goes up, because one word got better and one got worse. **The belief behind it:** the two changes cancel, as if a gain and a loss of probability cost the same. They do not: −ln p is steep when p is small, so the first word's gain counts for more than the second word's loss. New surprisals: −ln 0.50 = 0.693 for both words. Loss = (0.693 + 0.693) ÷ 2 = **0.693 nats**, below 0.916, so the loss went **down**. The first word's surprisal fell by 1.386 − 0.693 = 0.693; the second word's rose by only 0.693 − 0.446 = 0.247.

**8. Spot the mistake.**
The loss is a penalty that training pushes down. It is not a count of wrong answers. Even when the model is right, any probability below 1 on the observed word still pays. −ln 0.60 = ln 10 − ln 6 = 2.303 − (0.693 + 1.099) = 2.303 − 1.792 = **0.511 nats**. Only a probability of 1 on the observed word gives a loss of 0.

**9. Perplexity again (from Episode 4).**
- a) −ln 0.20 = ln 5 = 1.609. −ln 0.05 = ln 20 = 0.693 + 2.303 = 2.996. The average is (1.609 + 2.996) ÷ 2 = 4.605 ÷ 2 = **2.303 nats**.
- b) Perplexity = e<sup>2.303</sup> = **10**. Check: 0.20 × 0.05 = 0.01, √0.01 = 0.1, and 1 ÷ 0.1 = **10**. Same.
- c) **The loss** (for words, in nats). Perplexity is just e to the loss.

**10. What does a loss number mean?**
- a) Each token gets **1/50,257**. Every word pays −ln(1/50,257) = ln 50,257 = **10.825 nats**, so the loss is 10.825.
- b) e<sup>10.825</sup> = **50,257**: the perplexity of a know-nothing model is the size of the vocabulary.
- c) e<sup>2.10</sup> = **8.17**. The trained model is about as unsure as if it were choosing among 8 equally likely tokens, instead of 50,257. That is how much the training bought.
