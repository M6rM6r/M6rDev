# M6r Project Management Interface
# Standardized CLI for INTJ/OCPD workflows

.PHONY: setup dev build test deploy clean

PYTHON = .venv/bin/python
FLASK = $(PYTHON) -m flask
DOCKER = docker-compose

setup:
	python -m venv .venv
	pip install -r requirements.txt
	$(FLASK) db upgrade
	$(FLASK) create-admin

dev:
	$(FLASK) run --debug --host=0.0.0.0 --port=5000

test:
	pytest --cov=app --cov-report=term-missing

build-mobile:
	cd flutter_app && flutter build apk --release

build-web:
	$(PYTHON) build_web.py

deploy:
	firebase deploy

monitor:
	$(PYTHON) monitoring.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf build/ dist/ .pytest_cache/
