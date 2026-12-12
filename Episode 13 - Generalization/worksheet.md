# Episode 13 practice: Generalization

**You need:** a pencil and paper. No calculator needed: the few logs you need are in a table in problem 1, and the rest are fractions. **Time:** the core problems (1 to 5) take about 25 minutes, and the stretch problems (6 to 8) about 20 more. Problems 9 and 10 are optional.

**Back to:** the [episode page](README.md) · [watch the video](https://youtu.be/PQ_nZeg30SM) · [the episode on one page](summary.md)

Same methods as the video, new numbers. The problems start easy and get harder. Write your answer down before you check the answers at the bottom. When you finish, the [Part II review](../docs/review-part-2.md) mixes Episodes 7 to 13. Read Problem 0 first: it is worked in full. Problem 1 is half worked, so you finish it. Stuck? Each problem has a hint under it.

## Before you start

- The loss is the mean of one penalty per example. For a word, the penalty is the surprisal, −ln p(the word that came next).
- The **held-out** loss is the same loss on examples the model never trained on.
- **Training loss alone proves very little.** Zero only says the model fits the examples it saw.
- **Three sets:** training (the homework: turns the knobs), validation (the practice exam: makes choices), test (the final exam: read once, at the end).
- **Early stopping:** keep the knobs from the step with the lowest validation loss, not the last step.
- **A charge on big knobs:** add λz² to the loss. Its slope is 2λz. Bigger λ pulls the bottom toward zero.

## Problem 0: worked for you

**The question.** The data alone gives one knob z the loss (z − 2)², with its bottom at 2. Add the charge λz² with λ = 1. Where does the bottom land? Then try λ = 9. (Numbers from the episode.)

**Step 1: the data's slope.** By the power rule, the slope of (z − 2)² is 2(z − 2) = 2z − 4.

**Step 2: the charge's slope.** The slope of λz² is 2λz. With λ = 1 that is 2z.

**Step 3: add the slopes and set the sum to zero.** 2z − 4 + 2z = 4z − 4 = 0, so z = **1**. The bottom moved from 2 to 1.

**Step 4: any λ.** 2z − 4 + 2λz = 0 gives 2z(1 + λ) = 4, so z = 2 ÷ (1 + λ). For λ = 9 that is 2 ÷ 10 = **0.2**. The charge drowns out the data, and the model underfits.

## Problems

### Core: problems 1 to 5 (about 25 minutes)

**1. A held-out loss, by hand.** Half worked: the first two products are done for you. Eight held-out sentences start "The cat sat on the". Four end in mat, two in floor, one in sofa and one in something else (other). Model A gives mat, floor, sofa and other the probabilities 1/2, 1/4, 1/8 and 1/8. Use this table of surprisals:

| p | 1/2 | 1/4 | 1/8 | 1/16 | 1/32 | 7/8 |
|---|---|---|---|---|---|---|
| −ln p | 0.693 | 1.386 | 2.079 | 2.773 | 3.466 | 0.134 |

Multiply each cost by its count, add, and divide by eight. What is model A's held-out loss? Why can no model score lower on these eight sentences?

*Done for you:* mat: 4 × 0.693 = 2.772. floor: 2 × 1.386 = 2.772.

*Your turn:* sofa (1 sentence, probability 1/8) and other (1 sentence, probability 1/8). Then add all four products and divide by 8.

> **Hint.** Multiply each cost by how many sentences end that way, add them up, then divide by 8. For the last question, compare model A's probabilities with the mix of the eight sentences.

Check it live: [Mission 3, "Check 1: two sentences"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=3). In code: [notebook Step 4](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb).

**2. Predict first.** Model B was trained on one sentence that ends in mat. It now gives mat, floor, sofa and other 7/8, 1/32, 1/32 and 1/16. On its one training sentence its loss is 0.134, against model A's 0.693. Before you calculate, guess: on the eight held-out sentences from problem 1, will model B's loss be lower than model A's, about the same, or higher? Write your guess down. Then work it out with the table, and say how many of the eight sentences got cheaper and how many got dearer.

> **Hint.** Guess first. Then redo problem 1 with model B's probabilities. Model B pushed mat up; ask what it had to take away from the other three words.

Check it live: [Mission 1, "Ten steps on one sentence"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=1). In code: [notebook Step 5](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb), [notebook Step 6](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb).

**3. Three dots, three models.** New dots: input 1, label 2; input 2, label 5; input 3, label 6. Find the training loss (the mean squared error) of each model:

- a) the flat line, with one knob, its height. Its best height is the mean of the labels.
- b) the straight line ŷ = 2u + 1/3, the best straight line through these dots.
- c) the curve ŷ = −u² + 6u − 3. Check it at all three inputs.

Rank the three models by training loss.

> **Hint.** Mean squared error: errors, squares, average. The curve has three knobs and three dots: check it at each input.

Check it live: [Mission 1, "Who wins on training loss?"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#dots&m=1). In code: [notebook Step 8](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb), [notebook Step 9](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb), [notebook Step 10](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb).

**4. A new dot.** A fourth dot arrives, one none of the models trained on: input 4, label 8.

- a) What does each model predict at input 4? Which misses by the least? Square each miss.
- b) Was 8 a lucky label? Find the label halfway between the line's prediction and the curve's. For which labels does the line miss by less than the curve? Try label 9 and label 6.

> **Hint.** Find each model's prediction at input 4, then square its miss. For (b), find the label where the line's miss and the curve's miss are equal.

Check it live: [Mission 3, "A new dot arrives"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#dots&m=3), [Mission 4, "The curve's squared miss"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#dots&m=4). In code: [notebook Step 12](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb), [notebook Step 14](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb).

**5. Three sets.** You have 1,000 sentences. You put 200 aside as the test set and split the rest about 80 and 20, as in Goodfellow, Bengio and Courville, *Deep Learning*, §5.3: how many go to training, and how many to validation? Then say which set does each job:

- a) turning the knobs;
- b) choosing between the straight line and the curve;
- c) choosing λ;
- d) deciding when to stop training;
- e) the one score you report at the very end.

> **Hint.** Take the 200 test sentences away first, then split what is left 80 to 20. Each job belongs to exactly one set.

Check it live: [Mission 6, "Which set decides?"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=6). In code: [notebook Step 16](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb).

### Stretch: problems 6 to 8 (about 20 more minutes)

**6. Reading an early-stopping table.** The same kind of run as in the video, on problem 1's language. Mat starts at 0.2 (floor 0.4, sofa 0.2, other 0.2), the model trains on one sentence that ends in mat with learning rate 0.5 (only mat's score moves, as in Episode 9's slider; floor, sofa and other keep their 2:1:1 ratio), and the eight sentences from problem 1 are the validation set. The log:

| step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| p(mat) | 0.200 | 0.272 | 0.349 | 0.426 | 0.498 | 0.560 | 0.613 | 0.658 | 0.695 |
| training | 1.609 | 1.303 | 1.052 | 0.852 | 0.698 | 0.580 | 0.489 | 0.418 | 0.363 |
| validation | 1.436 | 1.330 | 1.261 | 1.224 | 1.213 | 1.220 | 1.239 | 1.266 | 1.296 |

- a) What does the training loss do? What does the validation loss do?
- b) Which step's knobs do you keep? Compare p(mat) there with mat's share of the validation sentences.
- c) Is the kept step's validation loss a fair final score?
- d) Suppose you only checked the validation loss every third step (steps 0, 3 and 6). Which copy would early stopping hand back?

> **Hint.** Read the two rows separately. The validation row has a lowest point. What is p(mat) there, next to mat's 4 of 8 share?

Check it live: [Mission 5, "Keep which step?"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#heldout&m=5). In code: [notebook Step 19](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb), [notebook Step 20](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb).

**7. A charge on a big knob.** The data alone gives one knob z the loss (z − 6)², with its bottom at 6. Add the charge λz².

- a) Write the two slopes: one for the data, one for the charge.
- b) With λ = 1/2, add the slopes, set the sum to zero, and find the new bottom.
- c) In general, where does the bottom land? Find it for λ = 0, 2, 5 and 11.
- d) Which of those λ would you worry makes the model underfit, and which set should choose λ?

> **Hint.** The data's slope comes from the power rule on (z − 6)². The charge's slope is 2λz. Add them and set the sum to zero. For (c), keep λ as a letter.

Check it live: [Mission 1, "λ = 1"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#charge&m=1), [Mission 2, "λ = ¼"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#charge&m=2). In code: [notebook Step 21](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb), [notebook Step 22](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb).

**8. Spot the mistake.** Riley splits the data as in problem 5 and trains four models, with λ = 0, 0.1, 1 and 10. These numbers are made up, to show the idea:

| λ | 0 | 0.1 | 1 | 10 |
|---|---|---|---|---|
| validation loss | 1.50 | 1.33 | 1.34 | 1.58 |
| test loss | 1.52 | 1.31 | 1.29 | 1.60 |

Riley writes:

> I looked at the test loss for all four and λ = 1 is lowest, at 1.29. So I keep λ = 1, and my model's final score is 1.29.

What went wrong? Which λ should Riley keep, chosen the right way, and what should Riley do with the test set?

> **Hint.** Which set may be used to make a choice? Which λ has the lowest validation loss?

In code: [notebook Step 18](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb).

### From earlier

**9. The loss for words (from Episode 7).** Two held-out words get the probabilities 0.4 and 0.1.
- a) Find the loss: the mean surprisal. (−ln 0.4 = 0.916 and −ln 0.1 = 2.303.)
- b) Find the perplexity. Check it with 1 ÷ √(0.4 × 0.1).

> **Hint.** Average the two surprisals. Perplexity is e to that.

### For professionals (optional)

**10. Weight decay as a shrink.** In training, the charge shrinks each knob a little before the usual step: z ← (1 − 2ηλ)·z − η × (the data's slope). Take η = 0.1 and λ = 1.
- a) What fraction of z does the knob keep from the charge on each step?
- b) If the data's slope were zero, what would z = 1 become after 10 steps? (0.8¹⁰ = 0.107.)
- c) The data's slope is 2z − 12, as in Problem 7. Where does z settle?

> **Hint.** Settling means z does not change: put the same z on both sides of the rule and solve.

Check it live: [Mission 5, "Weight decay"](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html#charge&m=5). In code: [notebook Step 24](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb).

## Answers

**1. A held-out loss, by hand.**
The products are 4 × 0.693 = **2.772** (mat), 2 × 1.386 = **2.772** (floor), 1 × 2.079 = **2.079** (sofa) and 1 × 2.079 = **2.079** (other). They add up to **9.702**. Divide by 8: **about 1.213**.

Model A gives exactly the mix of the eight sentences (4, 2, 1 and 1 of 8 are 1/2, 1/4, 1/8 and 1/8). Those are the language's own numbers, so its held-out loss is the entropy of the mix, and no model can score lower here: model A is the yardstick, like the learner in the video.

**2. Predict first.**
Higher. **Common wrong guess:** lower, or about the same. **The belief behind it:** model B's training loss is far below model A's (0.134 against 0.693), so it must be the better model. The products are 4 × 0.134 = **0.536** (mat), 2 × 3.466 = **6.932** (floor), 1 × 3.466 = **3.466** (sofa) and 1 × 2.773 = **2.773** (other). They add up to **13.707**. Divide by 8: **about 1.713**, against model A's 1.213.

The four mat sentences got cheaper (0.693 → 0.134 each); the other four got dearer (floor 1.386 → 3.466, sofa 2.079 → 3.466, other 2.079 → 2.773). Model B won on its one training sentence and lost on the sentences it never saw: a low training loss, on its own, proves very little.

**3. Three dots, three models.**
- a) The height is (2 + 5 + 6) ÷ 3 = **13/3**, about 4.33. The errors, label minus prediction: 2 − 13/3 = **−7/3**, 5 − 13/3 = **2/3**, 6 − 13/3 = **5/3**. Squares: 49/9, 4/9, 25/9. They add to 78/9. Divide by 3: **26/9, about 2.89**.
- b) The line predicts 2 + 1/3 = 7/3, 4 + 1/3 = 13/3 and 6 + 1/3 = 19/3. Errors: **−1/3, 2/3, −1/3**. Squares: 1/9, 4/9, 1/9, which add to 6/9. Divide by 3: **2/9, about 0.22**.
- c) Input 1: −1 + 6 − 3 = **2**. Input 2: −4 + 12 − 3 = **5**. Input 3: −9 + 18 − 3 = **6**. Every dot is hit exactly, so the training loss is **0**. A bending curve with three knobs can always pass through three dots with different inputs.

By training loss alone: the curve (0) wins, then the line (2/9), then the flat line (26/9).

**4. A new dot.**
- a) The flat line predicts **13/3** (about 4.33), as it does everywhere, and misses by 8 − 13/3 = **11/3**. Squared: 121/9, about **13.4**. The line predicts 8 + 1/3 = **25/3** (about 8.33) and misses by **1/3**. Squared: **1/9**, about 0.11. The curve predicts −16 + 24 − 3 = **5** and misses by **3**. Squared: **9**, which is 81 times the line's.

The line misses by the least. The curve had the perfect training score and still loses on the new dot: it bent through the small errors of the first three dots, and those don't repeat. That is overfitting. The flat line can't even fit the dots it trained on: that is underfitting.

- b) Halfway between the curve's 5 and the line's 25/3 is (5 + 25/3) ÷ 2 = **20/3**, about 6.67. For any label above 20/3 the line misses by less. Label 9: the line misses by **2/3**, the curve by **4**. Label 6 is below 20/3: the line misses by **7/3** and the curve by only **1**. The line wins only if the new dot keeps climbing like the first three: one new dot is a tiny test.

**5. Three sets.**
After the test set, 800 are left: **640** for training and **160** for validation. a) Turning the knobs: **training**. b) Line or curve, c) λ and d) when to stop: **validation**, because each is a choice (λ is a hyperparameter, a setting training itself doesn't learn). e) The final score: **test**, read once, at the very end.

**6. Reading an early-stopping table.**
- a) The training loss falls at every step, from 1.609 to 0.363. The validation loss falls until step 4, then climbs, to 1.296 at step 8.
- b) Keep **step 4**, where the validation loss is lowest, at **1.213**. There p(mat) is **0.498**, almost exactly mat's share of the validation sentences, 4 of 8 = 0.5. That 1.213 matches model A's yardstick from problem 1. From step 5 on, every step pushes mat past 0.5, toward the one training sentence and away from the language: the model is memorizing.
- c) No. Step 4 was chosen because its validation loss was lowest, so that score flatters it a little. A fair final score comes from a test set, read once.
- d) The checks at steps 0, 3 and 6 give 1.436, 1.224 and 1.239. The lowest is at step 3, so early stopping hands back **step 3's copy**. It never saw step 4. Checking more often finds a better copy, at the cost of more checks.

**7. A charge on a big knob.**
- a) The data's slope is **2z − 12** (the power rule, as in Episode 5). The charge's slope is **2λz**.
- b) With λ = 1/2 the charge's slope is z, so the sum is 2z − 12 + z = **3z − 12**. That is zero at **z = 4**. (Check: the total (z − 6)² + ½z² is 13.5 at z = 3, **12** at z = 4 and 13.5 at z = 5.) The charge pulled the bottom from 6 to 4, a third of the way to zero.
- c) Set 2z − 12 + 2λz = 0. Then 2z(1 + λ) = 12, so the bottom is **6 ÷ (1 + λ)**. λ = 0: **6** (no charge). λ = 2: **2**. λ = 5: **1**. λ = 11: **1/2**.
- d) λ = 11 pulls the bottom from 6 to 1/2: the charge drowns out the data, and the model underfits. λ is a hyperparameter, so the **validation set** chooses it.

**8. Spot the mistake.**
Riley made a choice with the test set: λ = 1 won partly because its test score got lucky, so 1.29 flatters it and is not a fair final score.

Chosen the right way, with the validation set, Riley keeps **λ = 0.1** (validation loss **1.33**, the lowest). Then the test set is read once, for that one model: 1.31 in this made-up table. But Riley has already seen all four test scores, so this test set is no longer untouched: say so, or keep back fresh data as a new test set.

**9. The loss for words (from Episode 7).**
- a) (0.916 + 2.303) ÷ 2 = 3.219 ÷ 2 = 1.6095, about **1.61 nats**.
- b) e<sup>1.609</sup> = **5.0**. Check: 0.4 × 0.1 = 0.04, √0.04 = 0.2, and 1 ÷ 0.2 = **5**. Same.

**10. Weight decay as a shrink.**
- a) 1 − 2 × 0.1 × 1 = **0.8**.
- b) 0.8¹⁰ = **0.107**. With no data pushing back, the charge alone shrinks a knob to about a tenth in ten steps.
- c) z = 0.8z − 0.1(2z − 12) = 0.8z − 0.2z + 1.2 = 0.6z + 1.2. So 0.4z = 1.2 and z = **3**. That is 6 ÷ (1 + λ) with λ = 1, the bottom you found in Problem 7.
