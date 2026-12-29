#!/usr/bin/env bash
# Topic: 1.4.1 Git / GitHub
# Run: bash stage-01/1.4.1-git/git_flow.sh
# Use case: the daily Git flow (commit, branch, merge). Everything happens in a temp
# folder, so your real projects are safe.
set -e                                   # stop at the first error
DIR=$(mktemp -d)                         # temporary practice folder
cd "$DIR"

git init -q -b main                      # 1. start a repository
git config user.name "Practice"          #    (only for this practice repo)
git config user.email "practice@example.com"

echo "print('hello')" > app.py
git add app.py                           # 2. stage the file (put in the box)
git commit -q -m "Add app.py"            # 3. commit (seal the box with a note)

git switch -q -c feature/greeting        # 4. new branch: safe place for new work
echo "print('hello Ravi')" > app.py
git commit -q -am "Greet the user"

git switch -q main                       # 5. go back to main
git merge -q feature/greeting            # 6. bring the feature into main

echo "--- history (newest first)"
git log --format="%s"
echo "--- branches"
git branch --format="%(refname:short)"
echo "--- status"
git status --short
echo "(empty above = nothing left to commit)"
