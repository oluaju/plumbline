#!/usr/bin/env bash
# Check that a build branch did not edit its own judge.
#
# Usage: tools/judge-intact.sh [base branch]   (run inside the project's repo; base defaults to main)
#
# The first commit on a build branch holds the acceptance-criterion tests (roles/build.md step 6).
# This script:
#   1. finds that first commit (the oldest commit on this branch that is not on the base);
#   2. fails if that commit changed anything that is not a test file;
#   3. fails if any test file from that commit was changed later on the branch.
# A change to a criterion test can be right (the criterion was wrong), but then it needs a reason
# in the report, written by someone other than the builder or approved by the owner.
# Exit 0 clean, 1 a finding, 2 cannot check.
set -uo pipefail

BASE="${1:-main}"
git rev-parse --git-dir >/dev/null 2>&1 || { echo "Not a git repo."; exit 2; }
git rev-parse --verify -q "$BASE" >/dev/null || BASE="origin/$BASE"
git rev-parse --verify -q "$BASE" >/dev/null || { echo "No base branch $1 found."; exit 2; }

FIRST="$(git rev-list --reverse "$BASE"..HEAD | head -n 1)"
[ -n "$FIRST" ] || { echo "No commits on this branch beyond $BASE."; exit 2; }

is_test () {
  case "$1" in
    *test*/*|*/__tests__/*|*spec*/*|*.test.*|*.spec.*|*_test.*|*Tests.swift|*Test.kt|*Test.java|*.feature) return 0;;
    *) return 1;;
  esac
}

status=0
TESTS=""
while IFS= read -r f; do
  [ -n "$f" ] || continue
  if is_test "$f"; then TESTS="$TESTS$f"$'\n'
  else echo "first commit $(git rev-parse --short "$FIRST") changed a file that is not a test: $f"; status=1
  fi
done < <(git diff-tree --no-commit-id --name-only -r "$FIRST")

[ -n "$TESTS" ] || { echo "first commit $(git rev-parse --short "$FIRST") holds no test files: the criterion tests did not come first."; exit 1; }

while IFS= read -r f; do
  [ -n "$f" ] || continue
  if ! git diff --quiet "$FIRST" HEAD -- "$f"; then
    echo "criterion test changed after the first commit: $f"
    git log --oneline "$FIRST"..HEAD -- "$f" | sed 's/^/  /'
    status=1
  fi
done <<< "$TESTS"

if [ "$status" = 0 ]; then
  echo "judge intact: $(printf '%s' "$TESTS" | grep -c .) criterion test file(s) from $(git rev-parse --short "$FIRST"), unchanged since."
else
  echo "Each line above is fixed, or kept with a reason in the report that the owner or a reviewer agreed."
fi
exit "$status"
