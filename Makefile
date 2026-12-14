# Commandes de la pile Docker et du mode natif (docs/docker.md).
COMPOSE = docker compose

.PHONY: up down restart rebuild logs ps restore snapshot clean native-es native-api native-ui

up:        ## construit si besoin, demarre ES -> API -> UI (http://localhost:8501)
	$(COMPOSE) up -d --build --wait
	$(COMPOSE) ps
down:      ## arrete et supprime les conteneurs ; index, modeles et caches sont conserves
	$(COMPOSE) down
restart:   ## recree l'API et l'UI (apres une modification de .env)
	$(COMPOSE) up -d --force-recreate --wait api ui
rebuild:   ## reconstruit les images sans cache Docker, puis redemarre
	$(COMPOSE) build --no-cache api ui
	$(COMPOSE) up -d --wait
logs:      ## journaux de l'API et de l'UI
	$(COMPOSE) logs -f --tail=100 api ui
ps:
	$(COMPOSE) ps
restore:   ## restaure les index dans l'ES du conteneur depuis .es/snapshots
	$(COMPOSE) up -d --wait elasticsearch
	scripts/es_snapshot.sh restore --docker
snapshot:  ## snapshot des index de l'ES natif (localhost:9200) dans .es/snapshots
	scripts/es_snapshot.sh create
clean:     ## arrete et SUPPRIME le volume Docker des index du conteneur (restaurable : make restore)
	$(COMPOSE) down -v

native-es: ## mode natif Mac (PyTorch avec MPS) : Elasticsearch local, puis native-api et native-ui
	scripts/es_local.sh start
native-api:
	PYTHONPATH=. .venv/bin/python -m src.api
native-ui:
	.venv/bin/streamlit run ui/app.py
