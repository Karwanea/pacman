PYTHON = python3
VENV = .venv
VENV_PYTHON = $(VENV)/bin/python


all: run

install: $(VENV)/bin/python

$(VENV)/bin/python: 
	$(PYTHON) -m venv $(VENV)
	$(VENV_PYTHON) -m pip install pygame json5 flake8 mypy


run: install
		$(VENV_PYTHON) pac-man.py config.json

debug: install
		$(VENV_PYTHON) -m pdb pac-man.py config.json

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +

lint:
	$(VENV_PYTHON) -m flake8 . --exclude=.venv
	$(VENV_PYTHON) -m mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	$(VENV_PYTHON) -m flake8 . --exclude=.venv
	$(VENV_PYTHON) -m mypy . --strict

.PHONY: all install run debug clean lint lint-strict