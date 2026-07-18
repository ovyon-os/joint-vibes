.PHONY: help build test lint deploy simulate provision clean

ENV ?= production
SERIAL ?=

help:
	@echo "JOINT VIBES — make targets"
	@echo "  make build          Build all Docker images"
	@echo "  make test           Run unit tests"
	@echo "  make lint           Run linters"
	@echo "  make simulate       Run MuJoCo simulation"
	@echo "  make provision      Provision 100 beta units"
	@echo "  make deploy         Deploy to a robot"
	@echo "  make clean          Remove generated artifacts"

build:
	docker compose -f docker/docker-compose.yml build

test:
	pytest tests/unit tests/firmware -v
	cd ovyon-bridge && cargo test

lint:
	cd ovyon-bridge && cargo fmt --check && cargo clippy -- -D warnings
	ruff check ros2 ai scripts tests

simulate:
	python world-engine/simulation/scripts/simulate.py --mode keyboard --record

provision:
	python scripts/provision.py --batch 100 --env $(ENV) --output provisioning

deploy:
	@if [ -z "$(SERIAL)" ]; then echo "Usage: make deploy SERIAL=JV-G1-000042"; exit 1; fi
	./scripts/deploy.sh --serial $(SERIAL) --env $(ENV)

clean:
	rm -rf provisioning calibration
	docker compose -f docker/docker-compose.yml down -v
