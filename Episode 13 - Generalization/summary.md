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

- Ten steps on one "mat" sentence: training loss 1.204 → 0.016, but the loss on twenty new sentences rose from 1.335 to 3.624.
- Episode 7's three dots: the curve hits all three (training loss 0; line B's is 1/18). On a new dot, (4, 8), line B misses by 4/3 and the curve by 3.
- A new run: training loss falls every step; the validation loss is lowest at step 3 (1.336). Keep step 3.
- The charge: λ = 1 pulls the bottom from 2 to 1; λ = 9 pulls it to 0.2, and the model underfits.

## The mistake to avoid

Making any choice with the test set: a score used to choose flatters the winner. Also: reading a training loss of zero as a perfect model.

## Key terms

- **Generalization:** doing well on data the model has never seen.
- **Hyperparameter:** a setting training itself doesn't learn.
- **Underfitting, overfitting:** can't even fit the training data; too big a gap between training and test error.
- **Weight decay:** the charge, shrinking the knobs a little each step.

Full definitions: [glossary, Episode 13](../docs/glossary.md#episode-13).

## Where to go next

Episode 14, Turning Text into Training Examples. Coming next; the [get-ahead notebook](../notebooks/Episode%2014%20-%20Training%20Examples.ipynb) is ready.
