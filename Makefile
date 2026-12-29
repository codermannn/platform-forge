ZENSICAL := uvx zensical@0.1.8

.PHONY: help check docs docs-build
help: ## list the targets
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | sed 's/:.*## /  /'

check: docs-build ## everything CI runs
	python3 -B planning/tickets.py
	python3 -B -m unittest discover -s tests

docs-build: ## build the docs into site/
	$(ZENSICAL) build --clean --strict

docs: ## preview the docs at http://localhost:8000
	$(ZENSICAL) serve
