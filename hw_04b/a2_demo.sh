#!/usr/bin/env bash
# Replays the blocked commit in a throwaway repository. Needs network the first time.
src="$PWD/a2_repo_files"
tmp=$(mktemp -d)
cd "$tmp" || exit 1
git init -q
git config user.name "demo"
git config user.email "demo@example.invalid"
cp "$src/.pre-commit-config.yaml" "$src/pyproject.toml" .
cp "$src/scratch_broken.py" scratch.py
pre-commit install >/dev/null
git add .
echo "=== first attempt"
git commit -qm "add scratch" 2>&1
echo "=== git status after it"
git status --short
echo "=== second attempt, after repairing by hand"
cp "$src/scratch_fixed.py" scratch.py
git add scratch.py
git commit -qm "add scratch" 2>&1
git log --format=%s
rm -rf "$tmp"
