# Episode 2 practice: Numbers as Geometry, Vectors

**You need:** a pencil, paper and about 20 minutes. A calculator helps with square roots.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/onxRHQlY-TI) · [the episode on one page](summary.md)

Same three formulas as the video, new numbers. The problems start easy and get harder. Write your answer down before you open the answers at the bottom.

## Before you start

- Dot product: a · b = a₁b₁ + a₂b₂ + a₃b₃ (multiply matching entries, then add). Its geometric form is a · b = ‖a‖ ‖b‖ cos φ.
- Norm (length): ‖a‖ = √(a · a)
- Cosine similarity: cos φ = a · b ÷ (‖a‖ × ‖b‖)
- Useful angles: cos 0° = 1, cos 45° ≈ 0.71, cos 60° = 0.5, cos 90° = 0, cos 180° = −1.

## Problems

**1. Dot products (easy).** Let u = (2, 1, 3), v = (1, 4, 0) and w = (0, 0, 5).
- a) u · v
- b) v · w
- c) What does a dot product of zero tell you about the angle between two vectors?

**2. Signs.** Let p = (1, 2), q = (−2, 1) and r = (−1, −2).
- a) p · q
- b) p · r
- c) For each answer, say whether the two arrows lean the same way, are perpendicular, or point against each other.

**3. Norms.** Find the length of each vector. Each answer is a whole number.
- a) (3, 4, 0)
- b) (2, 2, 1)
- c) (1, 1, 1, 1). This one has four numbers, so d = 4.

**4. Cosine and angle.** Let a = (1, 1, 0) and b = (0, 1, 1).
- a) Find a · b, ‖a‖ and ‖b‖.
- b) Find cos φ, then the angle φ.
- c) Two other vectors have lengths 3 and 4, and the angle between them is 60°. Use the geometric form to find their dot product.

**5. Predict first: the scaling test.** Keep b = (0, 1, 1) and replace a with 4a = (4, 4, 0).
- a) **Before computing anything**, guess: does the dot product change? Does the cosine change?
- b) Now compute both and check your guess.

**6. Which is "most alike"?** Your query is q = (1, 1, 0). Two candidates are A = (1, 1, 0) and B = (6, 0, 6).
- a) Compute q · A and q · B. Which one does the raw dot product prefer?
- b) Compute cos φ for each. (Hint: ‖B‖ = √72 = 6√2.) Which does cosine prefer?
- c) Which candidate points in exactly the same direction as q?

**7. Spot the mistake.** In GPT-2's last layer, a few "rogue" coordinates can be huge. Here is a toy version. Two words have vectors x = (100, 1, −1) and y = (100, −1, 1). A student computes the cosine and says: "It is almost exactly 1, so these two words mean almost the same thing."
- a) Compute the cosine. Is the student's number right?
- b) Now drop the first coordinate and look only at (1, −1) and (−1, 1). What is their cosine?
- c) What is wrong with the student's conclusion?

## Answers

<details>
<summary><strong>Show the answers</strong> (try the problems first)</summary>

**1. Dot products.**
- a) u · v = 2·1 + 1·4 + 3·0 = 2 + 4 + 0 = **6**.
- b) v · w = 1·0 + 4·0 + 0·5 = **0**.
- c) Zero means the vectors are **perpendicular** (φ = 90°), because a · b = ‖a‖ ‖b‖ cos φ and cos 90° = 0. (This holds when neither vector is all zeros.)

**2. Signs.**
- a) p · q = 1·(−2) + 2·1 = −2 + 2 = **0**.
- b) p · r = 1·(−1) + 2·(−2) = −1 − 4 = **−5**.
- c) p · q = 0: **perpendicular**. p · r = −5 is negative: the arrows point **against** each other. (Here r = −p, so they point in exactly opposite directions.) A positive answer would mean they lean the same way.

**3. Norms.** Dot the vector with itself, then take the square root.
- a) 3·3 + 4·4 + 0·0 = 9 + 16 + 0 = 25, so √25 = **5**.
- b) 2·2 + 2·2 + 1·1 = 4 + 4 + 1 = 9, so √9 = **3**.
- c) 1 + 1 + 1 + 1 = 4, so √4 = **2**. The rule does not care how many numbers there are.

**4. Cosine and angle.**
- a) a · b = 1·0 + 1·1 + 0·1 = **1**. ‖a‖ = √(1 + 1 + 0) = **√2 ≈ 1.41**. ‖b‖ = √(0 + 1 + 1) = **√2 ≈ 1.41**.
- b) cos φ = 1 ÷ (√2 × √2) = 1 ÷ 2 = **0.5**. The angle with cosine 0.5 is **φ = 60°**.
- c) 3 × 4 × cos 60° = 12 × 0.5 = **6**.

**5. Predict first: the scaling test.**
- a) Your guess.
- b) 4a · b = 4·0 + 4·1 + 0·1 = **4**. Before, a · b was 1, so the dot product is **four times bigger**. ‖4a‖ = √(16 + 16 + 0) = √32 = 4√2 ≈ 5.66. cos φ = 4 ÷ (4√2 × √2) = 4 ÷ 8 = **0.5**, the **same** as before. The dot product grows with length; the cosine divides the lengths out, so only direction is left. This is the scaling test from the video, and it is why we divide by the lengths.

**6. Which is "most alike"?**
- a) q · A = 1·1 + 1·1 + 0·0 = **2**. q · B = 1·6 + 1·0 + 0·6 = **6**. The raw dot product prefers **B**, only because B is long.
- b) ‖q‖ = √2, ‖A‖ = √2, ‖B‖ = 6√2. cos(q, A) = 2 ÷ (√2 × √2) = 2 ÷ 2 = **1**. cos(q, B) = 6 ÷ (√2 × 6√2) = 6 ÷ 12 = **0.5**. Cosine prefers **A**.
- c) **A**: its cosine is 1, so the angle is 0°. B is a long vector pointing 60° away (cosine 0.5). When you want "how alike in direction", use cosine, not the raw dot product.

**7. Spot the mistake.**
- a) x · y = 100·100 + 1·(−1) + (−1)·1 = 10,000 − 1 − 1 = 9,998. ‖x‖ = ‖y‖ = √(10,000 + 1 + 1) = √10,002 ≈ 100.01. cos φ = 9,998 ÷ (√10,002 × √10,002) = 9,998 ÷ 10,002 ≈ **0.9996**. The student's number is right: the cosine is almost 1.
- b) (1, −1) · (−1, 1) = −1 − 1 = −2. Both have norm √2, so cos φ = −2 ÷ 2 = **−1**. Without the huge first coordinate, they point in exactly opposite directions.
- c) The number is right; the conclusion is wrong. One enormous coordinate dominates the cosine and hides everything else. That is the rogue-dimension effect the episode reports for GPT-2's last layer (Ethayarajh, 2019; Timkey and van Schijndel, 2021): two random words can score a cosine near 1. A high cosine is a lead to check, not proof of similar meaning.

</details>
