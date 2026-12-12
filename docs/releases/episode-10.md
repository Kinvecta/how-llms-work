# Episode 10: Gradient Descent, Part 2: Mean vs Sum, and Mini-batches

Part II: How Machines Learn · video length 17:47

Take line A from Episode 7 and one step of size 0.1. With the loss written as a mean it falls from 1/3 to about 0.133. Write it as a sum instead and it goes to 1.2, then 5.95, then 31.7. One word turned a calm walk into an explosion. The second puzzle: a real model never looks at all its data before taking a step. This episode, part 2 of Gradient Descent, works both by hand: the gradient one dot at a time, mean against sum, and mini-batches, which are usually off on any one draw, right on average, and noisy in a way you can measure.

## In the episode folder

- `README.md`: the episode page, with the worked numbers, key terms, exercises and answers
- `notebook.ipynb`: reproduces every number in the episode, with an `assert` on each one
- `slides.pdf`: the slides from the video
- `transcript/`: the video transcript and English captions (`captions-en.vtt`)
- `research-brief.md`: the sources behind the episode
- `thumbnail.png`: the video thumbnail
- `worksheet.md` and `summary.md`: a pencil-and-paper worksheet with worked answers, and the episode on one page (printable PDFs alongside)
- `playground.html`: the interactive playground, with missions to predict, run and check ([play it online](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html))

## Links

- [Watch on YouTube](https://youtu.be/775cpR2pelw)
- [Episode page](https://github.com/Kinvecta/how-llms-work/tree/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/)
- [Notebook on GitHub](https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb)
- [Slides (PDF)](https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/slides.pdf)
- [Research brief](https://github.com/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/research-brief.md)
- Next: [Episode 11, Where Gradient Descent Gets Stuck](https://youtu.be/eEh0VeqEbX4)

Subscribe or follow to hear about the next episode.
