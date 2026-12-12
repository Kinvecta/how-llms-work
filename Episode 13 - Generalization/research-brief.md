# Episode 13: Generalization

**Series:** How Large Language Models Work: From Math to Transformers
**Runtime:** 20:33
**Companion:** Colab notebook "Episode 13 - Generalization" (the cold open's ten steps; where the leftover probability went; both held-out losses by hand; check 1; Episode 7's three dots with the flat line, line B and the curve, the curve's three knobs solved from the dots, the new dot and "was 8 lucky?"; three sets and the made-up peeking example; the early-stopping run; the charge and its bottom 2 ÷ (1 + λ); check 2; the myth check; the three try-it exercises with hidden answers; a "Going further" section on perplexity, bias and variance, more on the charge, and dropout; every number asserted).

> **Note.** Generalization was promised early: Episode 8 warned that a low training loss only says the model fits what it has already seen. Episode 8's video calls this topic "episode ten"; gradient descent then became three episodes (9, 10 and 11) and momentum got its own (12), so it is Episode 13. The course is 35 episodes; nothing is renumbered by this episode.
>
> **Format.** Predict-then-reveal, as in Episodes 10 to 12: four questions each end with a few seconds of silence before the answer (three guesses and one "your turn" step), and two longer checks ask the viewer to pause (a held-out set of two sentences; three true-or-false statements).

---

## Goal

By the end of this episode, viewers should be able to:

1. Say why a low training loss, on its own, proves very little.
2. Work out a held-out loss by hand: multiply each cost by its count, add, and divide.
3. Explain, with three dots and a new one, why a model with a training loss of zero can still lose, and tell underfitting from overfitting.
4. Say what the training, validation and test sets are each for, and why choosing with a set makes its score flatter the winner.
5. Read a validation log and pick a step by early stopping.
6. Find the bottom of a loss with a charge on the knob, and say why too much charge underfits.
7. Weigh the myth "close training and held-out loss means nothing was memorized" against the evidence.

## Running examples

Three toys (see "What is illustrative").

- **The four-word model (Model A, introduced in Episode 4; used again in Episode 9).** After "The cat sat on the", the toy language gives mat 0.30, floor 0.20, sofa 0.15 and other 0.35. Episode 9's slider turns only mat's score; the other three keep their old ratio. One training sentence, ending in mat. Twenty held-out sentences in the language's mix: 6 mat, 4 floor, 3 sofa, 7 other.
- **Episode 7's three dots.** (1, 2), (2, 4), (3, 5), with a new dot (4, 8) that no model trains on.
- **One knob with a charge.** The data's loss (z − 2)², with its bottom at 2, plus the charge λz².

The series sentence, "The cat sat on the mat because it was tired," is not used for a calculation in this episode; it returns in the outro, for Episode 14.

## Notation and words

| Symbol or word | Meaning |
|---|---|
| knob, parameter | A number the model can turn; parameter is the formal word |
| model | A function with knobs |
| loss | The mean of one penalty per example (Episode 7). "Penalty" is used only in this sense |
| surprisal | The penalty for a word: −ln p(the word that came next) |
| training set, training loss | The examples that turn the knobs, and the loss on them |
| held out, held-out loss | Examples kept aside, and the same loss worked out on them. No step is ever taken on them |
| validation set | The practice exam: held out, and used to make choices |
| test set | The final exam: held out, and read once, at the end |
| training set (as the homework) | The student picture's name for the set that turns the knobs |
| hyperparameter | A setting training itself doesn't learn: which model, the learning rate, when to stop, λ |
| the learner | The model before the ten steps: it gives exactly the language's numbers, was never trained, and is our yardstick |
| the memorizer | The model after the ten steps |
| the flat line, line B, the curve | Part 2's three models, with one, two and three knobs. The curve is a parabola |
| u | The input ("u = input" on screen) |
| the charge, λz² | An extra term on a big knob. Often called a penalty, but it looks only at the knob, never at an example |
| λ (lambda) | How hard we charge |
| weight decay | The charge in training: it shrinks the knobs a little before each usual step |
| early stopping | Keep the knobs from the step with the lowest validation loss |
| underfitting | In plain words: the model can't even fit what it trains on |
| overfitting | Too big a gap between the training error and the test error |
| test error, generalization error | The error on new data |
| η (eta) | The learning rate. On screen only in the early-stopping run (η = 0.5) |

Reused: surprisal and entropy (Episode 4), the slope of a square by the power rule (Episode 5), the three dots, line B, W and β, −ln 0.30 = 1.204 and the "millions" of knobs (Episode 7), the warning about a low training loss and "label = line + noise" (Episode 8), the slider on mat's score (Episode 9), the promise at the end of Episode 12.

## Section 1: Cold open

Episode 12 ended with a promise: "a low training loss, on its own, proves very little." Episode 9's slider, on "The cat sat on the"; one training example, ending in mat. Ten steps with learning rate 5 [derived; the notebook]:

- p(mat) goes from 0.30 to 0.984.
- The training loss falls from 1.204 to 0.016.
- The held-out loss on twenty new sentences was 1.335 before the ten steps, and 3.624 after: more than two and a half times where it started (3.624 ÷ 1.335 ≈ 2.71) [derived].

The guesses offered on screen: lower, about the same, higher. "The model didn't learn more about how sentences end. It learned one sentence by heart."

## Section 2: Training set and held-out set (Part 1)

The training set turns the knobs. Held-out sentences are only for measuring: the held-out loss is the very same loss, on them, and no step is ever taken on them. The name for what we're after, from Goodfellow, Bengio and Courville: "The ability to perform well on previously unobserved inputs is called generalization." [S47, §5.2]

**Where the rest went** [derived]. The leftover is 1 − 0.984 = 0.016. Only mat's score moved, so floor, sofa and other split it in their old ratio. Together they had 0.70; floor had 0.20 of it, which is 2/7. So floor gets 2/7 of 0.016 ≈ 0.0046, sofa ≈ 0.0034, and other, which had half, 0.008. Floor goes from 1 in 5 (0.20) to less than 1 in 200.

**Twenty held-out sentences.** The mix 0.30 / 0.20 / 0.15 / 0.35 gives 6, 4, 3 and 7 sentences out of 20. Held-out loss = (6 S_mat + 4 S_floor + 3 S_sofa + 7 S_other) ÷ 20, where S is the surprisal: "multiply each cost by its count, add, and divide by twenty."

**The learner** (p = 0.30, 0.20, 0.15, 0.35) [derived]:

| Word | Count | Surprisal | Product |
|---|---|---|---|
| mat | 6 | 1.204 (Episode 7) | 7.224 |
| floor | 4 | 1.609 | 6.436 |
| sofa | 3 | 1.897 | 5.691 |
| other | 7 | 1.050 | 7.350 |
| total | 20 | | 26.701 |

26.701 ÷ 20 = 1.33505 ≈ 1.335. The total is the exact sum of the spoken products.

**The memorizer** (p = 0.984, 0.0046, 0.0034, 0.008), as spoken and shown [derived]:

| Word | Count | Surprisal | Product |
|---|---|---|---|
| mat | 6 | 0.016 | 0.096 ≈ 0.1 |
| floor | 4 | 5.39 | 21.56 ≈ 21.6 |
| sofa | 3 | 5.68 | 17.04 ≈ 17.0 ("about seventeen") |
| other | 7 | 4.83 | 33.81 ≈ 33.8 |
| total | 20 | | 72.5 |

72.5 ÷ 20 = 3.625. Unrounded (exact total 72.4715), the held-out loss is 3.624. To three decimals the three large surprisals are 5.388, 5.675 and 4.828. Six sentences got cheaper; fourteen got far more expensive, each non-mat sentence costing "about five".

**Why the training loss fooled us.** It was measured on the one sentence the model trained on. The learner's 1.335 is Episode 4's entropy H of this mix: no model scores lower on these sentences [derived; Episode 4].

## Check 1

A held-out set of two sentences, "… mat" and "… floor" [derived]. Learner: (1.204 + 1.609) ÷ 2 = 2.813 ÷ 2 ≈ 1.41. Memorizer: (0.016 + 5.388) ÷ 2 = 5.404 ÷ 2 ≈ 2.70. The learner wins, even on this tiny set.

## Section 3: Three dots, three models (Part 2)

Episode 7's dots (1, 2), (2, 4), (3, 5) [Episode 7]. Three models, each with one more knob than the last [derived]:

- **The flat line** (one knob, its height). The best height is the mean label, 11/3 ≈ 3.67. Errors −5/3, 1/3, 4/3; squares 25/9, 1/9, 16/9; sum 42/9; ÷ 3 = 14/9 ≈ 1.56.
- **Line B** (two knobs, W and β), ŷ = 1.5u + 2/3: training loss 1/18 ≈ 0.056, errors −1/6, +1/3, −1/6 [Episode 7].
- **The curve** (three knobs, a parabola), ŷ = −½u² + 3½u − 1. At u = 1: −½ + 3½ − 1 = 2. At u = 2: −2 + 7 − 1 = 4. At u = 3 (the viewer's turn): −4½ + 10½ − 1 = 5. Training loss 0. "Those three numbers are its three knobs; the notebook shows where they come from": the notebook solves the three equations by subtraction.

"A bending curve with three knobs can always pass through three dots, as long as their inputs differ": the three equations have one answer exactly when (u₂ − u₁)(u₃ − u₁)(u₃ − u₂) is not zero [derived]. By training loss alone: 14/9, 1/18, 0.

**The new dot** (4, 8), never trained on [derived]. The guesses offered on screen: the flat line, line B, the perfect curve.

| Model | Prediction | Miss | Squared |
|---|---|---|---|
| Flat line | 11/3 | 13/3 | 169/9 ≈ 18.8 |
| Line B | 6 + 2/3 = 20/3 | 4/3 | 16/9 ≈ 1.78 |
| The curve | −8 + 14 − 1 = 5 | 3 | 9 (≈ 5 × line B's) |

For knobs 1, 2, 3: training loss 1.56 → 0.056 → 0 (only down); the new dot's loss 18.8 → 1.78 → 9 (down, then up).

**Underfitting and overfitting.** "Underfitting occurs when the model is not able to obtain a sufficiently low error value on the training set." "Overfitting occurs when the gap between the training error and test error is too large." [S47, §5.2] The episode glosses the first as "it can't even fit what it trains on" (the flat line), and test error as the error on new data (the curve: zero on the dots it saw, nine on the new one).

**Was 8 lucky?** [derived] Label 7: line B misses by 1/3, the curve by 2. Label 9: line B by 7/3, the curve by 4. Line B beats the curve for any label above 35/6 ≈ 5.83, the midpoint of 5 and 20/3; the video says this as "as long as the new dot keeps climbing like the first three". (A label of 5 would favour the curve; this is not spoken.) Episode 8 pictured each label as a line plus a little random noise; line B's errors −1/6, +1/3, −1/6 look like that noise. "It fit the noise, and noise doesn't repeat on new data."

**The easy mistake.** "Reading a training loss of zero as a perfect model." With as many knobs as examples, zero can come for free. Episode 7 said a language model has millions of knobs; the largest GPT-2 (GPT-2 XL) has 1.5 billion parameters [S70, §2.1]. The mistake and its wording are ours.

## Section 4: Three sets (Part 3)

The student picture: the training set is the homework (it turns the knobs), the validation set is the practice exam (it makes choices: which model, which learning rate, when to stop), and the test set is the final exam (read once, at the end). Settings like these are hyperparameters [S47, §5.3].

A screen-only card, labelled "With the test set put aside, the rest is split:", quotes Goodfellow et al.: "Typically, one uses about 80 percent of the training data for training and 20 percent for validation." [S47, §5.3]

**Choosing uses it up.** Three equally good models, true score 2 each; on a small validation set, luck gives them 1.9, 2.1 and 2.0. We keep the 1.9, and its score flatters it. These numbers are made up, and the video says so. The textbook: "the validation set error will underestimate the generalization error" [S47, §5.3].

**No peeking.** "It is important that the test examples are not used in any way to make choices about the model, including its hyperparameters." [S47, §5.3] Peeking is like seeing the final exam early: look at the test score, change something, look again, and the test set has quietly become a second validation set. "Validation chooses. Test reports, once."

## Section 5: Early stopping

A new run of the same model [derived]. Mat starts at 0.10; the others keep the language's ratio (0.257, 0.193, 0.450), so "this time the model starts out wrong". It trains on the one "mat" sentence with learning rate η = 0.5; the twenty sentences are the validation set. One step is z ← z + η (1 − p(mat)), where z is mat's score: the slope of −ln p(mat) is −(1 − p(mat)) [derived; the notebook]. The step-0 training loss is −ln 0.1 = ln 10 = 2.303 [Episode 7].

| Step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| p(mat) | 0.100 | 0.148 | 0.211 | 0.284 | 0.362 | 0.438 | 0.508 | 0.569 | 0.621 |
| training | 2.303 | 1.908 | 1.558 | 1.260 | 1.017 | 0.826 | 0.677 | 0.564 | 0.477 |
| validation | 1.489 | 1.409 | 1.357 | 1.336 | 1.344 | 1.375 | 1.424 | 1.483 | 1.546 |

- The training loss falls at every step. Only validation steps 0 to 2 are spoken before the question "Does the validation loss keep falling all the way to step eight?"
- Keep step 3 (validation 1.336). p(mat) there is 0.284, close to mat's share of the validation sentences, 6 of 20 = 0.30. p(mat) rises at every step, toward the one training sentence; up to step 3 that also moves it toward 0.30, and it passes 0.30 between steps 3 and 4. From step 4 on, the model is memorizing.
- Step 3's validation score was used to choose, so it flatters it a little; a fair final score needs a test set.

**The recipe.** Every so often, check the validation loss; at each new low, save a copy of the knobs; at the end, hand back the best copy, not the last one. Goodfellow et al. call early stopping "probably the most commonly used form of regularization in deep learning" [S66, §7.8], and define regularization as "any modification we make to a learning algorithm that is intended to reduce its generalization error but not its training error" [S47, §5.2.2]. Early stopping leaves the training loss higher on purpose.

## Section 6: A charge on big knobs

The data's loss (z − 2)², bottom at 2. Add the charge λz² [derived]:

- Slopes (Episode 5's power rule): 2·z − 4 for the data, 2·λ·z for the charge.
- λ = 1: the two slopes add to 4·z − 4, which is zero at z = 1, "halfway to zero".
- In general the bottom lands at 2 ÷ (1 + λ): λ = 0, ¼, 1, 9 give 2, 1.6, 1, 0.2.
- λ = 9 underfits: the charge drowns out the data. λ is a hyperparameter, chosen on the validation set.

**Why small knobs help.** The curve bends because the knob in front of u² is −½. Line B is the same rule with that knob at 0. Charge that knob, and the curve bends only as far as the data pays for [derived; the notebook charges only the bend knob].

**Weight decay.** In training, the charge shrinks the knobs a little before each usual step. A screen-only footnote quotes Goodfellow et al. on its effect: "to multiplicatively shrink the weight vector by a constant factor on each step" [S66, §7.1.1]. (Not spoken: with η = 0.1 and λ = 1, each knob keeps 0.8 of itself before the usual step [derived; the notebook].)

## Check 2

True or false, with a reason [derived]:

1. "A model with a training loss of zero is the best model." False: the curve had 0 on training and 9 on the new dot, against line B's 1.78.
2. "Once you've picked a model with the validation set, its validation loss is a fair final score." False: choosing flatters the winner; the fair score is the test set, read once.
3. "Too big a λ can make a model underfit." True: λ = 9 pulls the bottom from 2 to 0.2.

## Section 7: Myth check

**The myth.** "If the training loss and the held-out loss are close, the model memorized nothing."

**For it.** A small gap means new text goes about as well as old, on average.

**Against it.** Carlini et al.: "GPT-2 does not overfit: the training loss is only roughly 10% smaller than the test loss across all model sizes." [S70, §2.1] Yet they had GPT-2 generate a lot of text (600,000 samples), picked the 1,800 most likely to be memorized (the top 100 from each of 3 × 6 ways of generating and ranking), and checked them: 604 were training text, word for word [S70, §§6.1–6.2]. The video never states this as a rate. "An average can hide a few texts learned by heart."

## Section 8: What today does not prove

- The examples are toys: one knob, one training sentence, three dots.
- Part 1's first model started at the best possible point, so training on one sentence could only hurt it. A real run often falls first and then rises, as in Section 5.
- One new dot is a tiny test.
- The down-then-up shape is not the whole story. Belkin et al. report held-out error falling again as capacity keeps being added past the point of fitting the training data exactly, for some models: "increasing model capacity beyond the point of interpolation results in improved performance" [S67, abstract]. Whether that holds for language models is not settled. The video names and paraphrases this work and does not quote it.
- The notebook also works two ideas the video skips: bias and variance, and dropout.

## Outro

Next: Episode 14, Turning Text into Training Examples. The running sentence becomes many next-word questions. "More examples, and more varied ones, make memorizing much harder" is the episode's own common-sense statement, with no source on screen. The comment question: "Your cold-open guess: lower, about the same, or higher?"

## What is illustrative

- **All three examples are toys.** The four-word language, the one training sentence, the three dots and the one-knob charge were chosen so that every step can be done by hand. None is the loss of a real model.
- **The learner is a best case on purpose.** It gives exactly the language's numbers, so no model can beat it on the twenty sentences, and any training on one sentence can only make it worse there. That is why the cold open's held-out loss only rises.
- **The early-stopping run's settings are chosen.** The start at 0.10 and η = 0.5 were picked so that the validation loss falls, then rises, inside eight steps. Step 3 belongs to this run, not to training in general.
- **The peeking numbers are made up.** 1.9, 2.1 and 2.0 (true score 2) only show the idea, and the video says so.
- **The new dot is one dot.** Line B wins for labels above about 5.83; below that, the curve would win. The lesson is the pattern, not the one number.
- **The charge acts on one knob.** Real models charge many knobs at once (and usually not the biases); the bottom 2 ÷ (1 + λ) belongs to this toy.
- **The GPT-2 numbers are real**, from Carlini et al., and only describe GPT-2: 1.5 billion parameters, roughly 10%, 1,800 and 604.
- **Perplexity was cut from the video for length.** The notebook still has it (the learner 3.80, the memorizer 37.5, about ten times), in "Going further".

## Derived numbers (all asserted in the notebook)

| Quantity | Work | Value |
|---|---|---|
| Ten steps, learning rate 5 | Episode 9's slider | p(mat) 0.30 → 0.984; training loss 1.204 → 0.016 |
| Held-out loss, before and after | the twenty sentences | 1.335 → 3.624; ratio ≈ 2.71 |
| Leftover | 1 − 0.984 | 0.016 |
| Split of the leftover | 2/7, the old ratio, half | floor 0.0046, sofa 0.0034, other 0.008 |
| Held-out counts | 20 × the mix | 6, 4, 3, 7 |
| The learner | 7.224 + 6.436 + 5.691 + 7.350 | 26.701; ÷ 20 ≈ 1.335 |
| The memorizer | 0.1 + 21.6 + 17.0 + 33.8 | 72.5; ÷ 20 = 3.625; unrounded 3.624 |
| Check 1 | 2.813 ÷ 2; 5.404 ÷ 2 | 1.41; 2.70 |
| Flat line | mean label 11/3 | training loss 14/9 ≈ 1.56 |
| Line B | 1.5u + 2/3 | training loss 1/18 ≈ 0.056 |
| The curve | −½u² + 3½u − 1 | 2, 4, 5; training loss 0 |
| New dot (4, 8) | predictions 11/3, 20/3, 5 | squared misses 169/9 ≈ 18.8, 16/9 ≈ 1.78, 9 |
| Labels 7 and 9 | misses | 1/3 and 2; 7/3 and 4 |
| Line B beats the curve | above the midpoint of 5 and 20/3 | 35/6 ≈ 5.83 |
| Early-stopping run | η = 0.5, start 0.10 | lowest validation at step 3: 1.336, p(mat) 0.284 |
| The charge | 2z − 4 + 2λz = 0 | bottom 2 ÷ (1 + λ): 2, 1.6, 1, 0.2 for λ = 0, ¼, 1, 9 |
| Try this week, exercise 1 | label 6 | misses 7/3, 2/3, 1: line B least |
| Try this week, exercise 3 | λ = 1/3 | bottom 1.5 |

The answer to the second "try this week" exercise (three steps instead of ten) is not spoken in the video. It is in the notebook, behind the cell marked Answers.

## Sources

Source IDs are course-wide: each ID means the same source in every episode. The [source registry](../docs/sources.md) has the full entry and a stable link for every ID.

| ID | Citation and link | Used for |
|---|---|---|
| S47 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 5, §5.2, §5.2.2, §5.3. https://www.deeplearningbook.org/contents/ml.html | §5.2: "The ability to perform well on previously unobserved inputs is called generalization." · "Underfitting occurs when the model is not able to obtain a sufficiently low error value on the training set." · "Overfitting occurs when the gap between the training error and test error is too large." §5.2.2: "any modification we make to a learning algorithm that is intended to reduce its generalization error but not its training error". §5.3: "Typically, one uses about 80 percent of the training data for training and 20 percent for validation." · "the validation set error will underestimate the generalization error" · "It is important that the test examples are not used in any way to make choices about the model, including its hyperparameters." |
| S66 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 7, §7.1.1, §7.8. https://www.deeplearningbook.org/contents/regularization.html | §7.1.1: weight decay's effect, "to multiplicatively shrink the weight vector by a constant factor on each step". §7.8: early stopping is "probably the most commonly used form of regularization in deep learning" |
| S70 | Carlini et al., "Extracting Training Data from Large Language Models," arXiv:2012.07805 (v2), §2.1, §§6.1–6.2. https://arxiv.org/abs/2012.07805 | §2.1: "GPT-2 does not overfit: the training loss is only roughly 10% smaller than the test loss across all model sizes."; GPT-2 XL, the largest GPT-2, has 1.5 billion parameters. §§6.1–6.2: 1,800 selected samples, 604 memorized training examples |
| S67 | Belkin, Hsu, Ma and Mandal, "Reconciling modern machine-learning practice and the classical bias–variance trade-off," *PNAS* 116 (2019), 15849–15854. https://doi.org/10.1073/pnas.1903070116 | Held-out error can fall again past the point of fitting the training data exactly, for some models. Abstract: "increasing model capacity beyond the point of interpolation results in improved performance". Named and paraphrased in the video, not quoted |

Every quoted phrase is short and was checked word for word against the source. Section numbers are given because page numbers differ between versions. Everything else in the episode is arithmetic on the toy examples, marked [derived] above and asserted in the notebook.

Episode references: Episode 4 (the toy four-word Model A, mat 0.30 / floor 0.20 / sofa 0.15 / other 0.35, not Episode 1's GPT-2 measurements; entropy, 1.335), Episode 5 (slopes by the power rule), Episode 7 (the three dots, line B and its 1/18, W and β, −ln 0.30 = 1.204, "millions" of knobs), Episode 8 (the warning about a low training loss; label = line + noise), Episode 9 (the slider on mat's score), Episode 12 (the promise in its outro).

**Next.** Episode 14, Turning Text into Training Examples: how one sentence becomes many next-word questions. Its get-ahead notebook is [Episode 14 - Training Examples](../notebooks/Episode%2014%20-%20Training%20Examples.ipynb).
