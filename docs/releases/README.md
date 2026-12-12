# Release notes, one per episode

Each episode of the course gets its own GitHub release, tagged `episode-01` to `episode-13`. A release is a small announcement card for one episode: the title, a short summary, what is in the episode folder, and links to the video, the episode page and the notebook.

## What releases are for

If you want to hear when a new episode comes out, without watching every commit, you can ask GitHub to tell you about releases only:

1. Open the [repository](https://github.com/Kinvecta/how-llms-work).
2. Choose **Watch**, then **Custom**.
3. Tick **Releases**, then **Apply**.

You will then get one notification per episode release, and nothing else. (The repository is not actively maintained, so there is no promise about how often that is. Subscribing to the YouTube channel works too.)

## The notes in this folder

`episode-01.md` to `episode-13.md` are the text of each release. The first line of each file is its title, in the form `# Episode N: <title>`. Everything after the title is the release body. All links in them are full web addresses, because relative links do not work inside a release.

They are written from each episode's own page. If an episode page changes, update its file here before the release is created; after that, the release text is a copy and can be edited on GitHub.

## For the maintainer: creating the releases

This is done once, by hand, with the [GitHub CLI](https://cli.github.com/) (`gh`). The script is [`tools/make_releases.sh`](../../tools/make_releases.sh).

What it does:

- checks that `gh` is signed in (`gh auth status`) before anything else;
- checks that all thirteen notes files exist and start with the right title line;
- by default is a **dry run**: it prints each release it would create and changes nothing;
- acts only with `--go`;
- skips any release that already exists, so running it twice is safe;
- tags the current tip of `main` on GitHub, unless you give `--commit` with a full 40-character commit SHA;
- never forces anything and never deletes anything.

Steps:

1. Make sure these files are merged into `main` on GitHub, so the links in the notes work.
2. Sign in if you have not: `gh auth login`. You need permission to create releases in the repository.
3. From the repository root, do a dry run and read the output:

   ```bash
   bash tools/make_releases.sh
   ```

4. If it looks right, create the releases:

   ```bash
   bash tools/make_releases.sh --go
   ```

   To tag a particular commit instead of the latest `main`:

   ```bash
   bash tools/make_releases.sh --go --commit <full 40-character SHA>
   ```

Things to know first:

- The thirteen releases are created in order, Episode 1 to Episode 13, so Episode 13 ends up on top and is marked "Latest". Anyone watching releases is notified thirteen times in a row, so consider doing this once, on purpose.
- The script creates each tag as it creates the release. If a tag called `episode-NN` already exists without a release, GitHub uses that tag and the `--commit` or latest-`main` choice is ignored for it. The script does not move or delete tags.
- If a release was created with a mistake, fix it on the repository's Releases page. The script will not touch an existing release.
