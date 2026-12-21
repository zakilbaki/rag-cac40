# Docker and native macOS commands. See docs/docker.md.
COMPOSE = docker compose

.PHONY: up down restart rebuild logs ps restore snapshot clean native-es native-api native-ui

up:        ## Build and start Elasticsearch, API and Streamlit.
	$(COMPOSE) up -d --build --wait
	$(COMPOSE) ps
down:      ## Stop containers and preserve local volumes.
	$(COMPOSE) down
restart:   ## Recreate the API and UI after changes to .env.
	$(COMPOSE) up -d --force-recreate --wait api ui
rebuild:   ## Rebuild the images from scratch and restart.
	$(COMPOSE) build --no-cache api ui
	$(COMPOSE) up -d --wait
logs:      ## Follow the API and UI logs.
	$(COMPOSE) logs -f --tail=100 api ui
ps:
	$(COMPOSE) ps
restore:   ## Restore the Docker indexes from .es/snapshots.
	$(COMPOSE) up -d --wait elasticsearch
	scripts/es_snapshot.sh restore --docker
snapshot:  ## Save the native indexes to .es/snapshots.
	scripts/es_snapshot.sh create
clean:     ## Stop containers and delete the Docker data volume.
	$(COMPOSE) down -v

native-es: ## Start Elasticsearch for the native macOS setup.
	scripts/es_local.sh start
native-api:
	PYTHONPATH=. .venv/bin/python -m src.api
native-ui:
	.venv/bin/streamlit run ui/app.py --server.address 127.0.0.1
