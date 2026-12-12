# Episode 2 practice: Numbers as Geometry: Vectors

**You need:** a pencil, paper and a calculator for square roots. **Time:** the core problems (1 to 5) take about 20 minutes, and the stretch problems (6 and 7) about 10 more. Problems 8 and 9 are optional.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/onxRHQlY-TI) · [the episode on one page](summary.md)

Same three formulas as the video, new numbers. The problems start easy and get harder. Write your answer down before you check the answers at the bottom. Read Problem 0 first: it is worked in full. Problem 1 is half worked, so you finish it. Stuck? Each problem has a hint under it.

## Before you start

- Dot product: a · b = a₁b₁ + a₂b₂ + a₃b₃ (multiply matching entries, then add). Its geometric form is a · b = ‖a‖ ‖b‖ cos φ.
- Norm (length): ‖a‖ = √(a · a)
- Cosine similarity: cos φ = a · b ÷ (‖a‖ × ‖b‖)
- Useful angles: cos 0° = 1, cos 45° ≈ 0.71, cos 60° = 0.5, cos 90° = 0, cos 180° = −1.

## Problem 0: worked for you

**The question.** The episode's toy vectors are cat = (1, 1, 0) and mat = (1, 0, 0). How alike are they in direction? Find the dot product, both lengths, the cosine and the angle.

**Step 1: dot product.** Multiply matching entries, then add: cat · mat = 1·1 + 1·0 + 0·0 = **1**.

**Step 2: lengths.** ‖cat‖ = √(1·1 + 1·1 + 0·0) = √2 ≈ **1.41**. ‖mat‖ = √(1·1 + 0·0 + 0·0) = **1**.

**Step 3: cosine.** cos φ = 1 ÷ (√2 × 1) = 1 ÷ 1.41 ≈ **0.71**.

**Step 4: angle.** The angle whose cosine is 0.71 is **φ = 45°**. It is in the list of useful angles above.

## Problems

### Core: problems 1 to 5 (about 20 minutes)

**1. Dot products.** Half worked: the first products are done for you. Let u = (2, 1, 3), v = (1, 4, 0) and w = (0, 0, 5).
- a) u · v. *Done for you:* 2·1 + 1·4 = 2 + 4 = 6. *Your turn:* the last product is 3·0. Add it on.
- b) v · w. *Done for you:* the first product is 1·0 = 0. *Your turn:* do 4·0 and 0·5, then add all three.
- c) What does a dot product of zero tell you about the angle between two vectors?

> **Hint.** Multiply matching entries, then add the products. For (c), look at a · b = ‖a‖ ‖b‖ cos φ and ask which factor has to be zero.

In code: [notebook Step 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb).

**2. Signs.** Let p = (1, 2), q = (−2, 1) and r = (−1, −2).
- a) p · q
- b) p · r
- c) For each answer, say whether the two arrows lean the same way, are perpendicular, or point against each other.

> **Hint.** Same multiply-and-add as Problem 1. For (c), think about the sign of cos φ when the angle is below 90°, exactly 90°, and above 90°.

Check it live: [Mission 2, "Opposite arrows"](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=2), [Mission 3, "Zero means what?"](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=3). In code: [notebook Step 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb).

**3. Norms.** Find the length of each vector. Each answer is a whole number.
- a) (3, 4, 0)
- b) (2, 2, 1)
- c) (1, 1, 1, 1). This one has four numbers, so d = 4.

> **Hint.** Dot the vector with itself, then take the square root.

Check it live: [Mission 1, "How long is (3, 4)?"](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=1). In code: [notebook Step 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb).

**4. Cosine and angle.** Let a = (1, 1, 0) and b = (0, 1, 1).
- a) Find a · b, ‖a‖ and ‖b‖.
- b) Find cos φ, then the angle φ.
- c) Two other vectors have lengths 3 and 4, and the angle between them is 60°. Use the geometric form to find their dot product.

> **Hint.** Dot product first, then both lengths, then divide. For (c), use the geometric form of the dot product.

Check it live: [Mission 6, "The geometric form"](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#shadow&m=6). In code: [notebook Step 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb).

**5. Predict first: the scaling test.** Keep b = (0, 1, 1) and replace a with 4a = (4, 4, 0).
- a) **Before computing anything**, guess: does the dot product change? Does the cosine change?
- b) Now compute both and check your guess.

> **Hint.** Ask which parts of the cosine formula grow when a is stretched: the top, the bottom, or both?

Check it live: [Mission 2, "Four times the cat"](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#bend&m=2). In code: [notebook Step 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb).

### Stretch: problems 6 and 7 (about 10 more minutes)

**6. Which is "most alike"?** Your query is q = (1, 1, 0). Two candidates are c₁ = (1, 1, 0) and c₂ = (6, 0, 6). (The playground calls them A and B.)
- a) Compute q · c₁ and q · c₂. Which one does the raw dot product prefer?
- b) Compute cos φ for each. (Note: ‖c₂‖ = √72 = 6√2.) Which does cosine prefer?
- c) Which candidate points in exactly the same direction as q?

> **Hint.** Do the dot product with each candidate, then the cosine with each. Compare what each measure rewards.

Check it live: [Mission 3, "The long candidate"](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#bend&m=3).

**7. Spot the mistake.** In GPT-2's last layer, a few "rogue" coordinates can be huge. Here is a toy version. Two words have vectors x = (100, 1, −1) and y = (100, −1, 1). A student computes the cosine and says: "It is almost exactly 1, so these two words mean almost the same thing."
- a) Compute the cosine. Is the student's number right?
- b) Now drop the first coordinate and look only at (1, −1) and (−1, 1). What is their cosine?
- c) What is wrong with the student's conclusion?

> **Hint.** Work out x · y and the two lengths. Then drop the first coordinate and look at what is left.

Check it live: [Mission 4, "The student’s cosine"](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#bend&m=4), [Mission 6, "What is wrong?"](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html#bend&m=6).

### From earlier

**8. A sentence is a product (from Episode 1).** A toy model reads "the dog ran" one token at a time and gives each token this probability given the tokens before it: the 0.20, dog 0.50, ran 0.25.
- a) What is the probability of the whole text?
- b) Why is it smaller than every one of the three factors?

> **Hint.** The chain rule: multiply the three numbers, one at a time.

### For professionals (optional)

**9. Search with unit-length vectors.** A search tool stores every document as a vector scaled to length 1, and scales the query to length 1 too. Take the query q = (1, 1, 0) and the document c₂ = (6, 0, 6) from Problem 6.
- a) Scale each to length 1 (divide each by its own length).
- b) Take the dot product of the two scaled vectors. Which earlier number does it equal?
- c) Why would a tool do this?

> **Hint.** Divide each vector by its own length. Then take the dot product of the two new vectors.

## Answers

**1. Dot products.**
- a) u · v = 2·1 + 1·4 + 3·0 = 2 + 4 + 0 = **6**.
- b) v · w = 1·0 + 4·0 + 0·5 = **0**.
- c) Zero means the vectors are **perpendicular** (φ = 90°), because a · b = ‖a‖ ‖b‖ cos φ and cos 90° = 0. (This holds when neither vector is all zeros.)

**2. Signs.**
- a) p · q = 1·(−2) + 2·1 = −2 + 2 = **0**.
- b) p · r = 1·(−1) + 2·(−2) = −1 − 4 = **−5**.
- c) p · q = 0: **perpendicular**. p · r = −5 is negative: the arrows point **against** each other. (Here r = −p, so they point in exactly opposite directions.) A positive answer would mean they lean the same way.

**3. Norms.**
Dot the vector with itself, then take the square root.
- a) 3·3 + 4·4 + 0·0 = 9 + 16 + 0 = 25, so √25 = **5**.
- b) 2·2 + 2·2 + 1·1 = 4 + 4 + 1 = 9, so √9 = **3**.
- c) 1 + 1 + 1 + 1 = 4, so √4 = **2**. The rule does not care how many numbers there are.

**4. Cosine and angle.**
- a) a · b = 1·0 + 1·1 + 0·1 = **1**. ‖a‖ = √(1 + 1 + 0) = **√2 ≈ 1.41**. ‖b‖ = √(0 + 1 + 1) = **√2 ≈ 1.41**.
- b) cos φ = 1 ÷ (√2 × √2) = 1 ÷ 2 = **0.5**. The angle with cosine 0.5 is **φ = 60°**.
- c) 3 × 4 × cos 60° = 12 × 0.5 = **6**.

**5. Predict first: the scaling test.**
- a) Your guess. **Common wrong guess:** both change, because the vector changed. **The belief behind it:** a vector four times as long is a different thing, so everything computed from it must change too. Only the dot product does. The direction did not change, and the cosine measures only direction.
- b) 4a · b = 4·0 + 4·1 + 0·1 = **4**. Before, a · b was 1, so the dot product is **four times bigger**. ‖4a‖ = √(16 + 16 + 0) = √32 = 4√2 ≈ 5.66. cos φ = 4 ÷ (4√2 × √2) = 4 ÷ 8 = **0.5**, the **same** as before. The dot product grows with length; the cosine divides the lengths out, so only direction is left. This is the scaling test from the video, and it is why we divide by the lengths.

**6. Which is "most alike"?**
- a) q · c₁ = 1·1 + 1·1 + 0·0 = **2**. q · c₂ = 1·6 + 1·0 + 0·6 = **6**. The raw dot product prefers **c₂**, only because c₂ is long.
- b) ‖q‖ = √2, ‖c₁‖ = √2, ‖c₂‖ = 6√2. cos(q, c₁) = 2 ÷ (√2 × √2) = 2 ÷ 2 = **1**. cos(q, c₂) = 6 ÷ (√2 × 6√2) = 6 ÷ 12 = **0.5**. Cosine prefers **c₁**.
- c) **c₁**: its cosine is 1, so the angle is 0°. c₂ is a long vector pointing 60° away (cosine 0.5). When you want "how alike in direction", use cosine, not the raw dot product.

**7. Spot the mistake.**
- a) x · y = 100·100 + 1·(−1) + (−1)·1 = 10,000 − 1 − 1 = 9,998. ‖x‖ = ‖y‖ = √(10,000 + 1 + 1) = √10,002 ≈ 100.01. cos φ = 9,998 ÷ (√10,002 × √10,002) = 9,998 ÷ 10,002 ≈ **0.9996**. The student's number is right: the cosine is almost 1.
- b) (1, −1) · (−1, 1) = −1 − 1 = −2. Both have norm √2, so cos φ = −2 ÷ 2 = **−1**. Without the huge first coordinate, they point in exactly opposite directions.
- c) The number is right; the conclusion is wrong. One enormous coordinate dominates the cosine and hides everything else. That is the rogue-dimension effect the episode reports for GPT-2's last layer (Ethayarajh, 2019; Timkey and van Schijndel, 2021): two random words can score a cosine near 1. A high cosine is a lead to check, not proof of similar meaning.

**8. A sentence is a product (from Episode 1).**
- a) 0.20 × 0.50 = 0.10, then 0.10 × 0.25 = **0.025**.
- b) Every factor is below 1, so each new token makes the product smaller. That is why long sentences get tiny probabilities, and why Episode 4 switches to logs.

**9. Search with unit-length vectors.**
- a) ‖q‖ = √2, so q̂ = (1/√2, 1/√2, 0) ≈ (0.707, 0.707, 0). ‖c₂‖ = 6√2, so ĉ₂ = (1/√2, 0, 1/√2) ≈ (0.707, 0, 0.707).
- b) q̂ · ĉ₂ = 0.707 × 0.707 + 0 + 0 = **0.5**. That is cos(q, c₂) from Problem 6.
- c) Once every vector has length 1, the lengths in the cosine formula are both 1, so the plain dot product **is** the cosine. A fast dot-product search then ranks by direction alone, and a long document no longer wins just for being long.
