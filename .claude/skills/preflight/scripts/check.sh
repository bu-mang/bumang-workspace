#!/usr/bin/env bash
# Read local refs only. Keep the index untouched.
set -u
export GIT_OPTIONAL_LOCKS=0
[[ $# == 1 ]] && cd -- "$1" || exit 2
root=$(git rev-parse --show-toplevel) || exit 2
[[ $(pwd -P) == "$root" ]] || { echo 'Specify the repository root'; exit 2; }
git status --short --branch || exit 2
git symbolic-ref -q HEAD >/dev/null || { echo 'Detached HEAD'; exit 2; }
for state in MERGE_HEAD CHERRY_PICK_HEAD REVERT_HEAD rebase-merge rebase-apply sequencer; do
  if [[ -e $(git rev-parse --git-path "$state") ]]; then echo "$state in progress"; exit 2; fi
done
conflicts=$(git ls-files -u) || exit 2
[[ -z $conflicts ]] || exit 2
rc=0
git diff --check --no-ext-diff >/dev/null || { echo 'Check unstaged diff'; rc=1; }
git diff --cached --check --no-ext-diff >/dev/null || { echo 'Check staged diff'; rc=1; }
git rev-parse --verify -q '@{u}' >/dev/null || { echo 'No local upstream ref'; exit 1; }
counts=$(git rev-list --left-right --count 'HEAD...@{u}') || exit 2
read -r ahead behind <<< "$counts"
echo "Local refs: ahead=$ahead behind=$behind"
[[ $behind == 0 ]] || rc=1
exit "$rc"
