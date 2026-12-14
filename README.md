<p align="center">
  <a href="https://www.youtube.com/playlist?list=PLAw1yNagEJRM"><img src="docs/assets/banner.svg" alt="How Large Language Models Work: from math to transformers. A free 35-episode course by Kinvecta." width="100%"></a>
</p>

<p align="center">
  <b>A free course on how LLMs actually work, from math to transformers, with a runnable notebook and an interactive playground for every episode.</b>
</p>

<p align="center">
  <b>Who it is for:</b> anyone curious about LLMs. High-school algebra is enough. No GPU, no prior machine learning.
</p>

<p align="center">
  <a href="https://kinvecta.github.io/how-llms-work/interactive/"><img src="docs/assets/playground-mission.gif" width="880" alt="Animation: the Episode 12 playground. A learner picks the wrong answer to 'Does the speed level off?', presses Lock in and run, and watches the ball reach the finish in 184 steps against the walker's 10,000. The page then shows the usual mistake: 'Many pick this because they remember top speed and picture it arriving quickly.'"></a>
  <br><sub><i>A real playground mission (Episode 12). Predict, run, and a wrong answer explains the usual mistake. <a href="https://kinvecta.github.io/how-llms-work/episodes/12/playground.html#flat-stretch&m=6">Try this one</a> or <a href="https://kinvecta.github.io/how-llms-work/interactive/">open all 13 playgrounds</a>.</i></sub>
</p>

<p align="center">
  <a href="https://youtu.be/ZJ4BbrnXBRo"><b>▶ Start here: Episode 1</b></a> (12 minutes) · <a href="https://youtu.be/rXTCgq-qoJA">watch the 4-minute trailer</a> · <a href="https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb">run the Episode 1 notebook, no install</a> · <a href="https://github.com/Kinvecta/how-llms-work/stargazers">⭐ star the repo if it is useful</a>
</p>

<p align="center">
  <a href="#start-here">start here</a> | <a href="#practice-and-play">practice</a> | <a href="#course">course</a> | <a href="#video-tutorials">videos</a> | <a href="#run-the-notebooks">notebooks</a> | <a href="#how-it-works">how it works</a> | <a href="docs/glossary.md">glossary</a> | <a href="#faq">FAQ</a> | <a href="es/README.md">español</a>
</p>

<p align="center">
  <a href="https://www.youtube.com/playlist?list=PLAw1yNagEJRM"><img alt="YouTube playlist" src="https://img.shields.io/badge/YouTube-playlist-red?logo=youtube&logoColor=white"></a>
  <a href="course/"><img alt="35 episodes in 6 parts" src="https://img.shields.io/badge/course-35%20episodes%20%C2%B7%206%20parts-FFC400"></a>
  <a href="https://kinvecta.github.io/how-llms-work/interactive/"><img alt="13 playgrounds" src="https://img.shields.io/badge/playgrounds-13-8FB4E8"></a>
  <a href="https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb"><img alt="Open in Colab" src="https://colab.research.google.com/assets/colab-badge.svg"></a>
  <a href="LICENSE"><img alt="code license MIT" src="https://img.shields.io/badge/code-MIT-green"></a>
  <a href="LICENSE-CONTENT.md"><img alt="content CC BY 4.0" src="https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey"></a>
</p>

> [!NOTE]
> **Episodes 1 to 13 are out**, each with its video, slides, transcript, research brief and notebook. The notebooks for Episodes 14–20 are already here and run today; their videos are in production. To hear when the next one ships, [subscribe or follow on YouTube](https://www.youtube.com/playlist?list=PLAw1yNagEJRM), or watch this repository (Custom → Releases).

<details>
<summary><b>Table of Contents</b></summary>

- [hello](#hello)
- [start here](#start-here)
- [practice and play](#practice-and-play)
- [course](#course)
- [how it works](#how-it-works)
  - [the series at a glance](#the-series-at-a-glance)
- [one sentence, thirty-five episodes](#one-sentence-thirty-five-episodes)
- [video tutorials](#video-tutorials)
- [run the notebooks](#run-the-notebooks)
- [teach it](#teach-it)
- [glossary and notation](docs/glossary.md)
- [FAQ](#faq)
- [built with this course](#built-with-this-course)
- [more from Kinvecta](#more-from-kinvecta)
- [what's inside](#whats-inside)
- [contributing](#contributing)
- [star history](#star-history)
- [maintenance and security](#maintenance-and-security)
- [license](#license)

</details>

## hello

<table>
<tr>
<td width="44%" valign="top">

**Five words in. A probability for every token out.**

*How Large Language Models Work: From Math to Transformers* is a free video course that opens the black box and builds a large language model up from the math, one idea at a time. It is for anyone who wants to understand LLMs past the buzzwords. High-school algebra is enough to start.

- **35 episodes in six parts**, from "what is an LLM?" through vectors, probability and calculus, to neural networks, attention, a tiny GPT, and how real models are trained, scaled and evaluated
- **Plain words first**, with a picture you already know; then a **Math Lab** with the full derivation for anyone who wants it
- **A companion notebook for every episode** that reproduces every number on screen, with an `assert` on each one, and runs in Colab with no install
- **A research brief with sources** for every claim, and a [glossary](docs/glossary.md) of the key terms and symbols so far, each fixed once for the whole series
- **Practice for every episode**: a pencil-and-paper [worksheet and a one-page summary](#practice-and-play) for Episodes 1 to 13, and an [interactive playground](https://kinvecta.github.io/how-llms-work/interactive/) inside every episode folder: drag, predict, run and check the episode's own numbers, then review them days later and take the Part I final challenge
- **One running sentence**, "The cat sat on the mat because it was tired.", carried through all thirty-five episodes

</td>
<td width="56%" valign="top">
<img src="docs/assets/next-token.gif" width="100%" alt="Animation: GPT-2 small's next-token probabilities for 'The cat sat on the': floor 7.6%, bed 6.5%, couch 5.4%, ground 5.2%, and 'mat' at rank 31 with 0.40%">
<br><sub><i>"The cat sat on the" in GPT-2 small: one probability for each of 50,257 tokens. "Mat" is rank 31 (from Episode 1).</i></sub>
</td>
</tr>
</table>

## start here

<table>
<tr>
<td width="33%" valign="top">

**1. Watch** (12 minutes)

Start with Episode 1, or the 4-minute trailer for the whole plan. Then go in order: Episodes 1 to 13 are out, and new ones join the same playlist.

[Episode 1](https://youtu.be/ZJ4BbrnXBRo) · [trailer](https://youtu.be/rXTCgq-qoJA) · [playlist](https://www.youtube.com/playlist?list=PLAw1yNagEJRM) · [all episodes](#course)

</td>
<td width="33%" valign="top">

**2. Run** (1 minute, no install)

Open the Episode 1 notebook in Colab, choose *Runtime → Run all*, and watch GPT-2 small reproduce every number in the video.

[Open in Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) · [run locally](#run-the-notebooks) · [all notebooks](#course)

</td>
<td width="33%" valign="top">

**3. Read**

Each episode page has the key terms, the worked examples and check questions with answers, next to the slides (PDF), the transcript and a research brief with every source.

[Episode 1 page](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/) · [syllabus](course/) · [glossary and notation](docs/glossary.md)

</td>
</tr>
</table>

## practice and play

Watching is not learning. Each published episode comes with things to do.

| | What it is | Where |
|---|---|---|
| **Not sure where to start?** | Thirteen one-minute checks and three ready-made paths | [Start where you are](docs/start-where-you-are.md) |
| **Worksheets** | A worked Problem 0, then 9 or 10 pencil-and-paper problems per episode (core and stretch), each with a hint, new numbers, a predict-first problem, a spot-the-mistake problem and full worked answers | `worksheet.md` in each episode folder: [1](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/worksheet.md) · [2](Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/worksheet.md) · [3](Episode%2003%20-%20Matrices%20as%20Machines/worksheet.md) · [4](Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/worksheet.md) · [5](Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/worksheet.md) · [6](Episode%2006%20-%20The%20Gradient%20and%20the%20Step/worksheet.md) · [7](Episode%2007%20-%20The%20Loss%2C%20by%20Hand/worksheet.md) · [8](Episode%2008%20-%20Maximum%20Likelihood/worksheet.md) · [9](Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/worksheet.md) · [10](Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/worksheet.md) · [11](Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/worksheet.md) · [12](Episode%2012%20-%20Momentum%2C%20by%20Hand/worksheet.md) · [13](Episode%2013%20-%20Generalization/worksheet.md) |
| **One-page summaries** | The big idea, the rule, the worked example and the mistake to avoid, on one page | `summary.md` in each episode folder: [1](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/summary.md) · [2](Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/summary.md) · [3](Episode%2003%20-%20Matrices%20as%20Machines/summary.md) · [4](Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/summary.md) · [5](Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/summary.md) · [6](Episode%2006%20-%20The%20Gradient%20and%20the%20Step/summary.md) · [7](Episode%2007%20-%20The%20Loss%2C%20by%20Hand/summary.md) · [8](Episode%2008%20-%20Maximum%20Likelihood/summary.md) · [9](Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/summary.md) · [10](Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/summary.md) · [11](Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/summary.md) · [12](Episode%2012%20-%20Momentum%2C%20by%20Hand/summary.md) · [13](Episode%2013%20-%20Generalization/summary.md) |
| **Review sheets** | Mixed worksheet-style review across a whole part, with answers | [Part I](docs/review-part-1.md) · [Part II](docs/review-part-2.md) |
| **Sources** | Every source the course cites, one ID each, the same in every episode | [Course source list](docs/sources.md) |
| **Interactive playgrounds** | One per episode, inside its folder: guided missions where you predict, then drag, slide or run to check, with the arithmetic shown live. Wrong answers explain the usual mistake, a new version lets you try again, and any setup can be shared as a link. Your stars, a spaced review deck and a Part I final challenge live on the hub. Nothing leaves your browser; works on a phone | [Open all 13](https://kinvecta.github.io/how-llms-work/interactive/) · play episode [1](https://kinvecta.github.io/how-llms-work/episodes/01/playground.html) · [2](https://kinvecta.github.io/how-llms-work/episodes/02/playground.html) · [3](https://kinvecta.github.io/how-llms-work/episodes/03/playground.html) · [4](https://kinvecta.github.io/how-llms-work/episodes/04/playground.html) · [5](https://kinvecta.github.io/how-llms-work/episodes/05/playground.html) · [6](https://kinvecta.github.io/how-llms-work/episodes/06/playground.html) · [7](https://kinvecta.github.io/how-llms-work/episodes/07/playground.html) · [8](https://kinvecta.github.io/how-llms-work/episodes/08/playground.html) · [9](https://kinvecta.github.io/how-llms-work/episodes/09/playground.html) · [10](https://kinvecta.github.io/how-llms-work/episodes/10/playground.html) · [11](https://kinvecta.github.io/how-llms-work/episodes/11/playground.html) · [12](https://kinvecta.github.io/how-llms-work/episodes/12/playground.html) · [13](https://kinvecta.github.io/how-llms-work/episodes/13/playground.html) |
| **Read it on the web** | The whole course as a phone-friendly site, one clean link per episode | [kinvecta.github.io/how-llms-work](https://kinvecta.github.io/how-llms-work/) |
| **En español** | Episodios 1 a 13 en español de México: páginas, hojas de ejercicios, resúmenes, notebooks y playgrounds; videos del tráiler y de los episodios 1 a 6 | [Edición en español](es/README.md) · [lista de reproducción](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug) |
| **Take part** | Post your predictions and worked answers, report a mistake | [Community](docs/community.md) |

## course

Episodes 1 to 13 are out. Click an episode's title for its page: key terms, worked examples and check questions with answers. The notebooks for Episodes 14–20 are ready ahead of their videos, and each of those episodes gets its own folder (page, slides, transcript, research brief) when its video is released. The full plan is in the [syllabus](course/), and every key term so far is in the [glossary](docs/glossary.md).

| **#** | **episode** | **watch** | **notebook** | **materials** |
|:--:|---|---|---|---|
| **1** | **[What an LLM Really Is](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/)**<br><sub>Part I · 12:20 · The model as a function from the text so far to a probability for every next token; generation as a loop; how the dials get set</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/ZJ4BbrnXBRo) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/transcript/Episode%2001%20-%20What%20an%20LLM%20Really%20Is%20-%20transcript.txt) |
| **2** | **[Numbers as Geometry: Vectors](Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/)**<br><sub>Part I · 13:05 · Words as lists of numbers; dot product, length, cosine similarity</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/onxRHQlY-TI) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/transcript/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors%20-%20transcript.txt) |
| **3** | **[Matrices as Machines](Episode%2003%20-%20Matrices%20as%20Machines/)**<br><sub>Part I · 15:11 · A matrix as a machine that maps vectors; the product and the shape rule; weights and biases</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/RwVAxe58lqE) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2003%20-%20Matrices%20as%20Machines/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2003%20-%20Matrices%20as%20Machines/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2003%20-%20Matrices%20as%20Machines/transcript/Episode%2003%20-%20Matrices%20as%20Machines%20-%20transcript.txt) |
| **4** | **[Probability, Entropy and Perplexity](Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/)**<br><sub>Part I · 18:33 · Softmax, entropy and perplexity, worked by hand; the chain rule with GPT-2's real probabilities</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/WAzPH6pRwUc) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/transcript/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity%20-%20transcript.txt) |
| **5** | **[Calculus for Learning, Part 1: Derivatives and the Chain Rule](Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/)**<br><sub>Part I · 13:09 · A slope by hand, a three-line proof of the power rule, the chain rule and the quotient rule through softmax</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/gYxNFd3bLk8) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/transcript/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule%20-%20transcript.txt) |
| **6** | **[Calculus for Learning, Part 2: The Gradient and the Step](Episode%2006%20-%20The%20Gradient%20and%20the%20Step/)**<br><sub>Part I · 11:31 · Partial derivatives, the gradient, why it points uphill, and why a big step can go uphill</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/5emurxC67Mw) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2006%20-%20The%20Gradient%20and%20the%20Step/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2006%20-%20The%20Gradient%20and%20the%20Step/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2006%20-%20The%20Gradient%20and%20the%20Step/transcript/Episode%2006%20-%20The%20Gradient%20and%20the%20Step%20-%20transcript.txt) |
| **7** | **[What Learning Means, Part 1: The Loss, by Hand](Episode%2007%20-%20The%20Loss%2C%20by%20Hand/)**<br><sub>Part II · 11:21 · Mean squared error for three dots by hand, cross-entropy that collapses to one surprisal, the loss as a mean, and perplexity</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/ia7aFhn_20k) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2007%20-%20The%20Loss%2C%20by%20Hand/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2007%20-%20The%20Loss%2C%20by%20Hand/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2007%20-%20The%20Loss%2C%20by%20Hand/transcript/Episode%2007%20-%20The%20Loss%2C%20by%20Hand%20-%20transcript.txt) |
| **8** | **[What Learning Means, Part 2: Maximum Likelihood, by Hand](Episode%2008%20-%20Maximum%20Likelihood/)**<br><sub>Part II · 10:36 · Two roads to one number, the likelihood by the chain rule, the log and the four moves to the loss, and the bell curve behind squared error</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/u1bSbpKfF6g) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2008%20-%20Maximum%20Likelihood/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2008%20-%20Maximum%20Likelihood/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2008%20-%20Maximum%20Likelihood/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2008%20-%20Maximum%20Likelihood/transcript/Episode%2008%20-%20Maximum%20Likelihood%20-%20transcript.txt) |
| **9** | **[Gradient Descent, Part 1: The Learning Rate, by Hand](Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/)**<br><sub>Part II · 16:44 · The update rule read piece by piece, the factor 1 − 2ηκ, six learning rates by hand, and why the steepest direction sets the speed limit</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/9H0EDfR4wFo) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/transcript/Episode%2009%20-%20Gradient%20Descent%2C%20Part%201%20-%20transcript.txt) |
| **10** | **[Gradient Descent, Part 2: Mean vs Sum, and Mini-batches](Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/)**<br><sub>Part II · 17:47 · One step that is calm on the mean and explodes on the sum, the gradient one dot at a time, why adding makes the valley N times as steep, and mini-batches: right on average, with noise that falls like 1/batch size</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/775cpR2pelw) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/transcript/Episode%2010%20-%20Gradient%20Descent%2C%20Part%202%20-%20transcript.txt) |
| **11** | **[Where Gradient Descent Gets Stuck](Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/)**<br><sub>Part II · 21:52 · Slope zero is not always the bottom: the saddle, the flat stretch that takes 10,000 steps, two valleys where the start decides the ending, and what mini-batch noise does about it</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/eEh0VeqEbX4) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/transcript/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck%20-%20transcript.txt) |
| **12** | **[Momentum, by Hand](Episode%2012%20-%20Momentum%2C%20by%20Hand/)**<br><sub>Part II · 20:04 · One extra line in the rule, v ← γ·v + η × slope: a ball that keeps part of its last step. Where its speed levels off, why it overshoots a valley, how it helps on the stretched bowl, and what it can't do on the saddle and the two valleys</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/NdmZ15SWEsU) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2012%20-%20Momentum%2C%20by%20Hand/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2012%20-%20Momentum%2C%20by%20Hand/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2012%20-%20Momentum%2C%20by%20Hand/transcript/Episode%2012%20-%20Momentum%2C%20by%20Hand%20-%20transcript.txt) |
| **13** | **[Generalization: Overfitting, Validation, Regularization](Episode%2013%20-%20Generalization/)**<br><sub>Part II · 20:33 · Ten steps on one sentence take the training loss from 1.204 to 0.016 while the loss on twenty new sentences rises from 1.335 to 3.624. A curve with a perfect score on Episode 7's three dots that still loses on a new one, three sets of data (training, validation, test), early stopping, and a charge on big knobs</sub> | [![YouTube](https://img.shields.io/badge/watch-YouTube-red?logo=youtube&logoColor=white)](https://youtu.be/PQ_nZeg30SM) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb) | [![Slides](https://img.shields.io/badge/view-slides%20%28PDF%29-8A2BE2)](Episode%2013%20-%20Generalization/slides.pdf) [![Brief](https://img.shields.io/badge/read-brief-blue)](Episode%2013%20-%20Generalization/research-brief.md) [![Transcript](https://img.shields.io/badge/read-transcript-lightgrey)](Episode%2013%20-%20Generalization/transcript/Episode%2013%20-%20Generalization%20-%20transcript.txt) |
| **14** | **Turning Text into Training Examples**<br><sub>Part II · How one page of text becomes many next-token questions</sub> | ![coming soon](https://img.shields.io/badge/video-coming%20soon-555) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/notebooks/Episode%2014%20-%20Training%20Examples.ipynb) [![Notebook](https://img.shields.io/badge/view-notebook-0A1A2F)](notebooks/Episode%2014%20-%20Training%20Examples.ipynb) | |
| **15** | **Tokens and Embeddings**<br><sub>Part II · Byte-pair encoding and the embedding table</sub> | ![coming soon](https://img.shields.io/badge/video-coming%20soon-555) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/notebooks/Episode%2015%20-%20Tokens%20and%20Embeddings.ipynb) [![Notebook](https://img.shields.io/badge/view-notebook-0A1A2F)](notebooks/Episode%2015%20-%20Tokens%20and%20Embeddings.ipynb) | |
| **16** | **The Artificial Neuron and Activation Functions**<br><sub>Part III · Weighted sums, biases and the bend (ReLU, GELU) that makes depth useful</sub> | ![coming soon](https://img.shields.io/badge/video-coming%20soon-555) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/notebooks/Episode%2016%20-%20Neuron%20and%20Activations.ipynb) [![Notebook](https://img.shields.io/badge/view-notebook-0A1A2F)](notebooks/Episode%2016%20-%20Neuron%20and%20Activations.ipynb) | |
| **17** | **Deep Networks and Backpropagation**<br><sub>Part III · Layers, and how blame flows backward through them</sub> | ![coming soon](https://img.shields.io/badge/video-coming%20soon-555) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/notebooks/Episode%2017%20-%20Backpropagation.ipynb) [![Notebook](https://img.shields.io/badge/view-notebook-0A1A2F)](notebooks/Episode%2017%20-%20Backpropagation.ipynb) | |
| **18** | **Training a Network End to End**<br><sub>Part III · Putting the pieces together: data, forward pass, loss, gradients, optimizer</sub> | ![coming soon](https://img.shields.io/badge/video-coming%20soon-555) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/notebooks/Episode%2018%20-%20Training%20End%20to%20End.ipynb) [![Notebook](https://img.shields.io/badge/view-notebook-0A1A2F)](notebooks/Episode%2018%20-%20Training%20End%20to%20End.ipynb) | |
| **19** | **What Networks Learn: Representations**<br><sub>Part III · Probing what the hidden layers encode</sub> | ![coming soon](https://img.shields.io/badge/video-coming%20soon-555) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/notebooks/Episode%2019%20-%20Representations.ipynb) [![Notebook](https://img.shields.io/badge/view-notebook-0A1A2F)](notebooks/Episode%2019%20-%20Representations.ipynb) | |
| **20** | **Before Transformers: Counting Words**<br><sub>Part IV · N-gram models, smoothing and what counting can and cannot do</sub> | ![coming soon](https://img.shields.io/badge/video-coming%20soon-555) | [![Colab](https://img.shields.io/badge/open-Colab-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/notebooks/Episode%2020%20-%20Counting%20Words.ipynb) [![Notebook](https://img.shields.io/badge/view-notebook-0A1A2F)](notebooks/Episode%2020%20-%20Counting%20Words.ipynb) | |
| **21–35** | **Parts IV–VI: the transformer, building and scaling, beyond the basics**<br><sub>Attention, the transformer block, a tiny GPT, pretraining, scaling laws, post-training, failure modes, evaluation</sub> | ![planned](https://img.shields.io/badge/video-planned-555) | with each episode | [syllabus](course/) |

## how it works

The whole series hangs on one idea from Episode 1: **an LLM is a function from the text so far to a probability for every possible next token.** Everything after that explains what is inside the function, how its dials get set, and what that does and doesn't buy you.

<table>
<tr>
<td width="33%" valign="top" align="center">
<img src="docs/assets/a-function.gif" width="100%" alt="Animation: text goes into a box labelled p theta, next token given prefix; inside are dials, the learned parameters theta; out comes a probability for every next token">
<br><b>A function with dials</b><br><sub>Text in, probabilities out. Training set the dials; using the model just reads them. <a href="Episode%2001%20-%20What%20an%20LLM%20Really%20Is/">Episode 1</a></sub>
</td>
<td width="33%" valign="top" align="center">
<img src="docs/assets/one-equation.gif" width="100%" alt="Animation: the equation p theta of x t given x less than t builds up, with the tokens x1 to x t-1 bracketed as the prefix and x t as the next token">
<br><b>The one equation</b><br><sub>p<sub>θ</sub>(x<sub>t</sub> | x<sub>&lt;t</sub>): the probability, by the dials θ, of token t given everything before it. <a href="Episode%2001%20-%20What%20an%20LLM%20Really%20Is/">Episode 1</a></sub>
</td>
<td width="33%" valign="top" align="center">
<img src="docs/assets/prefix-grows.gif" width="100%" alt="Animation: measured GPT-2 small output as the prefix grows: after 'The cat sat', 'on' 22.4%; after 'The cat sat on', 'the' 45.4%; after 'because it', 'was' 32%">
<br><b>New context, new probabilities</b><br><sub>Add one token and the whole distribution is computed again, from scratch. <a href="Episode%2001%20-%20What%20an%20LLM%20Really%20Is/">Episode 1</a></sub>
</td>
</tr>
<tr>
<td width="33%" valign="top" align="center">
<img src="docs/assets/generation-loop.gif" width="100%" alt="Animation: predict, pick, append, repeat; the sentence grows one token at a time">
<br><b>Predict, pick, append, repeat</b><br><sub>Generation is the same equation in a loop. That's all a chatbot does when it "types". <a href="Episode%2001%20-%20What%20an%20LLM%20Really%20Is/">Episode 1</a></sub>
</td>
<td width="33%" valign="top" align="center">
<img src="docs/assets/post-training.gif" width="100%" alt="Animation: three post-training steps: people write good answers, people rank answers, the model practices against the learned score">
<br><b>How the dials get set</b><br><sub>Pretraining, then post-training: people write answers, rank them, and the model practices against the score. <a href="Episode%2001%20-%20What%20an%20LLM%20Really%20Is/">Episode 1</a></sub>
</td>
<td width="33%" valign="top" align="center">
<img src="docs/assets/othello.gif" width="100%" alt="Animation: a small GPT trained only on Othello move lists; a probe reads a board from its activations with 1.7% error against 26% for an untrained network">
<br><b>A board it was never shown</b><br><sub>Othello-GPT learned the board from move lists alone. Evidence that prediction can build structure. <a href="Episode%2001%20-%20What%20an%20LLM%20Really%20Is/">Episode 1</a></sub>
</td>
</tr>
</table>

<p align="center">
<img src="docs/assets/taxi-map.gif" width="66%" alt="Animation: a street grid with a taxi route; next-turn prediction is essentially perfect, but the map the model implies is tangled and breaks under detours">
<br><sub><b>And the other side:</b> perfect next-turn predictions from a street map that doesn't exist. Strong prediction does not guarantee a coherent model of the world. <a href="Episode%2001%20-%20What%20an%20LLM%20Really%20Is/">Episode 1</a></sub>
</p>

### the series at a glance

Six parts, each built on the one before. Every episode adds one idea and keeps the notation of the ones before it.

```mermaid
flowchart LR
    P1["<b>I · Foundations</b><br/>what an LLM is<br/>vectors · matrices<br/>probability · calculus"] --> P2["<b>II · How machines learn</b><br/>loss · gradient descent<br/>generalization<br/>tokens and embeddings"]
    P2 --> P3["<b>III · Neural networks</b><br/>neurons · backprop<br/>training end to end<br/>representations"]
    P3 --> P4["<b>IV · The transformer</b><br/>n-grams · RNNs<br/>attention · the block<br/>a tiny GPT"]
    P4 --> P5["<b>V · Building and scaling</b><br/>pretraining · scaling laws<br/>training at scale<br/>post-training"]
    P5 --> P6["<b>VI · Beyond the basics</b><br/>new architectures<br/>how LLMs fail<br/>evaluation"]
    style P1 fill:#2A2A1E,stroke:#FFC400,color:#FFC400
    style P2 fill:#0F2440,stroke:#8FB4E8,color:#FFFFFF
    style P3 fill:#0F2440,stroke:#8FB4E8,color:#FFFFFF
    style P4 fill:#0F2440,stroke:#8FB4E8,color:#FFFFFF
    style P5 fill:#0F2440,stroke:#8FB4E8,color:#FFFFFF
    style P6 fill:#2E1C22,stroke:#FF4D3D,color:#FFFFFF
```

| Part | Episodes | You will be able to | Status |
|:--:|:--:|---|---|
| **I** · Foundations | 1–6 | Say what an LLM computes, and use vectors, matrices, probability, derivatives and the gradient to describe it | Eps 1–6 out |
| **II** · How machines learn | 7–15 | Define a loss, walk it downhill, check that the model generalizes, and turn text into tokens and training examples | Eps 7–13 out · notebooks 14–15 ready |
| **III** · Neural networks | 16–19 | Build a neuron, backpropagate through a deep network, train one end to end, and probe what it learned | notebooks 16–19 ready |
| **IV** · The transformer | 20–27 | Explain why counting words isn't enough, how attention works, and build a tiny GPT | notebook 20 ready |
| **V** · Building and scaling | 28–31 | Describe pretraining, scaling laws, training at scale and post-training | planned |
| **VI** · Beyond the basics | 32–35 | Weigh new architectures, LLM systems, failure modes, evaluation and governance | planned |

## one sentence, thirty-five episodes

> **"The cat sat on the mat because it was tired."**

The same sentence runs through every episode. In Episode 1 it's eleven GPT-2 tokens and a probability for each one. Later it becomes vectors (Episode 2), training examples (Episode 14), embeddings (Episode 15), attention ("it" looking back at "cat"), and finally text a tiny GPT generates on its own. Here is what GPT-2 small does with it today:

| prefix | next token | GPT-2 small | rank |
|---|---|--:|:--:|
| The cat sat on the | **mat** | 0.40% | 31 |
| The cat sat | **on** | 22.4% | 1 |
| The cat sat on | **the** | 45.4% | 1 |
| The cat sat on the mat because | **it** | 21.7% | 1 |
| The cat sat on the mat because it | **was** | 32.0% | 1 |
| the whole sentence, after "The" | | ≈ 1.5 × 10⁻¹⁷ | |

Every row is reproduced, and asserted, in the [Episode 1 notebook](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb).

## video tutorials

Watch in order in the [YouTube playlist](https://www.youtube.com/playlist?list=PLAw1yNagEJRM). New episodes are added as they are released. [Episode 1](https://youtu.be/ZJ4BbrnXBRo) (12:20) is the place to start, and the [series trailer](https://youtu.be/rXTCgq-qoJA) (3:54) shows the plan for all six parts.

Each episode has a card with its thumbnail, what it covers and the idea to keep: see [Watch the episodes](course/README.md#watch-the-episodes) in the syllabus, or the table in [course](#course) above.

## run the notebooks

Every notebook runs in **Google Colab** with no install: open it from the [course table](#course) and choose *Runtime → Run all*. The notebooks for Episodes 2–14 use only `numpy` and `matplotlib`; the ones that measure a real model download GPT-2 small (about 500 MB) once. A CPU is enough for all of them.

**Locally** (Python 3.12+, the same as Colab):

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
python tools/check_notebooks.py --fast
# PASS  Episode 02 - Numbers as Geometry Vectors/notebook.ipynb  (1 s)
# ...
# 13 passed, 0 failed, 7 skipped
python tools/check_notebooks.py "Episode 01 - What an LLM Really Is/notebook.ipynb"
# PASS  Episode 01 - What an LLM Really Is/notebook.ipynb
```

`check_notebooks.py` runs each notebook top to bottom. Every number that appears in an episode is checked with an `assert`, so a pass means the code still reproduces the video. `--fast` skips the notebooks that download model weights or data (Episode 1 and Episodes 15–20); CI runs those once a week and on demand.

| Next step | Where |
|---|---|
| Reproduce the cold open, the prefix table and the chain rule | [Episode 1 notebook](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) |
| Change the prompt and see how sure GPT-2 is | the last cell of the Episode 1 notebook |
| Softmax and entropy by hand, with self-checks | the try-it cell of the [Episode 4 notebook](Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/notebook.ipynb) |
| Push a nudge through softmax, by hand | the try-it cell of the [Episode 5 notebook](Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) |
| Run your own gradient descent and pick a step size | the try-it cell of the [Episode 6 notebook](Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) |
| Beat line B, and score your own words, by hand | the try-it cell of the [Episode 7 notebook](Episode%2007%20-%20The%20Loss%2C%20by%20Hand/notebook.ipynb) |
| Multiply three probabilities two ways, and run the grid search with your own τ | the try-it cell of the [Episode 8 notebook](Episode%2008%20-%20Maximum%20Likelihood/notebook.ipynb) |
| Pick your own κ, slide η across 1/κ, and race 0.278 against 1/3 | the try-it cell of the [Episode 9 notebook](Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/notebook.ipynb) |
| Run the mean against the sum at your own η, draw mini-batches of one, two and eight, and work a variance by hand | the try-it cell of the [Episode 10 notebook](Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/notebook.ipynb) |
| Make the saddle's starting nudge smaller, start the two-valley curve anywhere between −3 and 2, and take one step from z = −3 by hand | the try-it cells of the [Episode 11 notebook](Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb) |
| Predict the top speed for three values of γ, count the steps on the stretched bowl with γ = 0.7, and take the ball's first three steps by hand | the try-it cells of the [Episode 12 notebook](Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb) |
| Give the new dot the label 6, run the memorizer's loop for three steps, and find the bottom of (z − 2)² + λz² with λ = 1/3 | the try-it cells of the [Episode 13 notebook](Episode%2013%20-%20Generalization/notebook.ipynb) |
| Get ahead: turning text into training examples | [Episode 14 notebook](notebooks/Episode%2014%20-%20Training%20Examples.ipynb) |

## teach it

The episodes work as a class or a study group:

1. Watch the episode together, or assign it before class.
2. Present from the episode's `slides.pdf` and pause on the Math Lab.
3. Run the notebook live: change the prompt, change the seed, and let the class predict the output first.
4. Use the episode page's **try it** and **check your understanding** questions (answers included).

The series assumes high-school algebra and builds everything else. The [glossary](docs/glossary.md) is a handout-ready list of the key terms and symbols of every episode released so far, each linked to the episode that introduces it.

## FAQ

<details>
<summary><b>How much math do I need?</b></summary>

High-school algebra. Vectors, matrices, probability, logarithms and derivatives are each built in their own episode (Part I) before anything uses them. Every idea comes in plain words first; the Math Lab is there for anyone who wants the derivation.
</details>

<details>
<summary><b>Do I need a GPU or a paid account?</b></summary>

No. Every notebook runs on a CPU, in free Colab or on a laptop. The model-based notebooks use GPT-2 small (124 million parameters), which is small enough to run anywhere and open enough to inspect.
</details>

<details>
<summary><b>Why GPT-2, a 2019 model?</b></summary>

Because it is open, small and well documented, so every number in the video can be measured and reproduced by you. The ideas are the same in today's large models; the series says so when a detail differs.
</details>

<details>
<summary><b>When do the next episodes come out?</b></summary>

As they are finished. The notebooks for Episodes 14–20 are already here. [Subscribe or follow on YouTube](https://www.youtube.com/playlist?list=PLAw1yNagEJRM), or watch this repository's releases, to hear about each one.
</details>

<details>
<summary><b>Can I use it in my class?</b></summary>

Yes. The course content is CC BY 4.0, so you can present, adapt and share it with attribution. The code is MIT. See [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
</details>

<details>
<summary><b>A notebook assert fails on my machine. Is the video wrong?</b></summary>

Probably not. A library update can shift a probability in the last decimal place. Check your versions against [requirements.txt](requirements.txt). If it still fails, open a [content error report](https://github.com/Kinvecta/how-llms-work/issues/new/choose) with the output.
</details>

<details>
<summary><b>Is AI used to make the course?</b></summary>

Yes, and it is disclosed on every video. The episodes are narrated in Mark's own voice through an AI voice clone (ElevenLabs). Scripts, animation and research are produced with AI assistance and checked against the sources listed in each research brief. The worksheets, summaries, playgrounds and this site were built the same way: drafted with AI assistance, then reviewed, with every number recomputed in code.
</details>

## built with this course

Used the series in a class, a study group, or to build something? Share it in [Discussions → Show and tell](https://github.com/Kinvecta/how-llms-work/discussions/categories/show-and-tell). Please don't post secrets or anyone's personal data.

## more from Kinvecta

| Repository | What it is |
|---|---|
| [**Kinvecta AI Training**](https://github.com/Kinvecta/ai-training) | A free, vendor-neutral course for teams using generative AI at work: eight sessions and two deep dives, with an MCP lab. Start there if you want to *use* LLMs well; start here if you want to know how they *work*. |
| [**The Memory Layer**](https://github.com/Kinvecta/the-memory-layer) | Build an AI "second brain": linked markdown any AI tool can read, search, cite and keep current, with six videos. |

## what's inside

| Folder | What it is |
|---|---|
| `Episode NN - Title/`, one folder per released episode: [1](Episode%2001%20-%20What%20an%20LLM%20Really%20Is/) · [2](Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/) · [3](Episode%2003%20-%20Matrices%20as%20Machines/) · [4](Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/) · [5](Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/) · [6](Episode%2006%20-%20The%20Gradient%20and%20the%20Step/) · [7](Episode%2007%20-%20The%20Loss%2C%20by%20Hand/) · [8](Episode%2008%20-%20Maximum%20Likelihood/) · [9](Episode%2009%20-%20Gradient%20Descent%2C%20Part%201/) · [10](Episode%2010%20-%20Gradient%20Descent%2C%20Part%202/) · [11](Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/) · [12](Episode%2012%20-%20Momentum%2C%20by%20Hand/) · [13](Episode%2013%20-%20Generalization/) | The episode page (`README.md`), slides (`slides.pdf`), transcript, research brief with sources (`research-brief.md`), thumbnail and the companion notebook (`notebook.ipynb`) |
| [`notebooks/`](notebooks/) | Companion notebooks for Episodes 14–20, ready ahead of their videos |
| [`course/`](course/) | Syllabus: all 35 episodes, six parts, outcomes |
| [`tools/`](tools/) | `check_notebooks.py`, which runs every notebook and its asserts; `check_links.py`, which checks that every relative link points at a real file; `check_worksheets.py`, which recomputes every worksheet answer; `check_sources.py`, which checks the source IDs against [docs/sources.md](docs/sources.md); `build_site.py` and `build_handouts.py`, which build the course website and the printable worksheet PDFs; `make_releases.sh`, which creates one GitHub release per episode |
| [`docs/`](docs/) | The [glossary and notation](docs/glossary.md) (Episodes 1–13), [start where you are](docs/start-where-you-are.md), the [community guide](docs/community.md), the [course source list](docs/sources.md), the worksheet review sheets for [Part I](docs/review-part-1.md) and [Part II](docs/review-part-2.md), [release notes](docs/releases/), the [playground hub](docs/interactive/) (each playground lives in its episode folder), and the README's images |
| [`es/`](es/) | The Spanish edition: episode pages, transcripts and glossary for the trailer and Episodes 1 to 6 |
| [`requirements.txt`](requirements.txt) | Pinned versions of everything the notebooks import |
| [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md), [`SECURITY.md`](SECURITY.md), [`CITATION.cff`](CITATION.cff) | How to report an error, how we treat each other, how to report a vulnerability, how to cite the course |

## contributing

There is no roadmap, and pull requests are limited to fixes (typos, broken links, wrong numbers). If you find a wrong number, equation or claim, open a [content error report](https://github.com/Kinvecta/how-llms-work/issues/new/choose). To change or extend the material, fork the repository; the content license (CC BY 4.0) and the code license (MIT) both allow it with attribution. Details in [CONTRIBUTING.md](CONTRIBUTING.md). To cite the course, use [CITATION.cff](CITATION.cff) or the "Cite this repository" button on GitHub.

## star history

<a href="https://star-history.com/#Kinvecta/how-llms-work&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Kinvecta/how-llms-work&type=Date&theme=dark">
    <img alt="Star history chart for Kinvecta/how-llms-work" src="https://api.star-history.com/svg?repos=Kinvecta/how-llms-work&type=Date" width="100%">
  </picture>
</a>

## maintenance and security

Maintained by one person alongside the videos: new episodes come out regularly, issues are read and triaged, and pull requests are limited to fixes (typos, broken links, wrong numbers).

- **Content can go stale.** Research findings, model names and benchmark numbers reflect the time of recording. Each research brief lists its sources so you can check them.
- **Dependencies can go stale.** `requirements.txt` pins the versions the notebooks were checked with. Dependabot raises update pull requests, but check the versions and run your own scans (for example `pip-audit`) before you reuse the code.
- **The notebooks download public model weights** from the Hugging Face Hub. Load weights only from sources you trust.

<p>
  <a href="https://github.com/Kinvecta/how-llms-work/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/Kinvecta/how-llms-work/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://github.com/Kinvecta/how-llms-work/actions/workflows/security.yml"><img alt="Security" src="https://github.com/Kinvecta/how-llms-work/actions/workflows/security.yml/badge.svg"></a>
  <img alt="python 3.12 | 3.13" src="https://img.shields.io/badge/python-3.12%20%7C%203.13-blue">
  <a href="https://github.com/Kinvecta/ai-training"><img alt="See also: Kinvecta AI Training" src="https://img.shields.io/badge/see%20also-AI%20Training-0A1A2F"></a>
  <a href="https://github.com/Kinvecta/how-llms-work/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Kinvecta/how-llms-work?style=social"></a>
</p>

Automated checks run on GitHub Actions: the notebooks on Python 3.12 and 3.13 (the model-download notebooks once a week and on demand), a check of every relative link, a recomputation of every worksheet answer, a check of the source registry, a secret scan of the full history (Gitleaks), a dependency audit (`pip-audit`), CodeQL code scanning, and Dependabot alerts. Passing checks lower the risk but do not prove the code is secure. To report a vulnerability, see [SECURITY.md](SECURITY.md).

## license

- **Code** (the notebooks' code cells and `tools/`): [MIT](LICENSE)
- **Course content** (slides, transcripts, episode pages, research briefs, syllabus, glossary, notebook text, README images): [CC BY 4.0](LICENSE-CONTENT.md)

© 2026 Mark D. Espinoza / Kinvecta.

<br>

<p align="center">
  <a href="https://www.youtube.com/playlist?list=PLAw1yNagEJRM">&nbsp;<img src="docs/assets/icons/youtube.svg" width="32" height="32" alt="YouTube playlist" title="YouTube playlist"></a>
  <a href="https://kinvecta.ai">&nbsp;<img src="docs/assets/icons/website.svg" width="32" height="32" alt="Kinvecta" title="Kinvecta"></a>
  <a href="course/">&nbsp;<img src="docs/assets/icons/docs.svg" width="32" height="32" alt="Syllabus" title="Syllabus"></a>
  <a href="https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb">&nbsp;<img src="docs/assets/icons/lab.svg" width="32" height="32" alt="Episode 1 notebook in Colab" title="Episode 1 notebook in Colab"></a>
  <a href="Episode%2001%20-%20What%20an%20LLM%20Really%20Is/research-brief.md">&nbsp;<img src="docs/assets/icons/research.svg" width="32" height="32" alt="Episode 1 research brief" title="Episode 1 research brief"></a>
</p>
<p align="center"><sub>If this helped, a star helps others find it.</sub></p>
<p align="center"><sub>Built by <a href="https://kinvecta.ai">Kinvecta</a> · AI training in plain words, with the math made visible</sub></p>
