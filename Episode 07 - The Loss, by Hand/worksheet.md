# Episode 7 practice: The Loss, by Hand

**You need:** a pencil, paper and about 20 minutes. No calculator: every log value you need is in the tables below.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/ia7aFhn_20k) · [the episode on one page](summary.md)

Same methods as the video, new numbers. Work in order, easy to hard, and write each answer before you open the Answers at the bottom. Logs here are natural logs, so surprisal −ln p is in nats.

| Number | 2 | 3 | 5 | 10 |
|---|:--:|:--:|:--:|:--:|
| ln of it | 0.693 | 1.099 | 1.609 | 2.303 |

| p | 0.25 | 0.50 | 0.64 |
|---|:--:|:--:|:--:|
| −ln p | 1.386 | 0.693 | 0.446 |

The word probabilities below are made up for practice, like the video's illustrative numbers.

## Problems

**1. Inference.** A model is ŷ = Wu + β with its knobs set to W = 2 and β = −1. A new input arrives: u = 4. What does the model output? Is this training or inference? Did W or β change?

**2. Mean squared error, line A.** Three dots (u, y): (1, 1), (2, 2), (3, 6), so N = 3. Line A is W = 2, β = −1. Make a table: prediction ŷ, error y − ŷ, and its square for each dot. Add the squares, divide by N. What is the MSE?

**3. Line B.** Same dots. Line B is W = 2.5, β = −2. Do the same table. What is its MSE? Which line is better, A or B? Notice how many dots each line hits exactly.

**4. Can anything beat line B?** Line B is the least-squares fit for these dots. Try line C, W = 2.5, β = −1.5. Find its MSE. Does it beat line B?

**5. Cross-entropy collapses.** After a prefix, a model gives four words these probabilities: blue 0.50, red 0.20, green 0.20, other 0.10. The observed word is red, so the target is one-hot: 1 for red and 0 for the rest.

- (a) Write the cross-entropy −Σ q ln p as four terms and cross out the ones that vanish.
- (b) Find the value in nats. Use ln 5 from the table.

**6. The loss for words, and perplexity.** A batch has two observed words. The model gave them probability 0.25 and 0.64.

- (a) Find each word's surprisal from the table.
- (b) Find the loss, the mean of the two surprisals.
- (c) Perplexity is e raised to the loss. You are given e^0.916 ≈ 2.50. Check it another way: perplexity should equal 1 ÷ √(0.25 × 0.64).

**7. Predict first.** Now the model changes. The first word's probability rises from 0.25 to 0.50, and the second word's probability falls from 0.64 to 0.50. One word got better, one got worse. Before you compute, predict: does the loss go up, go down, or stay the same? Then compute the new loss and compare it with your answer to problem 6(b).

**8. Spot the mistake.** A learner says: "The model's top choice was floor at 0.60, and floor was the observed word. The model was right, so there is nothing to penalize. The loss for this word is 0." What is wrong? Find the real value. (You can get −ln 0.60 from the table: it is ln 10 − ln 6, and ln 6 = ln 2 + ln 3.)

<details>
<summary><strong>Answers</strong> (try the problems first)</summary>

**1.** ŷ = 2 × 4 − 1 = 8 − 1 = **7**. This is **inference**: the model is run with its knobs held fixed. Neither W nor β changed. Training is what changes the knobs, to make the loss small.

**2.** Line A: ŷ = 2u − 1.

| u | y | Prediction ŷ | Error y − ŷ | Square |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 1 | 2 × 1 − 1 = 1 | 0 | 0 |
| 2 | 2 | 2 × 2 − 1 = 3 | 2 − 3 = −1 | 1 |
| 3 | 6 | 2 × 3 − 1 = 5 | 6 − 5 = 1 | 1 |

Sum of squares: 0 + 1 + 1 = 2. Divide by N = 3: **MSE = 2/3 ≈ 0.667**.

**3.** Line B: ŷ = 2.5u − 2.

| u | y | Prediction ŷ | Error y − ŷ | Square |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 1 | 2.5 − 2 = 0.5 | 0.5 | 0.25 |
| 2 | 2 | 5 − 2 = 3 | −1 | 1 |
| 3 | 6 | 7.5 − 2 = 5.5 | 0.5 | 0.25 |

Sum of squares: 0.25 + 1 + 0.25 = 1.5. Divide by 3: **MSE = 0.5**. Line B is better. Line A hits one dot exactly and line B hits none, yet line B has the smaller loss. Line A pays 1 + 1 = 2 for its two misses of 1. Line B has one miss of 1 and two misses of 0.5, and a miss of 0.5 costs only 0.25 once squared. Hitting dots exactly is not what counts; the total of the squares is.

**4.** Line C: ŷ = 2.5u − 1.5 predicts 1, 3.5 and 6. Errors: 0, −1.5, 0. Squares: 0, 2.25, 0. Sum 2.25. Divide by 3: **MSE = 0.75**. That is worse than line B's 0.5. No other W and β does better than line B, because it is the least-squares fit.

**5.**

- (a) −(0 · ln 0.50 + 1 · ln 0.20 + 0 · ln 0.20 + 0 · ln 0.10). Three terms are multiplied by zero and vanish, so only −ln 0.20 is left.
- (b) −ln 0.20 = ln 5 (since 0.20 = 1/5) = **1.609 nats**. This is the surprisal of the observed word. Only the probability on the word that actually came next matters.

**6.**

- (a) −ln 0.25 = **1.386**. −ln 0.64 = **0.446**.
- (b) Loss = (1.386 + 0.446) ÷ 2 = 1.832 ÷ 2 = **0.916 nats**.
- (c) Perplexity = e^0.916 ≈ **2.50**. Check: 0.25 × 0.64 = 0.16, √0.16 = 0.4, and 1 ÷ 0.4 = **2.50**. Same.

**7.** Prediction: **down**. Surprisal rises steeply as a probability gets small, so the first word's gain counts for more than the second word's loss. New surprisals: −ln 0.50 = 0.693 for both words. Loss = (0.693 + 0.693) ÷ 2 = **0.693 nats**, below 0.916, so the loss went **down**. The first word's surprisal fell by 1.386 − 0.693 = 0.693; the second word's rose by only 0.693 − 0.446 = 0.247.

**8.** The loss is a penalty that training pushes down. It is not a count of wrong answers. Even when the model is right, any probability below 1 on the observed word still pays. −ln 0.60 = ln 10 − ln 6 = 2.303 − (0.693 + 1.099) = 2.303 − 1.792 = **0.511 nats**. Only a probability of 1 on the observed word gives a loss of 0.

</details>
