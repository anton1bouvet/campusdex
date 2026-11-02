# =============================================================================
#  Makefile du projet RA-05-08 - Qualité de développement
# =============================================================================
#
#  Raccourcis pour rejouer EN LOCAL ce que fait la CI (.gitlab-ci.yml).
#  Si `make lint test` passe chez vous, le pipeline a toutes les chances de
#  passer aussi.
#
#      make help          liste les cibles disponibles
#
#  Les commandes Python passent par `uv run` si uv est installé. Sinon, elles
#  sont lancées telles quelles : activez d'abord votre venv
#  (source .venv/bin/activate).
# =============================================================================

# uv si disponible, sinon le Python du venv actif.
RUN := $(if $(shell command -v uv 2>/dev/null),uv run,)

# Image Docker : nom et tag. Par défaut le tag est le SHA court du commit,
# comme en CI. Surchargeable : make docker-build TAG=v1.0
IMAGE ?= monapp
TAG   ?= $(shell git rev-parse --short HEAD 2>/dev/null || echo dev)

# Chart Helm : ajouté lors du cours Kubernetes.
HELM_DIR     ?= helm
HELM_RELEASE ?= monapp
CHART_NAME    = $(shell awk '/^name:/ {print $$2}' $(HELM_DIR)/Chart.yaml 2>/dev/null)
CHART_VERSION = $(shell awk '/^version:/ {print $$2}' $(HELM_DIR)/Chart.yaml 2>/dev/null)

# Registry GitLab du projet (Deploy > Container Registry). Exemple :
#   REGISTRY_IMAGE=registry.gitlab.com/mon-groupe/mon-projet
# Identifiants : un token d'accès GitLab (scopes read_registry + write_registry)
# passé par variable d'environnement, JAMAIS écrit dans ce fichier :
#   export REGISTRY_USER=mon-login REGISTRY_TOKEN=glpat-xxxx
# Sans REGISTRY_TOKEN, le login demande le mot de passe au clavier.
# Le registry (pour le login) est déduit de REGISTRY_IMAGE.
REGISTRY_IMAGE ?=
REGISTRY       ?= $(if $(REGISTRY_IMAGE),$(firstword $(subst /, ,$(REGISTRY_IMAGE))),registry.gitlab.com)
REGISTRY_USER  ?= $(USER)

.DEFAULT_GOAL := help
.PHONY: help install lint format typecheck test test-unit run db \
        check-registry docker-build docker-run docker-login docker-push \
        check-helm helm-lint helm-template helm-package helm-login helm-push clean

help: ## Affiche cette aide
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

# --- Python ------------------------------------------------------------------

install: ## Installe le projet et les outils de dev
ifneq ($(RUN),)
	uv sync --extra dev
else
	pip install -e ".[dev]"
endif

lint: ## Vérifie le style (comme l'étage lint de la CI)
	$(RUN) ruff check .
	$(RUN) black --check .

format: ## Corrige automatiquement le style
	$(RUN) ruff check --fix .
	$(RUN) black .

typecheck: ## Vérifie le typage avec mypy
	$(RUN) mypy src main.py

test: ## Lance tous les tests avec la couverture (comme la CI)
	$(RUN) pytest --cov --cov-report=term --cov-report=xml

test-unit: ## Lance uniquement les tests rapides (sans base de données)
	$(RUN) pytest -m "not integration"

run: ## Lance l'API en mode développement (http://127.0.0.1:8000/docs)
	$(RUN) uvicorn main:app --reload

db: ## Démarre la base PostgreSQL locale (à partir de la séance 3)
	docker compose up -d

# --- Docker ------------------------------------------------------------------

docker-build: ## Construit l'image Docker IMAGE:TAG (défaut monapp:<sha>)
	docker build -t $(IMAGE):$(TAG) -t $(IMAGE):latest .

docker-run: docker-build ## Lance l'image construite sur le port 8000
	docker run --rm -p 8000:8000 $(IMAGE):$(TAG)

check-registry:
	@test -n "$(REGISTRY_IMAGE)" || { \
		echo "REGISTRY_IMAGE non défini. Exemple :"; \
		echo "  make docker-push REGISTRY_IMAGE=$(REGISTRY)/mon-groupe/mon-projet"; \
		exit 1; }

docker-login: ## Se connecte au registry (REGISTRY_USER, REGISTRY_TOKEN)
	@if [ -n "$$REGISTRY_TOKEN" ]; then \
		printf '%s' "$$REGISTRY_TOKEN" | docker login $(REGISTRY) -u "$(REGISTRY_USER)" --password-stdin; \
	else \
		docker login $(REGISTRY) -u "$(REGISTRY_USER)"; \
	fi

docker-push: check-registry docker-build ## Pousse l'image dans le registry (REGISTRY_IMAGE)
	docker tag $(IMAGE):$(TAG) $(REGISTRY_IMAGE):$(TAG)
	docker push $(REGISTRY_IMAGE):$(TAG)

# --- Helm (cours Kubernetes) -------------------------------------------------

check-helm:
	@test -f $(HELM_DIR)/Chart.yaml || { \
		echo "Pas de chart dans '$(HELM_DIR)/' : il sera ajouté pendant le cours Kubernetes."; \
		exit 1; }

helm-lint: check-helm ## Vérifie le chart Helm
	helm lint $(HELM_DIR)

helm-template: check-helm ## Affiche les manifestes Kubernetes générés par le chart
	helm template $(HELM_RELEASE) $(HELM_DIR) --set image.repository=$(IMAGE) --set image.tag=$(TAG)

helm-package: check-helm ## Construit l'archive du chart dans dist/
	helm package $(HELM_DIR) --app-version $(TAG) --destination dist

helm-login: ## Connecte Helm au registry OCI (REGISTRY_USER, REGISTRY_TOKEN)
	@if [ -n "$$REGISTRY_TOKEN" ]; then \
		printf '%s' "$$REGISTRY_TOKEN" | helm registry login $(REGISTRY) -u "$(REGISTRY_USER)" --password-stdin; \
	else \
		helm registry login $(REGISTRY) -u "$(REGISTRY_USER)"; \
	fi

helm-push: check-registry helm-package ## Pousse le chart dans le registry OCI (REGISTRY_IMAGE/charts)
	helm push dist/$(CHART_NAME)-$(CHART_VERSION).tgz oci://$(REGISTRY_IMAGE)/charts

# --- Divers ------------------------------------------------------------------

clean: ## Supprime les fichiers générés (caches, couverture, dist)
	rm -rf .pytest_cache .mypy_cache .ruff_cache .coverage coverage.xml htmlcov dist
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
