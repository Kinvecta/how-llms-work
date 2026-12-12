#!/usr/bin/env bash
# Create one GitHub release per episode (Episodes 1 to 12), using the GitHub CLI.
#
# Run it ONCE, by hand, as the repository maintainer. It does nothing unless you pass --go.
#
#   bash tools/make_releases.sh                      dry run: prints what it would do
#   bash tools/make_releases.sh --go                 creates the missing releases
#   bash tools/make_releases.sh --go --commit SHA    tag this commit instead of the latest main
#
# For each docs/releases/episode-NN.md it creates tag "episode-NN" and a release titled
# "Episode N: <title>". The title is the first line of the file (after "# "); the rest is the notes.
# It skips releases that already exist. It never forces, edits or deletes anything.
# See docs/releases/README.md.

set -euo pipefail

REPO="Kinvecta/how-llms-work"
FIRST=1
LAST=12
GO=0
COMMIT=""

usage() {
  sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --go) GO=1; shift ;;
    --commit)
      if [ "$#" -lt 2 ]; then echo "error: --commit needs a commit SHA" >&2; exit 2; fi
      COMMIT="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "error: unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
done

if [ -n "$COMMIT" ] && ! printf '%s' "$COMMIT" | grep -Eq '^[0-9a-fA-F]{40}$'; then
  echo "error: --commit must be a full 40-character commit SHA" >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NOTES_DIR="$(cd "$SCRIPT_DIR/../docs/releases" && pwd)"

if ! command -v gh >/dev/null 2>&1; then
  echo "error: the GitHub CLI (gh) is not installed. See https://cli.github.com/" >&2
  exit 1
fi

# 1. Be signed in before anything else.
if ! gh auth status >/dev/null 2>&1; then
  echo "error: gh is not signed in. Run: gh auth login" >&2
  exit 1
fi

# 2. Check every notes file before touching GitHub: it exists and its first line is "# Episode N: title".
for n in $(seq "$FIRST" "$LAST"); do
  nn="$(printf '%02d' "$n")"
  file="$NOTES_DIR/episode-$nn.md"
  if [ ! -f "$file" ]; then
    echo "error: missing notes file: $file" >&2
    exit 1
  fi
  first_line="$(head -n 1 "$file")"
  case "$first_line" in
    "# Episode $n: "?*) ;;
    *) echo "error: $file must start with '# Episode $n: <title>'" >&2; exit 1 ;;
  esac
done

# 3. Which commit to tag. Without --commit, the current tip of main on GitHub.
if [ -z "$COMMIT" ]; then
  COMMIT="$(gh api "repos/$REPO/commits/main" --jq .sha)"
  if ! printf '%s' "$COMMIT" | grep -Eq '^[0-9a-f]{40}$'; then
    echo "error: could not read the latest commit on main from GitHub" >&2
    exit 1
  fi
  echo "Tagging the current tip of main: $COMMIT"
else
  echo "Tagging the commit you gave: $COMMIT"
fi

if [ "$GO" -eq 1 ]; then
  echo "Mode: --go (will create releases in $REPO)"
else
  echo "Mode: dry run (nothing will be created; add --go to act)"
fi
echo

created=0
skipped=0
notes=""
cleanup() { [ -n "$notes" ] && rm -f "$notes"; return 0; }
trap cleanup EXIT

for n in $(seq "$FIRST" "$LAST"); do
  nn="$(printf '%02d' "$n")"
  tag="episode-$nn"
  file="$NOTES_DIR/episode-$nn.md"
  title="$(head -n 1 "$file" | sed 's/^# //')"

  # Skip a release that already exists. "release not found" is the only error that means "does not exist".
  if err="$(gh release view "$tag" --repo "$REPO" 2>&1 >/dev/null)"; then
    echo "skip   $tag: release already exists"
    skipped=$((skipped + 1))
    continue
  fi
  case "$err" in
    *"release not found"*) ;;
    *) echo "error: could not check whether $tag exists: $err" >&2; exit 1 ;;
  esac

  # Notes: the file without its first (title) line and the blank line after it.
  notes="$(mktemp)"
  tail -n +3 "$file" > "$notes"

  if [ "$GO" -eq 1 ]; then
    echo "create $tag: $title"
    gh release create "$tag" \
      --repo "$REPO" \
      --target "$COMMIT" \
      --title "$title" \
      --notes-file "$notes"
    created=$((created + 1))
  else
    echo "would create $tag"
    echo "  title:  $title"
    echo "  target: $COMMIT"
    echo "  notes:  $file ($(wc -l < "$notes" | tr -d ' ') lines)"
    created=$((created + 1))
  fi
  rm -f "$notes"
  notes=""
done

echo
if [ "$GO" -eq 1 ]; then
  echo "Done. Created $created, skipped $skipped (already existed)."
else
  echo "Dry run finished. Would create $created, skip $skipped. Run again with --go to create them."
fi
