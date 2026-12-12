# Episode 13: Generalization

Part II: How Machines Learn · video length 20:33

Last episode ended with a promise: a low training loss, on its own, proves very little. Ten training steps on one sentence take the training loss from 1.204 to 0.016, while the loss on twenty new sentences rises from 1.335 to 3.624. This episode works out, by hand, what does count, in three parts: measuring on sentences the model has never seen; Episode 7's three dots, where a curve with a perfect training score still loses on a new dot; and three sets of data (training, validation, test), early stopping, and a charge on big knobs.

## In the episode folder

- `README.md`: the episode page, with the worked numbers, key terms, exercises and answers
- `notebook.ipynb`: reproduces every number in the episode, with an `assert` on each one
- `slides.pdf`: the slides from the video
- `transcript/`: the video transcript and English captions (`captions-en.vtt`)
- `research-brief.md`: the sources behind the episode
- `thumbnail.png`: the video thumbnail
- `worksheet.md` and `summary.md`: a pencil-and-paper worksheet with worked answers, and the episode on one page (printable PDFs alongside)
- `playground.html`: the interactive playground, with missions to predict, run and check ([play it online](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html))

## Links

- [Watch on YouTube](https://youtu.be/PQ_nZeg30SM) · [the Short](https://youtu.be/31u9k0hCwSY)
- [Episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2013%20-%20Generalization/)
- [Notebook on GitHub](https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb)
- [Slides (PDF)](https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/slides.pdf)
- [Research brief](https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/research-brief.md)

Subscribe or follow to hear about the next episode.
