#!/usr/bin/env bash
# Inspect staged blobs. Report filenames and line numbers without printing secrets.
set -euo pipefail

max_bytes=$((5 * 1024 * 1024))
failed=0
secret_pattern='sk-ant-[A-Za-z0-9_-]{8}|AIza[0-9A-Za-z_-]{35}|AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{32}|gh[pousr]_[A-Za-z0-9]{20}|github_pat_[A-Za-z0-9_]{20}|gsk_[A-Za-z0-9]{20}|-----BEGIN [A-Z ]*PRIVATE KEY-----'

while IFS= read -r -d '' path; do
  case "$path" in
    .env.example|*/.env.example) ;;
    .env|*/.env|.env.*|*/.env.*|*.pdf|*.safetensors|*.gguf)
      printf 'Rejected local or binary input: %s\n' "$path"
      failed=1
      ;;
  esac

  size=$(git cat-file -s ":$path")
  if [ "$size" -gt "$max_bytes" ]; then
    printf 'Rejected oversized staged file: %s (%d bytes)\n' "$path" "$size"
    failed=1
  fi

  matches=$(git show ":$path" | grep -nIE -- "$secret_pattern" | cut -d: -f1 || true)
  if [ -n "$matches" ]; then
    printf 'Possible secret in %s at line(s): %s\n' "$path" "$(echo "$matches" | tr '\n' ' ')"
    failed=1
  fi
done < <(git diff --cached --name-only -z --diff-filter=ACMR)

if [ "$failed" -ne 0 ]; then
  echo 'Precheck failed. Inspect the listed files and remove sensitive inputs from the index.'
  exit 1
fi

echo 'Precheck passed.'
