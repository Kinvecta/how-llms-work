# Episode 4 practice: Probability, Entropy and Perplexity

**You need:** a pencil, paper, a calculator with ln and eˣ keys, and about 20 minutes.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/WAzPH6pRwUc) · [the episode on one page](summary.md)

Same steps as the video, new numbers. The problems start easy and get harder. Write your answer down before you open the answers at the bottom. Logs are natural logs (ln), so surprisal is measured in nats. Keep 3 decimal places; your last digit may differ from ours by 1 because of rounding.

## Before you start

- e = 2.718, e² = 7.389, e⁻² = 1 ÷ e² = 0.135
- ln 2 = 0.693, ln 3 = 1.099, ln 5 = 1.609, ln 10 = 2.303
- Logs of fractions: ln(1/x) = −ln x, so ln 0.5 = −ln 2 = −0.693. Logs of products: ln(ab) = ln a + ln b, so ln 8 = 3 × ln 2 = 2.079.
- Softmax: softmax(h)ᵢ = exp(hᵢ) ÷ (sum of all the exp(hⱼ))
- Surprisal of p: −ln p. Entropy: H = −Σ pᵢ ln pᵢ. Perplexity of observed text: e to the average surprisal.
- Bits instead of nats: divide nats by ln 2 = 0.693.

## Problems

**1. The chain rule and logs (easy).** A model reads a short text of three tokens and gives them these next-token probabilities: 0.5, then 0.2, then 0.1.
- a) What is the probability of the whole text?
- b) Add the three natural logs ln 0.5 + ln 0.2 + ln 0.1. What do you notice when you compare it to ln of your answer to (a)?

**2. Softmax by hand.** The scores are h = (0, 0, 1).
- a) Write exp of each score.
- b) Add them.
- c) Divide each by the sum. Check that your three answers add to 1.

**3. Predict first: the shift check.** Take the scores h = (2, 0). Now add 10 to every score, so h = (12, 10).
- a) **Before computing**, guess: do the softmax probabilities change?
- b) Check it. First find softmax of (2, 0). Then use the stable form: subtract the largest score, 12, from each of (12, 10) and take softmax of the result.

**4. Surprisal.** For each probability, find the surprisal in nats. Then give bits for (a), (b) and (d).
- a) p = 0.5
- b) p = 0.25
- c) p = 1
- d) p = 0.1

**5. Entropy, term by term.** Model C has three outcomes with probabilities 0.5, 0.25, 0.25.
- a) For each outcome write p × (−ln p) and add them to get H in nats.
- b) Convert to bits.
- c) A model that spread its probability evenly over the same three outcomes would have entropy ln 3. Which model has the lower entropy?

**6. Perplexity.**
- a) One observed token has probability 0.25. What is its perplexity?
- b) Two observed tokens have probabilities 0.5 and 0.125. Find the average surprisal, then the perplexity.
- c) Use the three tokens from Problem 1 (0.5, 0.2, 0.1). Find the average surprisal, then the perplexity. (Your answer from 1b helps.)

**7. Perplexity and "number of choices".** For one distribution, e^H (e to its entropy) is the number of equally likely choices that would give the same entropy.
- a) A model spreads its probability evenly over 6 outcomes. Find its entropy in nats, then e^H.
- b) Find e^H for Model C from Problem 5. Is it exactly 3? Why or why not?

**8. Spot the mistake.** A model is 94% sure the next word is "rain". It gives 0.02 to each of the three other words ("snow", "hail", "sleet"). Its entropy works out to 0.293 nats. A student says: "The next word turned out to be 'snow'. This model's perplexity on that word is e^0.293 = 1.34, so it did very well."
- a) Check the entropy: add up the four terms p × (−ln p). You will need −ln 0.94 = 0.062 and −ln 0.02 = 3.912.
- b) What is the model's real perplexity on the word "snow"?
- c) What did the student do wrong?

## Answers

<details>
<summary><strong>Show the answers</strong> (try the problems first)</summary>

**1. The chain rule and logs.**
- a) Multiply the factors: 0.5 × 0.2 = 0.1, then 0.1 × 0.1 = **0.01**.
- b) ln 0.5 = −0.693, ln 0.2 = −1.609, ln 0.1 = −2.303. Sum = **−4.605**. And ln 0.01 = −ln 100 = −2 × 2.303 = **−4.605**. They match: the log of a product is the sum of the logs. That is why we switch to logs: products of probabilities shrink fast, and sums are easier to handle.

**2. Softmax by hand.**
- a) e⁰ = 1, e⁰ = 1, e¹ = 2.718.
- b) 1 + 1 + 2.718 = **4.718**.
- c) 1 ÷ 4.718 = **0.212**; 1 ÷ 4.718 = **0.212**; 2.718 ÷ 4.718 = **0.576**. Check: 0.212 + 0.212 + 0.576 = 1.000. The two equal scores get equal probability, and the biggest score gets the biggest share.

**3. Predict first: the shift check.**
- a) Your guess.
- b) softmax of (2, 0): e² = 7.389 and e⁰ = 1. Sum = 8.389. Probabilities: 7.389 ÷ 8.389 = **0.881** and 1 ÷ 8.389 = **0.119**.

  Stable form: subtract 12 from (12, 10) to get (0, −2). e⁰ = 1 and e⁻² = 0.135. Sum = 1.135. Probabilities: 1 ÷ 1.135 = **0.881** and 0.135 ÷ 1.135 = **0.119**. Same answer. Adding 10 multiplies every exponential, top and bottom, by the same e¹⁰, which cancels. Only the differences between scores matter. That is why real code subtracts the largest score first: e¹² is already about 160,000, and big scores make the exponentials overflow, while e⁰ = 1 is always safe.

**4. Surprisal.**
- a) −ln 0.5 = **0.693 nats**. In bits: 0.693 ÷ 0.693 = **1 bit**.
- b) −ln 0.25 = **1.386 nats**. In bits: 1.386 ÷ 0.693 = **2 bits**.
- c) −ln 1 = **0**, in nats and in bits. A certain outcome carries no surprise.
- d) −ln 0.1 = **2.303 nats**. In bits: 2.303 ÷ 0.693 ≈ **3.32 bits**.

  Rarer outcomes are more surprising.

**5. Entropy, term by term.**
- a) 0.5 × 0.693 = 0.3465. 0.25 × 1.386 = 0.3465. 0.25 × 1.386 = 0.3465. Sum: **H = 1.040 nats** (if you rounded each term to 0.347 first, you get 1.041; that is rounding, not a mistake).
- b) 1.040 ÷ 0.693 = **1.5 bits**.
- c) ln 3 = 1.099 nats, so **Model C has the lower entropy** (1.040 against 1.099): its probabilities are less evenly spread, so on average it is less surprised. The even spread has the highest entropy possible for three outcomes.

**6. Perplexity.**
- a) Surprisal = −ln 0.25 = 1.386 nats. Perplexity = e^1.386 = **4**. For one token, perplexity is just 1 ÷ p = 1 ÷ 0.25 = 4.
- b) Surprisals: −ln 0.5 = 0.693 and −ln 0.125 = ln 8 = 2.079. Average = (0.693 + 2.079) ÷ 2 = **1.386 nats**. Perplexity = e^1.386 = **4**. Check by the other route: 1 ÷ √(0.5 × 0.125) = 1 ÷ √0.0625 = 1 ÷ 0.25 = 4. ✓
- c) Surprisals: 0.693 + 1.609 + 2.303 = 4.605. Average = 4.605 ÷ 3 = **1.535 nats**. Perplexity = e^1.535 = **4.64**. Check: the text's probability is 0.01, and 1 ÷ 0.01^(1/3) = 4.64. ✓

**7. Perplexity and "number of choices".**
- a) Six equal outcomes, each 1/6: H = 6 × (1/6) × ln 6 = ln 6 = ln 2 + ln 3 = **1.792 nats**, and e^1.792 = **6**. For an even spread, e^H is exactly the number of choices.
- b) e^1.040 = **2.83**, not 3. The outcomes are unequal, so it behaves like about 2.83 equally likely choices. "Number of choices" is exact only when the probabilities are all equal.

**8. Spot the mistake.**
- a) For "rain": 0.94 × 0.062 = 0.058. Each "other" word: 0.02 × (−ln 0.02) = 0.02 × 3.912 = 0.0782, and there are three of them: 3 × 0.0782 = 0.235. Total: 0.058 + 0.235 = **0.293 nats**. The student's entropy is right, and it is low, so the model is very sure.
- b) Perplexity on one observed token is 1 ÷ p. The model gave "snow" 0.02, so perplexity = 1 ÷ 0.02 = **50**.
- c) The student used e to the model's own entropy, instead of the surprisal of the word that actually came. Entropy only describes how spread out the model's own probabilities are. Perplexity on text uses the probability the model gave to what really happened. A model can be very sure and very wrong: low entropy is confidence, not correctness.

</details>
