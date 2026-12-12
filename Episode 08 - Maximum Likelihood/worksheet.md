# Episode 8 practice: Maximum Likelihood

**You need:** a pencil, paper and about 20 minutes. No calculator: every log value you need is in the tables below.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/u1bSbpKfF6g) · [the episode on one page](summary.md)

Same methods as the video, new numbers. Work in order, easy to hard, and write each answer before you open the Answers at the bottom. Logs here are natural logs, so everything is in nats. The word probabilities are made up for practice.

| p | 0.20 | 0.25 | 0.40 | 0.50 | 0.80 |
|---|:--:|:--:|:--:|:--:|:--:|
| −ln p | 1.609 | 1.386 | 0.916 | 0.693 | 0.223 |

| Number | 2 | 10 | 2π ≈ 6.283 |
|---|:--:|:--:|:--:|
| ln of it | 0.693 | 2.303 | 1.838 |

## Problems

**1. Two roads to one number.** Two models read the same two observed words. Model 1 gives them probabilities 0.50 and 0.50. Model 2 gives them 0.80 and 0.50. For each model:

- (a) Road 1: multiply to get the likelihood, take −ln, divide by N = 2.
- (b) Road 2: find each word's surprisal, then average.

Do the roads agree? Which model has the higher likelihood, and which has the lower loss?

**2. Three words, with logs.** A model gives three observed words probabilities 0.50, 0.25 and 0.50.

- (a) What is the likelihood (the product)?
- (b) Add the logs: ln 0.50 + ln 0.25 + ln 0.50.
- (c) Flip the sign and divide by N = 3. What is the loss?

**3. Predict first.** Model P gives two observed words probabilities 0.40 and 0.50 (the video's second model). Model Q gives them 0.25 and 0.80. Before you compute any logs, predict: which model has the lower loss? Then work out both losses and see.

**4. Sum or mean.** A text of N = 4 words has surprisals adding up to 3.2 nats.

- (a) What is the sum loss, and what is the mean loss?
- (b) The gradient of the mean loss for one knob is 0.5. What is the gradient of the sum for that knob?
- (c) For a text of 1,000,000 words, how many times bigger is the sum's gradient than the mean's?

**5. Why a computer uses logs.** A text has 100 words, and the model gives every observed word probability 0.50.

- (a) The likelihood is 0.50¹⁰⁰. It is about 7.9 × 10⁻³¹, far too small to work with. Use logs instead: find the log likelihood, the sum of 100 copies of ln 0.50.
- (b) Divide by N and flip the sign. What is the loss? Does it depend on how long the text is?

**6. The bell curve, τ = 1.** Assume y = ŷ + Gaussian noise with spread τ = 1. Then −ln p(y) = ½ ln(2π) + (y − ŷ)² ÷ 2. Three dots (u, y): (1, 1), (2, 2), (3, 6). Line A is ŷ = 2u − 1. Line B is ŷ = 2.5u − 2.

- (a) Find ½ ln(2π), the constant.
- (b) For each line, write the miss y − ŷ at each dot, and the negative log likelihood of each dot.
- (c) Add the three. Which line has the higher likelihood?

**7. A different spread, τ = 2.** Now τ = 2, so −ln p(y) = ½ ln(2π · 2²) + (y − ŷ)² ÷ (2 · 2²). Note ½ ln(2π · 4) = ½ ln 2π + ln 2.

- (a) Find the new constant.
- (b) What does a miss of 2 pay?
- (c) Total for lines A and B on the same three dots. Does the winner change?

**8. Spot the mistake.** A learner says: "My model's loss on the training text is 0.05 nats. That is tiny, so the model is good." On brand-new text, the same model gives the observed words probability about 0.10. What is wrong with the learner's claim? Find the surprisal on the new text.

<details>
<summary><strong>Answers</strong> (try the problems first)</summary>

**1.**

- Model 1. Road 1: 0.50 × 0.50 = **0.25**; −ln 0.25 = 1.386; ÷ 2 = **0.693**. Road 2: (0.693 + 0.693) ÷ 2 = **0.693**.
- Model 2. Road 1: 0.80 × 0.50 = **0.40**; −ln 0.40 = 0.916; ÷ 2 = **0.458**. Road 2: (0.223 + 0.693) ÷ 2 = 0.916 ÷ 2 = **0.458**.

The roads agree. Model 2 has the higher likelihood (0.40 against 0.25) and the lower loss (0.458 against 0.693). Higher likelihood, lower loss.

**2.**

- (a) 0.50 × 0.25 × 0.50 = **0.0625**.
- (b) ln 0.50 + ln 0.25 + ln 0.50 = −0.693 − 1.386 − 0.693 = **−2.772**. (Check: 0.0625 = 1/16, and ln 16 = 4 × 0.693 = 2.772.)
- (c) Flip the sign: 2.772. Divide by 3: **0.924 nats**.

**3.** Prediction: **a tie**. The two likelihoods are 0.40 × 0.50 = 0.20 and 0.25 × 0.80 = 0.20, the same, and the same likelihood means the same loss. Check:

- Model P: 0.916 + 0.693 = **1.609**, and 1.609 ÷ 2 ≈ **0.805**.
- Model Q: 1.386 + 0.223 = **1.609**, and 1.609 ÷ 2 ≈ **0.805**.

Both sums equal −ln 0.20 = 1.609, and 0.805 is the loss the video gives for this likelihood. One model is lopsided and one is even, but the loss only sees the product.

**4.**

- (a) Sum loss: **3.2 nats**. Mean loss: 3.2 ÷ 4 = **0.8 nats**.
- (b) The sum's gradient is N times the mean's: 4 × 0.5 = **2.0**.
- (c) **1,000,000** times bigger. Dividing by N keeps the loss and its gradient the same size however long the text is, which is why the step size η is set against the mean.

**5.**

- (a) Log likelihood = 100 × ln 0.50 = 100 × (−0.693) = **−69.3**. Easy to write, and a computer can hold it.
- (b) Flip the sign: 69.3. Divide by N = 100: **0.693 nats**. No, it does not depend on the length: every word pays the same 0.693, and the mean is 0.693 whether the text has 100 words or a million.

**6.**

- (a) ½ × 1.838 = **0.919**.
- (b) Line A (ŷ = 2u − 1): predictions 1, 3, 5. Misses 0, −1, 1. Negative log likelihood of each dot: 0.919 + 0 = **0.919**; 0.919 + 1² ÷ 2 = **1.419**; **1.419**. Line B (ŷ = 2.5u − 2): predictions 0.5, 3, 5.5. Misses 0.5, −1, 0.5. Negative log likelihoods: 0.919 + 0.5² ÷ 2 = 0.919 + 0.125 = **1.044**; **1.419**; **1.044**.
- (c) Line A: 0.919 + 1.419 + 1.419 = **3.757**. Line B: 1.044 + 1.419 + 1.044 = **3.507**. Lower negative log likelihood means higher likelihood, so **line B** wins. The constant is the same for both lines, so only half the sum of squared errors decides, and line B is the least-squares line for these dots (problem 3 of the Episode 7 worksheet).

**7.**

- (a) ½ ln 2π + ln 2 = 0.919 + 0.693 = **1.612**.
- (b) A miss of 2 pays 1.612 + 2² ÷ 8 = 1.612 + 0.5 = **2.112**.
- (c) Three constants: 3 × 1.612 = 4.836. Squared errors add to 2 for line A and 1.5 for line B, and each is divided by 8. Line A: 4.836 + 2 ÷ 8 = 4.836 + 0.25 = **5.086**. Line B: 4.836 + 1.5 ÷ 8 = 4.836 + 0.1875 ≈ **5.024**. Line B still wins. With τ fixed, the winner does not move, and it is still the least-squares line.

**8.** A low training loss only says the model fits the text it has already seen. A model can memorize its training text and still do badly on text it has never seen. Here, on new text, a probability of 0.10 costs −ln 0.10 = ln 10 = **2.303 nats** per word, far above 0.05. Whether a model does well on new data is a separate question (generalization, Episode 13).

</details>
