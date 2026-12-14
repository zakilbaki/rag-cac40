#!/usr/bin/env bash
# Sauvegarde et restauration des index Elasticsearch, sans recalculer les embeddings.
#
#   scripts/es_snapshot.sh create            # snapshot de l'ES natif (localhost:9200) dans .es/snapshots
#   scripts/es_snapshot.sh restore --docker  # restaure le dernier snapshot dans l'ES de docker compose
#   scripts/es_snapshot.sh list [--docker]
#
# Les deux ES (natif via scripts/es_local.sh, conteneur via docker-compose.yml) declarent le meme dossier
# .es/snapshots comme depot (path.repo) : un snapshot cree d'un cote se restaure de l'autre. Meme version d'ES
# (8.19.6) des deux cotes. Index : tous les index cac40_* (baselines v4/v5, tables).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPO=cac40
INDICES="${ES_SNAPSHOT_INDICES:-cac40_*}"

cmd="${1:-list}"
if [ "${2:-}" = "--docker" ]; then
  # requetes executees dans le conteneur : aucun port ES expose n'est necessaire
  es() { docker compose -f "$ROOT/docker-compose.yml" exec -T elasticsearch curl -sf -H 'Content-Type: application/json' "$@"; }
  BASE=http://localhost:9200
  LOCATION=/usr/share/elasticsearch/snapshots
else
  es() { curl -sf -H 'Content-Type: application/json' "$@"; }
  BASE="${ES_URL:-http://localhost:9200}"
  LOCATION="$ROOT/.es/snapshots"
fi

register() {
  es -X PUT "$BASE/_snapshot/$REPO" -d "{\"type\": \"fs\", \"settings\": {\"location\": \"$LOCATION\"}}" >/dev/null \
    || { echo "depot refuse : ES demarre sans path.repo ? (scripts/es_local.sh start, ou docker compose up)" >&2; exit 1; }
}

latest() {
  es "$BASE/_snapshot/$REPO/_all" | python3 -c \
    "import sys, json; s = json.load(sys.stdin)['snapshots']; print(s[-1]['snapshot'] if s else '')"
}

case "$cmd" in
  create)
    register
    name="cac40-$(date +%Y%m%d-%H%M%S)"
    es -X PUT "$BASE/_snapshot/$REPO/$name?wait_for_completion=true" \
      -d "{\"indices\": \"$INDICES\", \"include_global_state\": false}" \
      | python3 -c "import sys, json; s = json.load(sys.stdin)['snapshot']; print(s['snapshot'], s['state'], ', '.join(sorted(s['indices'])))"
    ;;
  restore)
    register
    name="${SNAPSHOT:-$(latest)}"
    [ -n "$name" ] || { echo "aucun snapshot dans $ROOT/.es/snapshots (lancer d'abord : $0 create)" >&2; exit 1; }
    # index deja presents : fermes puis remplaces (restauration idempotente)
    es -X POST "$BASE/$INDICES/_close?ignore_unavailable=true&allow_no_indices=true" >/dev/null || true
    es -X POST "$BASE/_snapshot/$REPO/$name/_restore?wait_for_completion=true" \
      -d "{\"indices\": \"$INDICES\", \"include_global_state\": false}" \
      | python3 -c "import sys, json; r = json.load(sys.stdin)['snapshot']; print(r['snapshot'], 'restaure :', ', '.join(sorted(r['indices'])), '| shards', r['shards']['successful'], '/', r['shards']['total'])"
    es "$BASE/_cat/indices/$INDICES?h=index,health,docs.count,store.size&s=index"
    ;;
  list)
    register
    es "$BASE/_cat/snapshots/$REPO?h=id,status,indices,duration"
    ;;
  *) echo "usage: $0 create|restore|list [--docker]" >&2; exit 1 ;;
esac
