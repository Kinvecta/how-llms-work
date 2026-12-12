# Episode 12: Momentum, by Hand

**Series:** How Large Language Models Work: From Math to Transformers
**Runtime:** 20:04
**Companion:** Colab notebook "Episode 12 - Momentum, by Hand" (the rule, with γ = 0 checked against the walker; the flat stretch by hand, where v levels off and the 1,009 steps; the valley with γ = 0.5 and γ = 0.9; check 1; the stretched bowl: the steep knob, the gentle knob and the counts; the saddle and the exact ridge; the two valleys from both starts; check 2; the three try-it exercises with hidden answers; every number asserted).

> **Note.** Momentum was first planned as the last part of Episode 11. Worked by hand it needed room, so it has this episode to itself. It walks the same ground as Episodes 9 and 11 on purpose: the flat stretch, the stretched bowl, the saddle and the two valleys all come back with the same numbers, so the only new thing is the rule. The course is 35 episodes; nothing is renumbered by this episode.
>
> **Format.** Predict-then-reveal, as in Episodes 10 and 11: eight questions each end with a few seconds of silence before the answer (seven guesses and one "your turn" step), and two longer checks ask the viewer to pause (a new flat stretch; three true-or-false statements).

---

## Goal

By the end of this episode, viewers should be able to:

1. Write the momentum rule in two lines, say what v and γ are, and show that γ = 0 gives plain gradient descent.
2. Work the first steps of the ball on a flat stretch by hand, and explain where the speed levels off: the push ÷ (1 − γ).
3. Explain why the ball crosses the bottom of a valley, and what that costs.
4. Explain, with one bowl, how the same rule calms a steep direction and speeds up a gentle one.
5. Say what momentum does on a saddle, and why it cannot leave an exact ridge.
6. Explain why being carried over a hilltop is not a way to find the better valley.
7. Weigh the mistake "more momentum is always better" against the numbers.

## Running examples

Five toy landscapes, all from earlier episodes and with the same settings (see "What is illustrative").

- **The flat stretch (Episode 11):** slope 0.001 everywhere, η = 0.1. Here γ = 0.9.
- **The valley (Episode 9's, with κ = 1):** loss z², slope 2z, η = 0.25, start z = 1. γ = 0.5, then γ = 0.9.
- **The stretched bowl (Episode 9):** loss z₁² + 50 z₂², slopes 2z₁ and 100 z₂, start (1, 1). γ = 0.5, η = 0.02.
- **The saddle (Episode 11):** loss z₁² − z₂², η = 0.25, start (1, 0.001). γ = 0.9.
- **Two valleys (Episode 11):** loss 3z⁴ + 4z³ − 12z² + 32, slope 12z (z − 1)(z + 2), η = 0.01. γ = 0.8.

The series sentence, "The cat sat on the mat because it was tired," is not used for a calculation in this episode.

## Notation and words

| Symbol or word | Meaning |
|---|---|
| loss | How wrong the model is; here, the height on the landscape |
| slope | Which way is uphill, and how steep (Episode 5) |
| η (eta) | The learning rate |
| z | The position: the knob we're turning |
| the walker | Plain gradient descent: stop, feel the slope, step, forget (the name is from Episode 11) |
| the ball | Momentum: the walker with a memory |
| the push | η × slope, the walker's whole step. The name is this episode's own |
| v | Velocity, "speed with a direction": the step we actually take. It starts at 0 |
| γ (gamma) | The momentum number: "a number between zero and one that says how much speed we keep" |
| factor | The number each step multiplies your distance from the bottom by (Episode 9) |
| SGD | Stochastic gradient descent: the mini-batch descent from Episode 10 |
| parameter | The formal word for a knob |

Reused: the step rule, new z = old z − η × slope (Episode 6); the factor, the stretched bowl and the hikers in the fog (Episode 9); mini-batches and noise (Episode 10); the flat stretch, the saddle, the two valleys and the walker with no memory (Episode 11).

## Section 1: Cold open

Episode 11's flat stretch: slope 0.001 everywhere, η = 0.1. The push is 0.1 × 0.001 = 0.0001, one ten-thousandth, so the walker needs 10,000 steps for a distance of 1 [derived, Episode 11]. With one extra line in the rule and γ = 0.9, the same distance takes 1,009 steps: "about one thousand, a tenth of the crawl" [derived]. The guesses offered on screen: about 5,000, about 1,000, about 100. "The extra line is memory."

## Section 2: The rule (Part 1)

**The picture.** A ball rolling down the same ground. The picture is Ruder's: his survey describes momentum as pushing a ball down a hill [S58, §4.1]. The episode credits him for the picture and does not quote the sentence. The idea itself is older: Polyak's 1964 "heavy ball" method [S74]; Ruder cites Qian (1999) for the update he writes [S58, §4.1].

**The rule.** v ← γ·v + η × slope, then z ← z − v. v starts at 0. In words: keep part of the last step, add the walker's step on top, then move by v. This is Ruder's momentum update [S58, §4.1, equation 4], with his θ written as z and his gradient written as "slope".

**The walker is a special case.** With γ = 0, v is just the push, and the rule is Episode 6's exactly: new z = old z − η × slope [derived; the notebook checks it step for step].

## Section 3: The flat stretch, by hand

Slope 0.001, η = 0.1, γ = 0.9. Counting in ten-thousandths, the push is 1 [derived; exact fractions in the notebook]:

| Step | Work | v | As a decimal |
|---|---|---|---|
| 1 | 0.9 × 0 + 1 | 1 | 0.0001 |
| 2 | 0.9 × 1 = 0.9; + 1 | 1.9 | 0.00019 |
| 3 | 0.9 × 1.9 = 1.71; + 1 | 2.71 | 0.000271 |

- The gains: +0.9, then +0.81. Growing, but by less each time. The guesses offered on screen for where it levels off: 2×, 10×, 100×.
- **Levelling off.** Each step throws away one tenth of v and adds 1. The two balance when v ÷ 10 = 1, so v = 10 (check: 0.9 × 10 + 1 = 10). In decimals: v = 0.9v + 0.0001, so 0.1v = 0.0001, so v = 0.001, ten times the walker's step [derived].
- **Top speed = push ÷ (1 − γ).** 1 ÷ (1 − 0.9) = 10 [derived]. The formula is ours, from the balance above; Ruder does not state it.
- **The count.** At top speed a distance of 1 takes 1,000 steps; 9 more go to getting up to speed: 1,009, against 10,000 [derived].
- **A smaller γ.** With γ = 0.5 the top speed is 2 × the walker's step [derived].
- **The usual setting.** Ruder: the momentum term γ "is usually set to 0.9 or a similar value" [S58, §4.1].

## Section 4: A valley

Loss z², slope 2z, bottom at z = 0, η = 0.25, start z = 1.

**The walker.** 1/2, 1/4, 1/8, …: it halves every step and never crosses the bottom (1/64 after six steps) [derived].

**The ball, γ = 0.5.** The push is ¼ × 2z = ½ z [derived; exact fractions in the notebook]:

| Step | v | z |
|---|---|---|
| 1 | 0 + 1/2 = 1/2 | 1/2 |
| 2 | 1/4 + 1/4 = 1/2 | 0 |
| 3 | 1/4 + 0 = 1/4 | −1/4 |
| 4 | 1/8 − 1/8 = 0 | −1/4 |
| 5 | −1/8 | −1/8 |
| 6 | −1/8 | 0 |
| 7 | | +1/16 |

- It reaches the bottom at step 2 and coasts straight past. Swing sizes: 1, 1/4, 1/16 (then 1/64).
- "Momentum trades smoothness for speed."
- Spoken in the final script, and asserted in the notebook, though not on the episode's fact sheet: to stay within 0.01 of the bottom, the walker needs 7 steps and the ball needs 13 [derived].

**The easy mistake.** "More momentum is always better." The same valley with γ = 0.9: z = 0.5, −0.2, −0.73, −0.842 (spoken as "minus zero point eight four") [derived]. "The right γ depends on the ground." The mistake and its wording are ours, not a quote from a source.

## Check 1

Constant slope 0.002, η = 0.1, γ = 0.5. The push is 0.1 × 0.002 = 0.0002 (2 ten-thousandths). v = 2; then ½ × 2 + 2 = 3; then ½ × 3 + 2 = 3.5 (0.0002, 0.0003, 0.00035). Top speed: v ÷ 2 = 2, so v = 4 (0.0004, twice the walker's step) [derived].

## Section 5: The stretched bowl (Part 2)

Loss z₁² + 50 z₂², slopes 2z₁ and 100 z₂, start (1, 1). The goal: both knobs within 0.01 of the bottom.

**The walker's best case (Episode 9).** η = 1/51, factor 49/51 ≈ 0.961, 116 steps [derived, Episode 9].

**The ball.** γ = 0.5, η = 0.02. Each knob has its own v.

Steep knob, push = 0.02 × 100 z₂ = 2 z₂ [derived]:

| Step | v | z₂ |
|---|---|---|
| 1 | 0 + 2 = 2 | 1 − 2 = −1 |
| 2 | 1 + (−2) = −1 | −1 − (−1) = 0 |
| 3 (the viewer's turn) | −0.5 + 0 = −0.5 | 0 − (−0.5) = 0.5 |
| 4 | 0.75 | −0.25 |
| 5 | −0.125 | −0.125 |
| 6 | −0.3125 | 0.1875 (spoken as "about zero point one nine") |

The z₂ path: 1, −1, 0, 0.5, −0.25, −0.125, 0.1875. The swings shrink because each time the push flips direction, the kept half works against it. The walker at η = 0.02 has the factor 1 − 0.02 × 100 = −1, and bounces +1, −1 forever.

Gentle knob, push = 0.02 × 2 z₁ = 0.04 z₁ [derived]:

| Step | v | z₁ |
|---|---|---|
| 1 | 0.04 | 0.96 |
| 2 | 0.02 + 0.0384 = 0.0584 | 0.9016 |
| 3 | 0.0653 | 0.8363 |
| 4 | 0.0661 | 0.7703 |

The push keeps pointing the same way, so the speed builds.

**The count.** The guesses offered on screen: about 100, about 50, about 10. The ball needs 51 steps (the notebook's count), against the walker's best 116 [derived].

**The source.** Ruder: momentum "helps accelerate SGD in the relevant direction and dampens oscillations" [S58, §4.1]. The episode glosses SGD as stochastic gradient descent (the mini-batch descent of Episode 10) and "dampens" as calms.

**Two honest notes** [derived]:

- The comparison is with the walker's best case because at η = 0.02 the walker never settles.
- γ = 0.9 on this bowl takes about 90 steps (88 to settle at η = 0.02). So the common setting is not the best one here.

## Section 6: The saddle (Part 3)

Loss z₁² − z₂², η = 0.25, start (1, 0.001). The walker multiplies z₂ by 1.5 per step, and z₂ passes 1 at step 18 [derived, Episode 11]. The ball, with γ = 0.9, needs 11 steps [derived]. The guesses offered on screen: about 15, about 10, about 2.

By hand, with z₂ counted in thousandths. The slope is −2z₂, so the push is ¼ × (−2z₂) = −½ z₂ [derived]:

| Step | v | z₂ | As a decimal |
|---|---|---|---|
| 1 | −0.5 | 1 + 0.5 = 1.5 | 0.0015 |
| 2 | 0.9 × (−0.5) + (−0.75) = −0.45 − 0.75 = −1.2 | 2.7 (the walker has 2.25) | 0.0027 |
| 3 | −2.43 | 5.13 | 0.00513 |

On a hill the push grows every step, and the ball keeps most of each one.

**The exact ridge.** z₂ = 0: slope 0, push 0, v = 0, and 0.9 × 0 = 0. "Zero slope, zero velocity, nothing to keep." z₂ stays 0 forever, with or without momentum. A nudge still needs the noise from Episode 10 [derived].

## Section 7: Two valleys

Loss 3z⁴ + 4z³ − 12z² + 32, slope 12z (z − 1)(z + 2). Deep valley at z = −2 (loss 0), hilltop at z = 0 (loss 32), shallow valley at z = 1 (loss 27). η = 0.01 [derived, Episode 11].

**The walker from z = 2.** Slope 96, lands at 1.04, settles at z = 1, loss 27 [derived, Episode 11's check 2].

**The ball, γ = 0.8, from z = 2** [derived]:

| Step | Work | v | z |
|---|---|---|---|
| 1 | the walker's step | 0.96 | 1.04 |
| 2 | keep 0.8 × 0.96 = 0.768 (≈ 0.77); slope at 1.04 ≈ 1.52, push ≈ 0.0152 | 0.7832 (≈ 0.78, "almost all memory") | 0.2568 (≈ 0.26) |
| 3 | | | −0.318 (≈ −0.32): over the hilltop |

It settles at z = −2, loss 0.

**The twist: the same ball from z = −3.** The walker from −3 ends at −2, loss 0. The ball's first step has v = −1.44 and lands at −1.56, already past the valley floor at −2. Then −0.619, −0.032, +0.43: over the hilltop at step 4. It settles at z = 1, loss 27 [derived]. "Momentum doesn't know which valley is better." "Does being carried over a hilltop lead to the right valley? Sometimes."

## Check 2

True or false, with a reason [derived]:

1. "Momentum always finds the deeper valley." False: from −3 the ball rolled out of the deep valley and ended at 27.
2. "Momentum gets a point off an exact ridge." False: slope 0 and v 0, so z₂ never moves.
3. "A bigger γ is always faster." False: on the stretched bowl γ = 0.5 took 51 steps, and γ = 0.9 about 90.

## What momentum can't do

- It can't leave an exact ridge: there is nothing to keep.
- It can't pick the better valley: it just carries you past the first level place.
- Too much γ bounces: more memory, more overshoot.
- The right γ depends on ground we can't see (the hikers in the fog).

What it does do: it speeds up long, gentle slopes, and it calms a steep back-and-forth. This list is our summary of the worked examples above. The second half matches the sentence quoted from Ruder in Section 5.

## Outro: a pointer to Adam

Ruder: Adam "computes adaptive learning rates for each parameter" [S58, §4.6]. Parameter is the formal word for a knob. The episode adds, in its own words, that Adam keeps a running memory for every knob and adds one more idea; Ruder's section says Adam also keeps a decaying average of past gradients, similar to momentum [S58, §4.6]. Adam is the method of Kingma and Ba [S75]. Adam comes later in the series; the episode gives no episode number.

## What is illustrative

- **All five landscapes are toys.** They were chosen so that every step can be done by hand. None is the loss of a model.
- **The step counts belong to these toys.** 1,009, 51, 116, 11 and 18 follow from the chosen slopes, starts, η and γ. What carries over is the pattern: a steady push builds speed up to the push ÷ (1 − γ); a push that keeps flipping is calmed; a level place with no slope and no speed still stops the ball.
- **"Top speed" needs a steady push.** The formula is exact on the flat stretch, where the slope never changes. On real ground the slope changes from step to step, so it is a guide, not a promise.
- **The saddle's "loss" goes below zero, which a real loss cannot.** As in Episode 11, read it as height.
- **The two-valley result cuts both ways on purpose.** One start where momentum helps and one where it hurts, with the same γ, so that nobody takes the first as a rule.
- **"The right γ depends on the ground" is a statement about these examples.** The flat stretch wanted a large γ, the valley a small one, and the stretched bowl did better with γ = 0.5 than with γ = 0.9. Ruder's "usually set to 0.9" is a report of common practice, not a result about these toys.
- **Real training adds noise.** Every run here uses the exact slope. With mini-batches (Episode 10) the slopes are noisy, and v averages some of that noise; the episode does not work that case.

## Derived numbers (all asserted in the notebook)

| Quantity | Work | Value |
|---|---|---|
| The push, flat stretch | 0.1 × 0.001 | 0.0001; the walker needs 10,000 steps |
| First three v, γ = 0.9 | 0.9 × 0 + 1; 0.9 × 1 + 1; 0.9 × 1.9 + 1 | 1, 1.9, 2.71 ten-thousandths (0.0001, 0.00019, 0.000271) |
| Gains | 1.9 − 1; 2.71 − 1.9 | +0.9, +0.81 |
| Top speed | push ÷ (1 − γ); 1 ÷ (1 − 0.9) = 10 | 0.001, ten times the walker's step |
| Steps for a distance of 1 | 1,000 + 9 | 1,009 |
| Top speed, γ = 0.5 | push ÷ 0.5 | 2 × the walker's step |
| Valley, the walker | halves each step | 1/2, 1/4, 1/8; 1/64 after six steps |
| Valley, the ball, γ = 0.5 | push = ½ z | z = 1/2, 0, −1/4, −1/4, −1/8, 0, +1/16; swings 1, 1/4, 1/16 |
| Valley, steps to stay within 0.01 | notebook count | the walker 7, the ball 13 |
| Valley, γ = 0.9 | push = ½ z | z = 0.5, −0.2, −0.73, −0.842 |
| Check 1 | 0.1 × 0.002; ½ × 2 + 2; ½ × 3 + 2; v ÷ 2 = 2 | 0.0002; 0.0002, 0.0003, 0.00035; top 0.0004 |
| Bowl, the walker's best | η = 1/51; factor 49/51 | 0.961; 116 steps |
| Bowl, steep knob, γ = 0.5, η = 0.02 | push = 2 z₂ | z₂ = 1, −1, 0, 0.5, −0.25, −0.125, 0.1875 |
| Bowl, the walker at η = 0.02 | 1 − 0.02 × 100 | factor −1: +1, −1 forever |
| Bowl, gentle knob | push = 0.04 z₁ | v = 0.04, 0.0584, 0.0653, 0.0661; z₁ = 0.96, 0.9016, 0.8363, 0.7703 |
| Bowl, the ball | notebook count | 51 steps |
| Bowl, γ = 0.9, η = 0.02 | notebook count | about 90 (88 to settle) |
| Saddle | the walker; the ball, γ = 0.9 | 18 steps; 11 steps |
| Saddle, first three steps | push = −½ z₂ | v = −0.5, −1.2, −2.43; z₂ = 1.5, 2.7, 5.13 thousandths (0.0015, 0.0027, 0.00513); the walker has 2.25 after two |
| Exact ridge | 0.9 × 0 = 0 | z₂ stays 0 forever |
| Two valleys, the walker from 2 | slope 96 | lands at 1.04; ends at 1, loss 27 |
| Two valleys, the ball from 2, γ = 0.8 | 0.8 × 0.96 = 0.768; slope ≈ 1.52; push ≈ 0.0152 | v = 0.96, 0.7832; z = 1.04, 0.2568, −0.318; ends at −2, loss 0 |
| Two valleys, the ball from −3 | first v = −1.44 | −1.56, −0.619, −0.032, +0.43; over the hilltop at step 4; ends at 1, loss 27 |
| Try this week, exercise 3 | the valley with γ = 0.9 | 0.5, −0.2, −0.73 |

The answers to the first two "try this week" exercises (the top speeds for γ = 0.5, 0.9 and 0.99, which are 2×, 10× and 100×, and the count for γ = 0.7 on the stretched bowl) are not spoken in the video. They are in the notebook, behind the cell marked Answers.

## Sources

Source IDs are course-wide: each ID means the same source in every episode. The [source registry](../docs/sources.md) has the full entry and a stable link for every ID.

| ID | Citation and link | Used for |
|---|---|---|
| S58 | Ruder, "An overview of gradient descent optimization algorithms," arXiv:1609.04747 (v1 2016; v2 Jun 15, 2017). https://arxiv.org/abs/1609.04747 | §4.1: the ball picture; the momentum update (equation 4); momentum "helps accelerate SGD in the relevant direction and dampens oscillations"; the momentum term γ "is usually set to 0.9 or a similar value". §4.6: Adam "computes adaptive learning rates for each parameter" |
| S74 | Polyak, "Some methods of speeding up the convergence of iteration methods," *USSR Computational Mathematics and Mathematical Physics* 4(5), 1–17 (1964). https://doi.org/10.1016/0041-5553(64)90137-5 | The origin of the momentum idea (the "heavy ball" method). Named, not quoted; Ruder (§4.1) cites Qian (1999) for the update |
| S75 | Kingma and Ba, "Adam: A Method for Stochastic Optimization," arXiv:1412.6980 (2014). https://arxiv.org/abs/1412.6980 | Adam, the method Ruder describes in §4.6. Named, not quoted |

Every quoted phrase is short and was checked word for word against the source. Section numbers are given because page numbers differ between versions. Everything else in the episode is arithmetic on the toy landscapes, marked [derived] above and asserted in the notebook.

Episode references: Episode 6 (the step rule), Episode 9 (the factor; the stretched bowl, 0.961 and 116 steps; the hikers in the fog), Episode 10 (mini-batches and noise), Episode 11 (the flat stretch and its 10,000 steps; the saddle and its 18 steps; the two valleys, 0, 32 and 27; the walker with no memory, and the ball).

**Next.** Episode 13, Generalization: why a low training loss alone proves little. It is out: [episode page](../Episode%2013%20-%20Generalization/) · [notebook](../Episode%2013%20-%20Generalization/notebook.ipynb).
