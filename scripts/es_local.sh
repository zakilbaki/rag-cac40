#!/usr/bin/env bash
# Lance Elasticsearch 8.19.6 sans Docker, depuis le tarball officiel Elastic.
# Mode natif macOS (recommande : PyTorch garde l'acceleration MPS) ; Docker : voir docs/docker.md.
# Snapshots (scripts/es_snapshot.sh) dans ES_HOME/snapshots, partages avec le conteneur Elasticsearch.
#
#   scripts/es_local.sh start | stop | status
#
# Le tarball va dans ES_HOME (par defaut .es/ a la racine du projet, ignore par git).

set -euo pipefail

VERSION=8.19.6
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ES_HOME="${ES_HOME:-$ROOT/.es}"
DIR="$ES_HOME/elasticsearch-$VERSION"
PIDFILE="$ES_HOME/es.pid"
SNAPSHOTS="$ES_HOME/snapshots"

case "$(uname -m)" in
  arm64) ARCH=aarch64 ;;
  x86_64) ARCH=x86_64 ;;
  *) echo "architecture non geree : $(uname -m)" >&2; exit 1 ;;
esac
URL="https://artifacts.elastic.co/downloads/elasticsearch/elasticsearch-$VERSION-darwin-$ARCH.tar.gz"

start() {
  if [ ! -d "$DIR" ]; then
    mkdir -p "$ES_HOME"
    echo "telechargement $URL"
    curl -fSL -o "$ES_HOME/es.tar.gz" "$URL"
    tar xzf "$ES_HOME/es.tar.gz" -C "$ES_HOME"
    rm "$ES_HOME/es.tar.gz"
  fi

  mkdir -p "$SNAPSHOTS"
  # Memes reglages que docker-compose.yml : noeud unique, securite coupee,
  # 2 Go de heap. Poste de dev, pas de donnees sensibles.
  ES_JAVA_OPTS="-Xms2g -Xmx2g" "$DIR/bin/elasticsearch" -d -p "$PIDFILE" \
    -E discovery.type=single-node \
    -E xpack.security.enabled=false \
    -E xpack.security.enrollment.enabled=false \
    -E xpack.ml.enabled=false \
    -E path.repo="$SNAPSHOTS"

  echo -n "demarrage"
  for _ in $(seq 60); do
    if curl -sf http://localhost:9200/_cluster/health >/dev/null; then
      echo " ok"
      curl -s http://localhost:9200/_cluster/health?pretty
      return 0
    fi
    echo -n "."
    sleep 2
  done
  echo " echec, voir $DIR/logs/" >&2
  exit 1
}

stop() {
  [ -f "$PIDFILE" ] && kill "$(cat "$PIDFILE")" && rm -f "$PIDFILE" && echo "arrete"
}

status() {
  curl -s http://localhost:9200/_cluster/health?pretty || echo "pas de reponse sur 9200"
}

case "${1:-start}" in
  start) start ;;
  stop) stop ;;
  status) status ;;
  *) echo "usage: $0 start|stop|status" >&2; exit 1 ;;
esac
