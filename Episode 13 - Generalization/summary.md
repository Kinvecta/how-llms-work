# Episode 13 on one page: Generalization

[Episode page](README.md) · [Video](https://youtu.be/PQ_nZeg30SM) · [Practice worksheet](worksheet.md)

## The big idea

A low training loss, on its own, proves very little: it is measured on data the model has already seen. Generalization is doing well on data it has never seen.

## The rules

- **Held-out loss:** the same loss, on examples kept aside. No step uses them.
- **Three sets:** training turns the knobs (the homework), validation makes the choices (the practice exam), and test is read once, at the end (the final exam).
- **Early stopping:** keep the knobs with the lowest validation loss.
- **A charge on big knobs:** add λz² to the loss. With the data's loss (z − 2)², the bottom lands at 2 ÷ (1 + λ). Validation chooses λ.

## The worked example

The data alone gives one knob the loss (z − 2)², with its bottom at 2. Add the charge λz² with λ = 1.

1. The data's slope is 2(z − 2) = 2z − 4. The charge's slope is 2λz = 2z.
2. Add the slopes and set the sum to zero: 4z − 4 = 0, so z = **1**. The bottom moved from 2 to 1.
3. For any λ: 2z − 4 + 2λz = 0 gives z = 2 ÷ (1 + λ). With λ = 9 that is **0.2**: the charge drowns out the data, and the model underfits.

**Numbers from the episode.** Ten steps on one "mat" sentence: training loss 1.204 → 0.016, but the loss on twenty new sentences rose from 1.335 to 3.624. Episode 7's three dots: the curve hits all three (training loss 0; line B's is 1/18); on a new dot, (4, 8), line B misses by 4/3 and the curve by 3. A new run: training loss falls every step, while the validation loss is lowest at step 3 (1.336), so keep step 3.

## The mistake to avoid

Making any choice with the test set: a score used to choose flatters the winner. Also: reading a training loss of zero as a perfect model.

## Key terms

Generalization · hyperparameter · underfitting and overfitting · weight decay. Definitions: [glossary, Episode 13](../docs/glossary.md#episode-13).

## Where to go next

Episode 14, Turning Text into Training Examples. Coming next; the [get-ahead notebook](../notebooks/Episode%2014%20-%20Training%20Examples.ipynb) is ready.
