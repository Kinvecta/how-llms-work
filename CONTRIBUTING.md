# Contributing

Thanks for your interest. A few things to know before you open anything.

## How this repository is maintained

Maintained by one person alongside the videos: new episodes come out regularly, issues are read and triaged, and pull requests are limited to fixes (typos, broken links, wrong numbers). There is no roadmap, fixed release schedule or support promise. The videos cannot change, so the slides and transcripts stay as recorded.

Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Reporting an error in the content

If a number, equation, slide, transcript or notebook cell is wrong, open a [content error report](https://github.com/Kinvecta/how-llms-work/issues/new/choose). Say which episode, which file and where, what it says, what it should say, and a source if you have one. If a notebook `assert` fails, paste the output and your library versions (`pip freeze | grep -E "torch|transformers|numpy"`): a library update can shift a probability in the last decimal place.

Small fixes to the Markdown files (typos, broken links, wrong numbers, outdated URLs) are welcome as pull requests. Keep them minimal and one topic per PR. Pull requests are limited to fixes like these; for anything bigger, fork the repository. The pull request template lists what to check.

## Reporting a security problem

Do not open a public issue. Follow [SECURITY.md](SECURITY.md) and use GitHub's private vulnerability reporting.

## Changing or extending the material

Fork the repository. The licenses allow it:

- Course content (slides, transcripts, episode pages, research briefs, the syllabus, the glossary, notebook text): [CC BY 4.0](LICENSE-CONTENT.md). Adapt and share with attribution to Mark D. Espinoza / Kinvecta, and note what you changed.
- Code (notebook code cells, `tools/`): [MIT](LICENSE).

New episodes, translations or a rewrite for your own class belong in your fork, not here.

## What not to commit

- No secrets, API keys, tokens or credentials.
- No personal data.
- No model weights, audio or video files; the notebooks download weights and the repository links to the videos.
- No notebook outputs with local file paths in them.

## Running the checks locally

Python 3.12 or newer, from the repository root:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
python tools/check_notebooks.py --fast   # the notebooks that download nothing, in seconds
python tools/check_notebooks.py          # everything, including the GPT-2 notebooks
python tools/check_links.py              # every relative link points at a real file
ruff check tools/
```

Workflows pin third-party actions to full commit SHAs. If you update one, update the version comment next to it.
