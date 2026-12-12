#!/usr/bin/env bash
# Controle avant commit : secrets et fichiers trop gros parmi les fichiers indexes.
# Installation comme hook : ln -sf ../../scripts/precheck.sh .git/hooks/pre-commit
set -uo pipefail

MAX_BYTES=$((5 * 1024 * 1024))
fail=0

files=$(git diff --cached --name-only --diff-filter=ACM)
[ -z "$files" ] && exit 0

while IFS= read -r f; do
  [ -f "$f" ] || continue

  size=$(wc -c < "$f" | tr -d ' ')
  if [ "$size" -gt "$MAX_BYTES" ]; then
    echo "REFUS  $f : $((size / 1024 / 1024)) Mo, limite 5 Mo"
    fail=1
  fi

  # Cle Anthropic, cle Google (Gemini), cle AWS, cle OpenAI, token GitHub, cle privee
  if grep -nIE 'sk-ant-[A-Za-z0-9_-]{8}|AIza[0-9A-Za-z_-]{35}|AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{32}|gh[pousr]_[A-Za-z0-9]{20}|-----BEGIN [A-Z ]*PRIVATE KEY-----' "$f" >/dev/null 2>&1; then
    echo "REFUS  $f : ressemble a un secret"
    grep -nIE 'sk-ant-[A-Za-z0-9_-]{8}|AIza[0-9A-Za-z_-]{35}|AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{32}|gh[pousr]_[A-Za-z0-9]{20}|-----BEGIN [A-Z ]*PRIVATE KEY-----' "$f" | cut -d: -f1 | head -3 | sed "s/^/       ligne /"  # numero de ligne seulement, jamais le secret
    fail=1
  fi

  case "$f" in
    .env|*/.env) echo "REFUS  $f : fichier .env"; fail=1 ;;
    *.pdf) echo "REFUS  $f : PDF"; fail=1 ;;
  esac
done <<< "$files"

if [ "$fail" -ne 0 ]; then
  echo
  echo "Commit arrete. Retirer les fichiers ci-dessus avec : git restore --staged <fichier>"
  exit 1
fi

echo "precheck : ok"
exit 0
