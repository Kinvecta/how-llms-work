# Episode 3 practice: Matrices as Machines

**You need:** a pencil and paper. No calculator needed: every number is small. **Time:** the core problems (1 to 5) take about 20 minutes, and the stretch problems (6 to 8) about 15 more. Problems 9 and 10 are optional.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/RwVAxe58lqE) · [the episode on one page](summary.md)

Same moves as the video, new numbers. The problems start easy and get harder. Write your answer down before you check the answers at the bottom. Read Problem 0 first: it is worked in full. Problem 1 is half worked, so you finish it. Stuck? Each problem has a hint under it.

## Before you start

- Shape rule: (m×k)(k×r) = m×r. The inner sizes must match.
- Each entry of AB is one dot product: row i of A · column j of B.
- A linear layer is h = Wu + β. Each output of Wu is one row of W dotted with u.
- ABu means "apply B first, then A".
- Matrices are written row by row: [[2, 0], [1, 1]] has first row (2, 0) and second row (1, 1).

## Problem 0: worked for you

**The question.** The episode's toy layer has W = [[1, 0, 0], [0, 2, 1]] and β = (0, 1). Feed it cat = (1, 1, 0). What is h = Wu + β?

**Step 1: the shape.** W has 2 rows and 3 columns, so it is 2×3. It takes 3 numbers in (cat has 3) and returns 2 numbers out.

**Step 2: Wu, one row at a time.** Row 1 · cat = 1·1 + 0·1 + 0·0 = 1. Row 2 · cat = 0·1 + 2·1 + 1·0 = 2. So Wu = (1, 2).

**Step 3: add the bias.** (1, 2) + (0, 1) = **(1, 3)**.

## Problems

### Core: problems 1 to 5 (about 20 minutes)

**1. Shape rule.** Half worked: the first one is done for you. For each product, say whether it exists. If it does, give its shape.
- a) (2×3)(3×4). *Done for you:* the inner sizes are 3 and 3, so they match, and the result takes the outer sizes: **2×4**.
- b) (4×2)(2×2). *Your turn:* compare the inner sizes, then write the outer sizes.
- c) (3×2)(3×2). *Your turn:* compare the inner sizes: 2 and what?
- d) (1×3)(3×1). *Your turn:* the same two steps.

> **Hint.** Write the two shapes side by side. The two numbers in the middle must be equal. The two outer numbers are the shape of the result.

Check it live: [Mission 3, "When does a product exist?"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=3). In code: [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb).

**2. Matrix times vector, two ways.** Let W = [[2, 0], [1, 1]] and u = (3, 2).
- a) Find Wu with row-by-row dot products.
- b) Find it again by scaling the columns of W by 3 and 2 and adding them. Do the two ways agree?

> **Hint.** Each output number is one row of W dotted with u. For (b), scale column 1 by 3 and column 2 by 2, then add them.

Check it live: [Mission 1, "Predict Wu"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=1), [Mission 2, "The second number, by columns"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=2). In code: [notebook Step 1](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb).

**3. A linear layer.** Let W = [[1, 2, 0], [0, 1, 1]], β = (1, −1) and u = (2, 1, 3).
- a) What shape is W? What does that say about the sizes of u and the output?
- b) Find Wu, then h = Wu + β.

> **Hint.** W has d_out rows and d columns, so u needs d numbers. Do Wu one row at a time, then add β.

Check it live: [Mission 1, "Predict the layer’s output"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=1). In code: [notebook Step 2](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb), [notebook Step 3](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb).

**4. A product, entry by entry.** Let A = [[1, 2, 0], [0, 1, 3]] (2×3) and B = [[1, 0], [2, 1], [0, 1]] (3×2).
- a) What shape will AB be? Find all four entries.
- b) What shape would BA be?

> **Hint.** Each entry of AB is one row of A dotted with one column of B. Do entry (1, 1) first, then move along.

Check it live: [Mission 1, "Fill in entry (1, 2)"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=1), [Mission 2, "Entry (2, 2)"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=2). In code: [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb).

**5. Predict first: does order matter?** Let S = [[0, 1], [1, 0]] (it swaps the two numbers of a vector) and D = [[2, 0], [0, 1]] (it doubles the first number).
- a) **Before computing**, guess: is SD equal to DS?
- b) Compute SD and DS. Then apply each to u = (3, 5) and say which step happens first in each.

> **Hint.** Work out SD and DS one entry at a time, then apply each to u = (3, 5). The matrix next to u acts first.

Check it live: [Mission 7, "Does order matter?"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#grid&m=7).

### Stretch: problems 6 to 8 (about 15 more minutes)

**6. The whole sentence at once.** Let W = [[1, 0, 1], [2, 1, 0]], β = (0, 1). Three token vectors are stacked as the rows of U = [[1, 1, 0], [0, 2, 1], [3, 0, 1]].
- a) Write Wᵀ and the shape of U Wᵀ.
- b) Find U Wᵀ, then add β to every row.

> **Hint.** Wᵀ turns rows into columns. Each row of U is one token, so do one dot product per row and column. Then add β to every row.

Check it live: [Mission 6, "A whole sentence at once"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#layer&m=6). In code: [notebook Step 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb).

**7. Two layers become one.** Use W from Problem 6 (no bias for the first part) and a second layer W′ = [1, 3] (a 1×2 matrix).
- a) Find the single matrix W′W and its shape.
- b) Check on u = (1, 1, 0): compute W′(Wu), then (W′W)u. Do they agree?
- c) Now keep the bias β = (0, 1) in the first layer. Check that W′(Wu + β) = (W′W)u + W′β on the same u.

> **Hint.** Multiply W′ by W with the shape rule. Then check on u two ways: layer by layer, and with the single matrix.

Check it live: [Mission 5, "Two layers, one number"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=5), [Mission 6, "Now with the bias"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=6). In code: [notebook Step 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb).

**8. Spot the mistake.** A student builds a network with two linear layers and nothing between them: W₁ = [[2, 0], [0, 2]] and then W₂ = [[1, 1], [0, 1]]. They say: "Two layers can learn shapes that one layer cannot, so this has more power."
- a) Find the single matrix W₂W₁.
- b) Test it on u = (1, 3): apply W₁, then W₂, and compare with W₂W₁ u.
- c) What is wrong with the student's claim, and what would make a second layer add power?

> **Hint.** Multiply W₂ by W₁ (the second layer goes on the left). Then test both ways on u = (1, 3).

Check it live: [Mission 5, "Two layers, one number"](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html#product&m=5). In code: [notebook Step 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb).

### From earlier

**9. How alike are two rows? (from Episode 2).** Take the two rows of W from Problem 3: r₁ = (1, 2, 0) and r₂ = (0, 1, 1).
- a) Find r₁ · r₂, ‖r₁‖ and ‖r₂‖.
- b) Find the cosine between the two rows. Do they lean the same way?

> **Hint.** Dot product of the two rows first, then each length, then divide.

### For professionals (optional)

**10. Count the knobs.** A layer takes 768 numbers in and returns 3,072 numbers out: h = Wu + β.
- a) How many numbers does W hold?
- b) How many knobs does the layer have in all, counting β?
- c) Stored at 2 bytes each (Episode 1), how many megabytes is that? (1 MB = 1 million bytes.)

> **Hint.** W has d_out rows and d columns. The bias adds one number per output.

## Answers

**1. Shape rule.**
Compare the inner sizes; the answer takes the outer sizes.
- a) Inner sizes 3 and 3 match. The result is **2×4**.
- b) Inner sizes 2 and 2 match. The result is **4×2**.
- c) Inner sizes 2 and 3 differ. **Undefined.**
- d) Inner sizes 3 and 3 match. The result is **1×1**, a single number (a dot product).

**2. Matrix times vector, two ways.**
- a) Row 1 · u = 2·3 + 0·2 = 6. Row 2 · u = 1·3 + 1·2 = 5. So Wu = **(6, 5)**.
- b) Column 1 of W is (2, 1), column 2 is (0, 1). 3 × (2, 1) = (6, 3) and 2 × (0, 1) = (0, 2). Add: (6 + 0, 3 + 2) = **(6, 5)**. Yes, the two ways agree.

**3. A linear layer.**
- a) W is **2×3**: d_out = 2 rows and d = 3 columns. So u must have 3 numbers (it does) and the output has 2 numbers.
- b) Row 1 · u = 1·2 + 2·1 + 0·3 = 4. Row 2 · u = 0·2 + 1·1 + 1·3 = 4. So Wu = (4, 4). Add the bias: h = (4 + 1, 4 − 1) = **(5, 3)**.

**4. A product, entry by entry.**
- a) (2×3)(3×2) gives **2×2**.
  - (1, 1): row 1 of A · column 1 of B = 1·1 + 2·2 + 0·0 = **5**.
  - (1, 2): row 1 · column 2 = 1·0 + 2·1 + 0·1 = **2**.
  - (2, 1): row 2 · column 1 = 0·1 + 1·2 + 3·0 = **2**.
  - (2, 2): row 2 · column 2 = 0·0 + 1·1 + 3·1 = **4**.

  So AB = **[[5, 2], [2, 4]]**.
- b) (3×2)(2×3) gives **3×3**. AB and BA do not even have the same shape.

**5. Predict first: does order matter?**
- a) Your guess. **Common wrong guess:** they are equal. **The belief behind it:** with ordinary numbers, 3 × 5 = 5 × 3, so multiplication must not care about order. Matrices are machines, and doing one thing and then another is not the same as the other way round.
- b) SD = S times D. Row 1 of S with each column of D: (0·2 + 1·0, 0·0 + 1·1) = (0, 1). Row 2 of S: (1·2 + 0·0, 1·0 + 0·1) = (2, 0). So **SD = [[0, 1], [2, 0]]**. DS: row 1 of D with each column of S: (2·0 + 0·1, 2·1 + 0·0) = (0, 2). Row 2 of D: (0·0 + 1·1, 0·1 + 1·0) = (1, 0). So **DS = [[0, 2], [1, 0]]**. They are **not equal**.

  In SD u, D acts first (right to left): D(3, 5) = (6, 5), then S swaps to **(5, 6)**. Check: SD u = [[0, 1], [2, 0]] (3, 5) = (5, 6). ✓

  In DS u, S acts first: S(3, 5) = (5, 3), then D doubles the first number to **(10, 3)**. Check: DS u = [[0, 2], [1, 0]] (3, 5) = (10, 3). ✓

  Doubling then swapping is a different machine from swapping then doubling.

**6. The whole sentence at once.**
- a) Wᵀ turns rows into columns: **Wᵀ = [[1, 2], [0, 1], [1, 0]]**, which is 3×2. U is 3×3, so U Wᵀ is (3×3)(3×2) = **3×2**: one row per token, two numbers each.
- b) Row 1 of U = (1, 1, 0): · column 1 (1, 0, 1) = 1; · column 2 (2, 1, 0) = 2 + 1 = 3. So row 1 = (1, 3).

  Row 2 = (0, 2, 1): · column 1 = 0 + 0 + 1 = 1; · column 2 = 0 + 2 + 0 = 2. So row 2 = (1, 2).

  Row 3 = (3, 0, 1): · column 1 = 3 + 0 + 1 = 4; · column 2 = 6 + 0 + 0 = 6. So row 3 = (4, 6).

  U Wᵀ = **[[1, 3], [1, 2], [4, 6]]**. Add β = (0, 1) to every row: **[[1, 4], [1, 3], [4, 7]]**.

**7. Two layers become one.**
- a) W′W = [1, 3] times [[1, 0, 1], [2, 1, 0]]. Entry 1: 1·1 + 3·2 = 7. Entry 2: 1·0 + 3·1 = 3. Entry 3: 1·1 + 3·0 = 1. So **W′W = [7, 3, 1]**, shape (1×2)(2×3) = **1×3**.
- b) Wu with u = (1, 1, 0): (1·1 + 0·1 + 1·0, 2·1 + 1·1 + 0·0) = (1, 3). Then W′(1, 3) = 1·1 + 3·3 = **10**. The single matrix: [7, 3, 1] · (1, 1, 0) = 7 + 3 + 0 = **10**. They agree.
- c) Wu + β = (1, 3) + (0, 1) = (1, 4), and W′(1, 4) = 1·1 + 3·4 = **13**. On the other side: (W′W)u = 10 and W′β = 1·0 + 3·1 = 3, so 10 + 3 = **13**. They agree. The two layers collapse into one layer with a combined bias.

**8. Spot the mistake.**
- a) W₂W₁ = [[1, 1], [0, 1]] times [[2, 0], [0, 2]]. Entry (1, 1): 1·2 + 1·0 = 2. (1, 2): 1·0 + 1·2 = 2. (2, 1): 0·2 + 1·0 = 0. (2, 2): 0·0 + 1·2 = 2. So **W₂W₁ = [[2, 2], [0, 2]]**.
- b) W₁u = (2·1 + 0·3, 0·1 + 2·3) = (2, 6). Then W₂(2, 6) = (2 + 6, 0 + 6) = **(8, 6)**. Single matrix: [[2, 2], [0, 2]] (1, 3) = (2 + 6, 0 + 6) = **(8, 6)**. Identical.
- c) The student's premise is wrong here. Two linear layers with nothing between them are one linear layer, so the second adds no power: a stack of linear maps is still one linear map. The extra power comes from a **nonlinearity placed between the layers** (Episode 16).

**9. How alike are two rows? (from Episode 2).**
- a) r₁ · r₂ = 1·0 + 2·1 + 0·1 = **2**. ‖r₁‖ = √(1 + 4 + 0) = √5 ≈ **2.24**. ‖r₂‖ = √(0 + 1 + 1) = √2 ≈ **1.41**.
- b) cos φ = 2 ÷ (√5 × √2) = 2 ÷ √10 ≈ **0.63**, which is an angle of about 51°. The cosine is positive, so the rows lean the same way, but they are far from parallel.

**10. Count the knobs.**
- a) W is 3,072 × 768, so it holds 3,072 × 768 = **2,359,296** numbers.
- b) β has one number per output, 3,072. In all: 2,359,296 + 3,072 = **2,362,368** knobs.
- c) 2,362,368 × 2 bytes = 4,724,736 bytes, about **4.7 MB**. One layer already has over two million knobs; the weight matrix is nearly all of them.
