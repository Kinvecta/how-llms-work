# Episode 11: Where Gradient Descent Gets Stuck

**Series:** How Large Language Models Work: From Math to Transformers
**Runtime:** 21:52
**Companion:** Colab notebook "Episode 11 - Where Gradient Descent Gets Stuck" (the saddle run with exact fractions: the two factors, steps one and two, the 18 steps, the loss column and the exact-ridge start; the flat stretch; check 1; the two-valley curve: the slope piece by piece, the three level places, their heights and both walks; check 2; seeded noise on the ridge and on the flat stretch; one bowl against two valleys; try-it cells; every number asserted).

> **Note.** Gradient descent is three episodes: the learning rate (Episode 9), mean versus sum and mini-batches (Episode 10), and this one, where it gets stuck. Episode 10 promised momentum for this episode too. Worked by hand it needed room, so **momentum is now Episode 12, Momentum, by Hand**, and every later episode moves up by one: generalization is Episode 13, training examples 14, tokens and embeddings 15, the neuron 16, backpropagation 17, training end to end 18, representations 19, counting words 20. The course is 35 episodes.
>
> **Format.** Predict-then-reveal, as in Episode 10: eleven questions each end with a few seconds of silence before the answer, and two longer checks ask the viewer to pause (the saddle with η = 0.5; the two-valley curve from z = 2).

---

## Goal

By the end of this episode, viewers should be able to:

1. Explain why slope zero does not mean "at the bottom", using a saddle: one direction shrinks, another grows, and the middle is level without being a valley.
2. Work a saddle step by hand, find the two factors, and say why no step size keeps you on a ridge (the factor is 1 + 2η).
3. Explain why a flat loss curve is not proof that training has finished, and what to check instead (whether the knobs are still moving).
4. Work out how long a flat stretch takes, and why a smaller η makes it worse.
5. Find where a factored slope is zero, tell valleys from a hilltop by their heights, and predict which valley a start ends in.
6. Define local minimum and global minimum, and say what mini-batch noise helps with and what it does not.
7. Weigh the myth "gradient descent always reaches the best answer" against what the sources say.

## Running examples

Two toy landscapes, made up for this episode (see "What is illustrative").

- **The saddle:** loss f = z₁² − z₂², two knobs. Slopes 2z₁ and −2z₂. η = 0.25. Start (z₁, z₂) = (1, 0.001).
- **Two valleys:** loss f(z) = 3z⁴ + 4z³ − 12z² + 32, one knob. Slope 12z (z − 1)(z + 2). η = 0.01.

The series sentence, "The cat sat on the mat because it was tired," is not used for a calculation in this episode.

## Notation and words

| Symbol or word | Meaning |
|---|---|
| loss | How wrong the model is; here, the height on the landscape |
| slope | How fast the loss changes when one knob is nudged (Episode 5) |
| η (eta) | The learning rate, also called the step size |
| factor | The number each step multiplies by (Episode 9) |
| saddle, ridge | Ground that curves up one way and down another; the line along the top of its hill (z₂ = 0) |
| global minimum, local minimum | The lowest point of all; a valley that is only the lowest in its own neighborhood |
| converge, convex | Settle; one bowl, no other dips |
| cost | Goodfellow, Bengio and Courville's word for loss |

Reused: the step rule, new = old − η × slope (Episode 6); the factor and the hikers in fog (Episode 9); mini-batch, and the jiggle at the bottom (Episode 10).

## Section 1: Cold open

**The curve.** The saddle run from (1, 0.001) with η = 0.25. The loss starts at about 1, is within 0.01 of zero by step 4, and stays there to step 11. By step 18 it is about −2.2: "it was never at the bottom" [derived].

**Second puzzle.** Two hikers start close together, one on each side of a small hilltop, with the same rule and step size. One ends at loss 0, the other at loss 27 [derived: the two-valley curve, starts ±0.5].

## Section 2: The saddle (Part 1)

**The landscape.** z₁² is a valley, as in Episode 9; −z₂² is the same valley upside down. Slopes: 2z₁ and −2z₂ [derived: Episode 5's slope of z²; checked against a numerical nudge in the notebook].

**The factors.** With η = ¼: z₁ → z₁ − ¼ × 2z₁ = ½ z₁, and z₂ → z₂ − ¼ × (−2z₂) = 1.5 z₂. In general the factors are 1 − 2η and 1 + 2η. The second is bigger than 1 for every η above zero, so a smaller step size only slows the escape [derived].

**The run** [derived; exact fractions in the notebook]:

| Step | z₁ | z₂ | Loss |
|---|---|---|---|
| 0 | 1 | 0.001 | 1.000 |
| 1 | 0.5 | 0.0015 | 0.250 |
| 2 | 0.25 | 0.00225 | 0.062 (1/16 ≈ 0.06) |
| 3 | 0.125 | 0.0034 | 0.016 |
| 4 | 0.0625 | 0.0051 | 0.004 |
| 5 | 0.031 | 0.0076 | 0.001 |
| 6 | 0.016 | 0.011 | 0.000 |
| 8 | 0.004 | 0.026 | −0.001 |
| 10 | 0.001 | 0.058 | −0.003 |
| 11 | 0.000 | 0.086 | −0.007 |
| 12 | 0.000 | 0.130 | −0.017 |
| 14 | 0.000 | 0.292 | −0.085 |
| 16 | 0.000 | 0.657 | −0.431 |
| 17 | 0.000 | 0.985 | −0.971 |
| 18 | 0.000 | 1.48 | −2.18 |

- The loss is within 0.01 of zero for steps 4 to 11: eight steps.
- z₂ first passes 1 at step 18 (step 17 is a near miss, 0.985).
- Why 18: 1.5⁶ = 11.39, about 11, "call it ten", so z₂ gains a zero every six steps; 0.001 needs three.
- Exactly on the ridge (z₂ = 0): 1.5 × 0 = 0. z₂ stays 0 for ever, z₁ halves toward (0, 0), where both slopes are 0.
- From z₂ = 0.000001: about 6 × 6 steps; the exact count is 35.

**The easy mistake.** Reading a flat loss curve as finished. A flat curve says the steps have stopped helping; it does not say why. The check the episode offers, "see whether the knobs are still moving", is our advice, drawn from this table (z₂ grows 17-fold while the loss sits flat) [derived], not a quote from a source.

## Section 3: The flat stretch

Slope 0.001 everywhere, η = 0.1: each step moves 0.1 × 0.001 = 0.0001, so a distance of 1 takes 10,000 steps. With η = 0.05 it takes 20,000 [derived]. Unlike the saddle, nothing grows: every step is the same size. This puts a number on Episode 9's myth, "a smaller learning rate is always safer".

## Check 1

Same saddle, η = 0.5, start (1, 0.01). Factors: 1 − 2 × 0.5 = 0 and 1 + 2 × 0.5 = 2. z₁ is 0 after one step. z₂: 0.01, 0.02, 0.04, 0.08. With η = 0.25, three steps reach 0.01 × 1.5³ = 0.03375, about 0.03. The bigger step left the saddle faster; at η = 1, Episode 9's valley z² has factor −1 and bounces for ever [derived].

## Section 4: Two valleys (Part 2)

**The slope.** Pattern (Episode 5 proved it for z²): bring the power down, lower it by one. 3 × 4z³ = 12z³; 4 × 3z² = 12z²; −12 × 2z = −24z; the 32 gives 0. So the slope is 12z³ + 12z² − 24z = 12z (z² + z − 2) = 12z (z − 1)(z + 2) [derived; checked exactly and numerically in the notebook].

**Level places.** A product is zero as soon as one piece is zero, and only then: z = −2, 0, 1.

**Heights** [derived]:

| z | Loss | What it is |
|---|---|---|
| −2 | 48 − 32 − 48 + 32 = 0 | deep valley: the global minimum |
| 0 | 32 | hilltop |
| 1 | 3 + 4 − 12 + 32 = 27 | shallow valley: a local minimum |

The +32 only lifts the curve so that its lowest point is 0, like a real loss.

**The walks, η = 0.01** [derived]:

| Start | Slope | One step | Settles at |
|---|---|---|---|
| 0.5 | 12 × 0.5 × (−0.5) × 2.5 = −7.5 | 0.5 → 0.575 | z = 1, loss 27 |
| −0.5 | 12 × (−0.5) × (−1.5) × 1.5 = 13.5 | −0.5 → −0.635 | z = −2, loss 0 |

The starts are a distance of 1 apart. Downhill points away from 0 on both sides, which is what makes 0 a hilltop. A start at exactly 0 never moves.

**The names.** 3Blue1Brown's lesson: "there's no guarantee that the local minimum you land in will be the smallest possible value for the cost function" [S51]. The video speaks the sentence up to "smallest possible".

## Check 2

Start z = 2, η = 0.01: slope 12 × 2 × 1 × 4 = 96; step 0.96; 2 → 1.04; settles at z = 1, loss 27. To reach loss 0: a different start; a bigger step that happens to jump the hilltop (in the notebook, η = 0.025 from the same start ends in the deep valley, η = 0.02 does not, and η = 0.05 runs away: luck, not a plan); or something that carries the walker over the hilltop [derived].

## Section 5: What noise does (Part 3)

From Episode 10: a mini-batch gradient is usually a little off, in a random direction, even at the bottom. On the toy ridge that is the nudge: a perfect balance does not last.

**A nudge, not a cure.** Ruder's survey, in the sentence after the one the episode quotes from §3, describes saddle points as usually surrounded by a plateau where the gradient is close to zero in every direction, which makes them hard for stochastic gradient descent to leave [S58, §3]. So the episode says getting away from a real saddle can still be slow.

**Both sides** [S58, §2.2]: the fluctuation "enables it to jump to new and potentially better local minima", and it "complicates convergence to the exact minimum". Ruder goes on to say that with a slowly decreasing learning rate this second problem goes away, which is why the episode says "at a fixed step size". In §2.2 Ruder is describing updates from one example at a time; a mini-batch has the same kind of noise, only smaller.

Noise does nothing for the flat stretch (it averages out; the notebook shows 10,000 noisy steps still cover a distance of about 1) and is no promise of the deep valley [derived].

## Myth check: "Gradient descent always reaches the best answer"

**Verdict: false, with a real case for it.**

- **For.** On a single bowl, with a small enough step, it does. Ruder: batch gradient descent is "guaranteed to converge to the global minimum for convex error surfaces" [S58, §2.1]. "With a small enough step" is this episode's condition (Episode 9), not Ruder's wording; "one bowl, no other dips" is our gloss of convex.
- **Against.** This episode: a ridge and a shallow valley, where the walk stops short, and a flat stretch, where it crawls.
- **How bad for real models?** Ruder reports that Dauphin et al. argue the difficulty comes "not from local minima but from saddle points" [S58, §3, reporting Dauphin et al. 2014 [S76]]. Dauphin et al.'s own abstract makes the argument for high-dimensional problems in particular. It is an argument, not a settled result.
- **Local minima.** Goodfellow, Bengio and Courville start from the worry: local minima "can be problematic if they have high cost in comparison to the global minimum". They call whether real networks have many such minima an open question, and then write that experts "now suspect" that, for sufficiently large networks, "most local minima have a low cost function value" [S59, §8.2.2]. The "now" is 2016's, and "suspect" is not a proof.

**The ball.** Every step in this episode has no memory. A rolling ball carries its speed. The episode only asks what that would do on the flat stretch, the saddle and the small hilltop; the answers, with numbers, are Episode 12.

## What is illustrative

- **Both landscapes are toys.** The saddle z₁² − z₂² and the curve 3z⁴ + 4z³ − 12z² + 32 were made up for this episode so that every step can be done by hand. They are not the loss of any model.
- **The saddle's "loss" goes below zero, which a real loss cannot.** Squared errors and surprisal are never negative. The saddle has no floor (−2.18 at step 18, and it keeps falling), so its numbers are heights, and the table stops at step 18. In a real loss there is a valley further down.
- **The step counts belong to these toys.** 18, 35 and 10,000 follow from the chosen start, slope and η. What carries over is the pattern: growth by a factor on a saddle, the same tiny step on a flat stretch.
- **The noise demo is a stand-in.** The notebook adds a small random error to one slope; it is not a mini-batch of real data. Its counts depend on the seed and on the size of the error.
- **Real loss landscapes have millions of directions, not one or two.** The sources above disagree in emphasis about which obstacle matters most there, and the episode reports them as arguments and suspicions, not as facts about every model.

## Derived numbers (all asserted in the notebook)

| Quantity | Work | Value |
|---|---|---|
| Saddle factors, η = 0.25 | 1 − 2η; 1 + 2η | ½; 1.5 |
| Step 1 from (1, 0.001) | ¼ × 2 = 0.5; ¼ × (−0.002) = −0.0005 | (0.5, 0.0015); loss 0.25 |
| Step 2 | halve; × 1.5 | (0.25, 0.00225); loss 1/16 ≈ 0.06 |
| Loss within 0.01 of zero | steps | 4 to 11 (8 steps) |
| z₂ passes 1 | 1.5⁶ ≈ 11; 3 × 6 | step 18 (z₂ = 1.48; step 17: 0.985) |
| Loss at step 18 | 0.000² − 1.478² | −2.18 (about −2.2) |
| Exact-ridge start | 1.5 × 0 | never leaves |
| Start z₂ = 0.000001 | about 6 × 6 | 35 steps |
| Flat stretch | 0.1 × 0.001; 1 ÷ 0.0001; η halved | 0.0001; 10,000; 20,000 |
| Check 1, η = 0.5 | 1 − 1; 1 + 1; doubling from 0.01 | factors 0 and 2; 0.08 after three steps; about 0.03 with η = 0.25 |
| Slope of the two-valley curve | 12z³ + 12z² − 24z | 12z (z − 1)(z + 2) |
| Level places and heights | f(−2), f(0), f(1) | −2, 0, 1; 0, 32, 27 |
| Walk from 0.5 | slope −7.5; step 0.075 | 0.575; ends at 1, loss 27 |
| Walk from −0.5 | slope 13.5; step 0.135 | −0.635; ends at −2, loss 0 |
| Check 2, from 2 | slope 96; step 0.96 | 1.04; ends at 1, loss 27 |
| Try it, from −3 | slope −144; step 1.44 | −1.56; ends at −2, loss 0 |
| Noise on the ridge (seeded) | 200 runs, error about a millionth | every run leaves, after 35 to 51 steps, about half to each side |

## Sources

Source IDs are course-wide: each ID means the same source in every episode. The [source registry](../docs/sources.md) has the full entry and a stable link for every ID.

| ID | Citation and link | Used for |
|---|---|---|
| S58 | Ruder, "An overview of gradient descent optimization algorithms," arXiv:1609.04747 (v1 2016; v2 Jun 15, 2017). https://arxiv.org/abs/1609.04747 | §2.1: batch gradient descent "guaranteed to converge to the global minimum for convex error surfaces". §2.2: the fluctuation "enables it to jump to new and potentially better local minima" and "complicates convergence to the exact minimum". §3: Dauphin et al. [S76] argue the difficulty comes "not from local minima but from saddle points"; saddle points sit in plateaus that are hard to leave |
| S76 | Dauphin et al., "Identifying and attacking the saddle point problem in high-dimensional non-convex optimization," arXiv:1406.2572 (2014). https://arxiv.org/abs/1406.2572 | The argument Ruder reports in §3; the abstract was read to check that Ruder's summary is fair to it |
| S59 | Goodfellow, Bengio and Courville, *Deep Learning* (MIT Press, 2016), ch. 8, §8.2.2 (local minima). https://www.deeplearningbook.org/contents/optimization.html | Local minima "can be problematic if they have high cost in comparison to the global minimum"; experts "now suspect" that for sufficiently large networks "most local minima have a low cost function value" |
| S51 | 3Blue1Brown, "Gradient descent, how neural networks learn," *Neural networks*, Chapter 2 (Oct 16, 2017). https://www.3blue1brown.com/lessons/gradient-descent | "no guarantee that the local minimum you land in will be the smallest possible value for the cost function" (the written lesson) |

Every quoted phrase is short and was checked word for word against the source. Section numbers are given because page numbers differ between editions and web copies.

Episode references: Episode 5 (the slope of z², and the power pattern), Episode 6 (the step rule: new = old − η × slope), Episode 9 (the factor; the hikers in fog; the myth "a smaller learning rate is always safer"; the valley z² that bounces at η = 1), Episode 10 (mini-batch noise and the jiggle at the bottom; the promise of momentum, now Episode 12).

**Next.** Episode 12, Momentum, by Hand: the rolling ball on this episode's flat stretch, saddle and two valleys. It is out: [episode page](../Episode%2012%20-%20Momentum%2C%20by%20Hand/) · [notebook](../Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb).
