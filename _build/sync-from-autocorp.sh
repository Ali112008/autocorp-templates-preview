#!/usr/bin/env bash
#
# sync-from-autocorp.sh — pull the template pages out of the AutoCorp repo
# into this preview repo, so the preview is never a hand copy again.
#
#   AutoCorp: static/templates/full/<slug>/…  ->  preview: templates/<slug>/…
#   AutoCorp: static/templates/fonts/…        ->  preview: templates/fonts/…
#
# AutoCorp keeps its own listing page at static/templates/full/index.html.
# That file is not a template page and is not copied here.
#
# Usage
#   ./sync-from-autocorp.sh              sync, then show what changed
#   ./sync-from-autocorp.sh --check      exit 1 if the preview is behind AutoCorp
#   ./sync-from-autocorp.sh --commit     sync, commit as Ali, push to origin/main
#
# Environment
#   AUTOCORP_REPO     default https://github.com/alfarouq637/AutoCorp.git
#   AUTOCORP_BRANCH   default main
#   GIT_ASKPASS       set this when AutoCorp is private:
#                       printf '#!/bin/sh\ncase "$1" in *Username*) echo x-access-token;; *) cat /path/to/token;; esac\n' > /tmp/askpass.sh
#                       chmod +x /tmp/askpass.sh
#                       GIT_ASKPASS=/tmp/askpass.sh ./sync-from-autocorp.sh
#
set -euo pipefail

REPO=${AUTOCORP_REPO:-https://github.com/alfarouq637/AutoCorp.git}
BRANCH=${AUTOCORP_BRANCH:-main}
MODE=${1:-}

ROOT=$(cd "$(dirname "$0")/.." && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

echo "source : $REPO ($BRANCH)"
echo "target : $ROOT/templates"

echo "fetching…"
git clone --quiet --depth 1 --branch "$BRANCH" "$REPO" "$TMP/ac"
SRC="$TMP/ac/static/templates"

[ -d "$SRC/full" ] || { echo "error: $SRC/full not found — has the layout moved?" >&2; exit 2; }

echo "copying pages…"
# index.html at the root of full/ is AutoCorp's own listing page, not a template.
rsync -a --delete --exclude /index.html "$SRC/full/" "$ROOT/templates/"
[ -d "$SRC/fonts" ] && rsync -a "$SRC/fonts/" "$ROOT/templates/fonts/"

cd "$ROOT"
CHANGED=$(git status --porcelain -- templates | wc -l | tr -d ' ')
echo "changed files: $CHANGED"
git status --short -- templates | sed -n '1,40p'

if [ "$CHANGED" = "0" ]; then
  echo "preview is up to date with AutoCorp ($BRANCH)."
  exit 0
fi

case "$MODE" in
  --check)
    echo "preview is behind AutoCorp ($BRANCH)." >&2
    exit 1
    ;;
  --commit)
    git add templates
    git commit -q \
      -c user.name="Ali Mahmoud" \
      -c user.email="285737290+Ali112008@users.noreply.github.com" \
      -m "templates: sync from AutoCorp $BRANCH ($(git -C "$TMP/ac" rev-parse --short HEAD))"
    git log -1 --format='committed %h — %s'
    git push origin HEAD:main
    echo "pushed. GitHub Pages rebuilds in about a minute."
    ;;
  "")
    echo "dry run: nothing committed. Re-run with --commit to publish."
    ;;
  *)
    echo "unknown option: $MODE (use --check, --commit, or nothing)" >&2
    exit 2
    ;;
esac
